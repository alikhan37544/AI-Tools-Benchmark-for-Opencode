#!/usr/bin/env python3
"""Sequential benchmark for the LucentraCode gateway.

Observer is limited to one parallel request, so models are probed one at a time.
The harness waits for a usable slot, retries 429s, records TTFT/total/tok/s/cost,
and can sweep every concrete chat model in `/v1/models`.

Usage:
    python3 scripts/bench_lucentracode.py                        # quick default set
    python3 scripts/bench_lucentracode.py --all --tag all        # every concrete chat model
    python3 scripts/bench_lucentracode.py --all --tag all --resume
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import statistics
import subprocess
import sys
import time
from pathlib import Path

BASE = os.environ.get(
    "LUCENTRACODE_API_BASE_URL",
    "https://lucencode-gateway.blacksmoke-eaef5c7c.centralindia.azurecontainerapps.io",
).rstrip("/")
if BASE.endswith("/v1"):
    BASE = BASE[:-3]

KEY_FILE = Path.home() / ".secrets" / "lucentracode-key"
AUTH_FILE = Path.home() / ".local" / "share" / "lucentracode" / "auth.json"
OUT_DIR = Path(__file__).resolve().parent.parent / "analysis" / "benchmarks"

PROMPT = "Write the numbers 1 through 50 separated by single spaces. No other text."
DEFAULT_MAX_TOKENS = 128
SMART_AUTO = "lucencode/smart-auto"

DEFAULT_MODELS = [
    "cb/deepseek-v4.1-flash",
    "cb/glm-5.3",
    "cb/kimi-k3",
    "cb/minimax-m3.1-flash",
    "cc/claude-haiku-5-5",
    "cc/claude-sonnet-5-5",
    "cc/claude-opus-5-5",
    "cx/gpt-6.1-sol",
    "cx/gpt-6-astra",
    "zai/glm-5.3-flash",
    SMART_AUTO,
]


def api_key() -> str:
    if os.environ.get("LUCENTRACODE_API_KEY"):
        return os.environ["LUCENTRACODE_API_KEY"].strip()
    if KEY_FILE.exists():
        return KEY_FILE.read_text().strip()
    if AUTH_FILE.exists():
        data = json.loads(AUTH_FILE.read_text())
        key = (data.get("lucentracode") or {}).get("key")
        if key:
            return key
    raise SystemExit(f"No API key. Set LUCENTRACODE_API_KEY or write {KEY_FILE}.")


KEY = api_key()
HEADERS = ["-H", f"Authorization: Bearer {KEY}", "-H", "Content-Type: application/json"]


def curl_json(path: str, timeout: int = 30) -> dict:
    out = subprocess.run(
        ["curl", "-sS", "-m", str(timeout), "-H", f"Authorization: Bearer {KEY}", f"{BASE}{path}"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return json.loads(out)


def probe() -> dict:
    """Tiny non-streaming call: succeeds when a slot is available for this plan."""
    payload = {
        "model": "cb/deepseek-v4.1-flash",
        "messages": [{"role": "user", "content": "Reply with OK"}],
        "max_tokens": 8,
        "stream": False,
    }
    cmd = [
        "curl",
        "-sS",
        "-m",
        "60",
        *HEADERS,
        "-d",
        json.dumps(payload),
        "-w",
        "\n__HTTP__%{http_code}\n",
        f"{BASE}/v1/chat/completions",
    ]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    body, _, code = out.rpartition("__HTTP__")
    status = int(code.strip() or 0)
    error = None
    try:
        error = json.loads(body).get("error")
    except Exception:
        pass
    return {"status": status, "error": error}


def numbers_ok(text: str) -> bool:
    found = {int(x) for x in re.findall(r"\b\d{1,2}\b", text)}
    return set(range(1, 51)).issubset(found)


def is_ok(row: dict) -> bool:
    return row.get("status") == 200 and not row.get("error")


def error_text(error) -> str | None:
    if isinstance(error, dict):
        return str(error.get("code") or error.get("message") or error.get("type") or "error")
    if error:
        return str(error)
    return None


def account_429(row: dict) -> bool:
    if row.get("status") == 429:
        return True
    error = row.get("error")
    if isinstance(error, dict) and error.get("code") in (429, "concurrency_limit"):
        return error.get("source") != "inferhub"
    return False


def stream_once(model: str, max_tokens: int, timeout: int = 120) -> dict:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": PROMPT}],
        "max_tokens": max_tokens,
        "stream": True,
        "stream_options": {"include_usage": True},
    }
    cmd = [
        "curl",
        "-sS",
        "-N",
        "-m",
        str(timeout),
        *HEADERS,
        "-d",
        json.dumps(payload),
        "-w",
        "\n__HTTP__%{http_code}\n",
        f"{BASE}/v1/chat/completions",
    ]
    started = time.monotonic()
    proc = subprocess.Popen(
        cmd,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        bufsize=1,
    )
    first_event = None
    first_content = None
    finished = None
    status = None
    usage = None
    error = None
    served_model = None
    finish_reason = None
    text_parts: list[str] = []

    assert proc.stdout is not None
    for line in proc.stdout:
        now = time.monotonic()
        line = line.rstrip("\n")
        if line.startswith("__HTTP__"):
            status = int(line.replace("__HTTP__", "").strip() or 0)
            continue
        if not line.startswith("data:"):
            if line.startswith("{") and error is None:
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if "error" in obj:
                    error = obj["error"]
            continue

        data = line[5:].strip()
        if not data:
            continue
        if first_event is None:
            first_event = now - started
        if data == "[DONE]":
            finished = now
            continue
        try:
            chunk = json.loads(data)
        except json.JSONDecodeError:
            continue
        if "error" in chunk:
            error = chunk["error"]
            continue
        if chunk.get("model"):
            served_model = chunk["model"]
        if chunk.get("usage"):
            usage = chunk["usage"]
        for choice in chunk.get("choices") or []:
            if choice.get("finish_reason"):
                finish_reason = choice["finish_reason"]
            delta = choice.get("delta") or {}
            content = delta.get("content")
            if content:
                if first_content is None:
                    first_content = now - started
                text_parts.append(content)

    stderr = proc.stderr.read() if proc.stderr else ""
    proc.wait()
    elapsed = (finished or time.monotonic()) - started
    text = "".join(text_parts)
    completion_tokens = int((usage or {}).get("completion_tokens") or 0)
    reasoning_tokens = int(((usage or {}).get("completion_tokens_details") or {}).get("reasoning_tokens") or 0)
    cost = (usage or {}).get("cost")

    return {
        "model": model,
        "served_model": served_model,
        "status": status,
        "error": error,
        "curl_stderr": stderr.strip() or None,
        "ttft_s": round(first_content, 3) if first_content is not None else None,
        "first_event_s": round(first_event, 3) if first_event is not None else None,
        "total_s": round(elapsed, 3),
        "completion_tokens": completion_tokens,
        "reasoning_tokens": reasoning_tokens,
        "tokens_per_s": round(completion_tokens / elapsed, 1) if elapsed > 0 and completion_tokens else None,
        "cost_usd": cost,
        "usage": usage,
        "finish_reason": finish_reason,
        "numbers_ok": numbers_ok(text) if text else None,
        "text": text[:400],
    }


def bench(
    models: list[str],
    max_tokens: int,
    sleep_s: float,
    max_usage_percent: float,
    existing: dict[str, dict],
    checkpoint_path: Path,
    request_timeout: int = 120,
) -> list[dict]:
    results: list[dict] = []
    total = len(models)
    for index, model in enumerate(models, 1):
        prior = existing.get(model)
        if prior and is_ok(prior):
            results.append(prior)
            print(f"[{index}/{total}] {model} (cached)", flush=True)
            continue

        print(f"[{index}/{total}] {model}", flush=True)
        attempts = 0
        while True:
            attempts += 1
            row = stream_once(model, max_tokens, request_timeout)
            if account_429(row) and attempts < 6:
                print(f"  429, retrying ({attempts}/6)", flush=True)
                time.sleep(10)
                continue
            break
        results.append(row)
        checkpoint_path.write_text(json.dumps({r["model"]: r for r in results}, indent=2) + "\n")
        bits = [f"status={row['status']}"]
        if row["ttft_s"] is not None:
            bits.append(f"ttft={row['ttft_s']}s")
        bits.append(f"total={row['total_s']}s")
        if row["tokens_per_s"] is not None:
            bits.append(f"{row['tokens_per_s']} tok/s")
        if row["cost_usd"] is not None:
            bits.append(f"${row['cost_usd']:.6f}")
        err = error_text(row.get("error"))
        if err:
            bits.append(f"error={err}")
        print("  " + " ".join(bits), flush=True)

        if row.get("status") == 401:
            print("  key rejected; stopping", flush=True)
            break
        if account_429(row):
            print("  gateway still at max parallel requests; stopping", flush=True)
            break
        if index % 10 == 0:
            try:
                u = curl_json("/v1/me/usage")["usage"]
                pct = float(u.get("percent_used") or 0)
                print(f"  usage: {pct:.2f}% of ${u.get('cost_cap_usd')} · requests={u.get('request_count')}", flush=True)
                if pct >= max_usage_percent:
                    print(f"  usage guard {max_usage_percent}% reached; stopping", flush=True)
                    break
            except Exception:
                pass
        time.sleep(sleep_s)
    return results


def summarize(results: list[dict]) -> dict:
    ok = [r for r in results if is_ok(r)]
    errors = [r for r in results if not is_ok(r)]
    with_latency = [r for r in ok if r["total_s"] is not None]
    cheapest = sorted(ok, key=lambda r: (r.get("cost_usd") if r.get("cost_usd") is not None else 1e9))[:5]
    priciest = sorted(
        [r for r in ok if r.get("cost_usd") is not None], key=lambda r: r["cost_usd"], reverse=True
    )[:5]
    return {
        "ok": len(ok),
        "errors": len(errors),
        "fastest": sorted(with_latency, key=lambda r: r["total_s"])[:5],
        "slowest": sorted(with_latency, key=lambda r: r["total_s"], reverse=True)[:5],
        "cheapest": cheapest,
        "priciest": priciest,
        "median_ttft": statistics.median([r["ttft_s"] for r in ok if r["ttft_s"] is not None])
        if any(r["ttft_s"] is not None for r in ok)
        else None,
        "median_total": statistics.median([r["total_s"] for r in ok]) if ok else None,
    }


def fmt_model(r: dict) -> str:
    bits = [f"`{r['model']}`"]
    if r.get("served_model") and r["served_model"] != r["model"]:
        bits.append(f"→ `{r['served_model']}`")
    return " ".join(bits)


def markdown(results: list[dict], meta: dict) -> str:
    summary = summarize(results)
    usd = lambda x: f"${x:.6f}" if isinstance(x, (int, float)) else "—"
    before = meta.get("usage_before") or {}
    after = meta.get("usage_after") or {}
    dreq = (after.get("request_count") or 0) - (before.get("request_count") or 0)
    dcost = float(after.get("settled_cost_usd") or 0) - float(before.get("settled_cost_usd") or 0)
    dpct = float(after.get("percent_used") or 0) - float(before.get("percent_used") or 0)

    lines = [
        f"# LucentraCode benchmark — {meta.get('tag', 'quick')} — {meta['date']}",
        "",
        f"> Plan: **{meta.get('plan', {}).get('name', '?')}** · prompt: “{PROMPT}” · max_tokens={meta['max_tokens']} · "
        f"streaming with usage · one sample per model · sequential.",
        f"> Selected **{len(results)}** models from a **{meta.get('catalog_count', '?')}**-model catalog. "
        f"Run started `{meta['started_utc']}`, finished `{meta['finished_utc']}`.",
        "",
        "## Summary",
        "",
        f"- **200 OK:** {summary['ok']} · **errors:** {summary['errors']}",
        f"- **Fastest total:** " + " · ".join(f"{fmt_model(r)} {r['total_s']:.2f}s" for r in summary["fastest"]),
        f"- **Slowest total:** " + " · ".join(f"{fmt_model(r)} {r['total_s']:.2f}s" for r in summary["slowest"]),
        f"- **Cheapest per request:** "
        + " · ".join(f"{fmt_model(r)} {usd(r.get('cost_usd'))}" for r in summary["cheapest"]),
        f"- **Most expensive per request:** "
        + " · ".join(f"{fmt_model(r)} {usd(r.get('cost_usd'))}" for r in summary["priciest"]),
        f"- **Median:** TTFT {summary['median_ttft']:.2f}s · total {summary['median_total']:.2f}s"
        if summary["median_ttft"] is not None
        else "- **Median:** —",
        f"- **Usage delta (gateway meter):** requests **+{dreq}** · settled **+{usd(dcost)}** · allowance **+{dpct:.2f} pp** "
        f"({before.get('percent_used', '?')}% → {after.get('percent_used', '?')}%).",
        "",
        "## Advertised vs enforced",
        "",
        f"- Dashboard/API cost cap: **{usd(float(after.get('cost_cap_usd') or 0))}** for this period "
        f"(`cost_cap_usd`; the CLI calls it an “internal model-cost allowance (not a bill)”).",
        "- Marketing pool: **$200** for Observer. That is a **200× gap** between the only visible meter and the advertised pool.",
        f"- This run spent **{usd(dcost)}** for **{dreq}** requests (average **{usd(dcost / dreq) if dreq else '—'}**/request).",
        "",
        "## Results",
        "",
        "| Model | Status | TTFT | Total | tok/s | Cost | Reply | Served | Notes |",
        "|---|---:|---:|---:|---:|---:|---:|---|---|",
    ]

    rows = sorted(results, key=lambda r: (not is_ok(r), r["total_s"] if r["total_s"] is not None else 1e9))
    for r in rows:
        notes = []
        err = error_text(r.get("error"))
        if err:
            notes.append(err)
        if r.get("reasoning_tokens"):
            notes.append(f"{r['reasoning_tokens']} reasoning")
        if r.get("finish_reason") and r["finish_reason"] != "stop":
            notes.append(f"finish={r['finish_reason']}")
        served = r.get("served_model") or "—"
        reply = "✓" if is_ok(r) and r.get("numbers_ok") else ("✗" if is_ok(r) and r.get("text") else "—")
        status_text = str(r["status"] or "—") + ("*" if r.get("status") == 200 and r.get("error") else "")
        lines.append(
            "| `{model}` | {status} | {ttft} | {total} | {speed} | {cost} | {reply} | {served} | {notes} |".format(
                model=r["model"],
                status=status_text,
                ttft=f"{r['ttft_s']:.2f}s" if r["ttft_s"] is not None else "—",
                total=f"{r['total_s']:.2f}s",
                speed=f"{r['tokens_per_s']:.1f}" if r["tokens_per_s"] is not None else "—",
                cost=usd(r.get("cost_usd")),
                reply=reply,
                served=served,
                notes="; ".join(notes),
            )
        )

    errors = [r for r in results if not is_ok(r)]
    if errors:
        lines += ["", "## Errors", "", "| Model | Status | Error |", "|---|---:|---|"]
        for r in errors:
            msg = error_text(r.get("error")) or r.get("curl_stderr") or "—"
            lines.append(f"| `{r['model']}` | {r['status']} | {msg} |")

    lines += [
        "",
        "**Caveats:** one sample per model; TTFT is first *content* delta (reasoning models can show a long "
        "TTFT while thinking); gateway and upstream load vary; the prompt is short and non-agentic, so this is a "
        "latency/cost sweep, not a coding-quality benchmark. The gateway caps completion tokens at **32,768** "
        "regardless of the larger per-model maxima advertised by `/v1/models`. Cost is the gateway-reported "
        "`usage.cost`, not the plan’s effective credit burn.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--models", nargs="*", default=None)
    parser.add_argument("--all", action="store_true", help="every concrete text/chat model in /v1/models")
    parser.add_argument("--recommended", action="store_true", help="vendor-recommended models + Smart Auto")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--max-tokens", type=int, default=DEFAULT_MAX_TOKENS)
    parser.add_argument("--sleep", type=float, default=1.0)
    parser.add_argument("--timeout-min", type=int, default=90)
    parser.add_argument("--request-timeout", type=int, default=120)
    parser.add_argument("--max-usage-percent", type=float, default=90.0)
    parser.add_argument("--tag", default=None)
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    started = dt.datetime.now(dt.timezone.utc)
    deadline = time.monotonic() + args.timeout_min * 60

    catalog: dict[str, dict] = {}
    try:
        catalog = {m["id"]: m for m in curl_json("/v1/models")["data"]}
    except Exception as exc:
        print(f"warning: could not fetch model catalog: {exc}", flush=True)

    if args.all:
        models = [
            mid
            for mid, m in catalog.items()
            if mid != SMART_AUTO
            and m.get("owned_by") != "alias"
            and m.get("input_token_limit")
            and "text" in (m.get("modality") or "")
        ]
        if SMART_AUTO in catalog:
            models.append(SMART_AUTO)
        models.sort(key=lambda x: (x != SMART_AUTO, x))
    elif args.recommended:
        models = [
            mid
            for mid, m in catalog.items()
            if mid != SMART_AUTO
            and m.get("lucencode_recommended")
            and m.get("owned_by") != "alias"
        ]
        if SMART_AUTO in catalog:
            models.append(SMART_AUTO)
        models.sort(key=lambda x: (x != SMART_AUTO, x))
    elif args.models:
        models = args.models
    else:
        models = DEFAULT_MODELS

    models = list(dict.fromkeys(models))

    if args.limit:
        models = models[: args.limit]

    tag = args.tag or ("all" if args.all else ("recommended" if args.recommended else "quick"))
    if args.dry_run:
        print(f"dry run: {len(models)} models selected from {len(catalog)} catalog entries; tag={tag}")
        print("first:", models[:5])
        print("last:", models[-5:])
        return
    json_path = OUT_DIR / f"lucentracode-{started.strftime('%Y-%m-%d')}-{tag}.json"
    md_path = OUT_DIR / f"lucentracode-{started.strftime('%Y-%m-%d')}-{tag}.md"
    checkpoint_path = json_path.with_suffix(".partial.json")

    existing: dict[str, dict] = {}
    source = json_path if json_path.exists() else checkpoint_path
    if args.resume and source.exists():
        try:
            raw = json.loads(source.read_text())
            rows = raw.get("results", raw)
            if isinstance(rows, dict):
                rows = list(rows.values())
            existing = {r["model"]: r for r in rows if isinstance(r, dict) and r.get("model")}
            print(f"resuming: {len(existing)} cached results from {source.name}", flush=True)
        except Exception as exc:
            print(f"warning: could not read existing results: {exc}", flush=True)

    print("checking gateway availability...", flush=True)
    while True:
        p = probe()
        if p["status"] == 200:
            print("gateway available", flush=True)
            break
        if p["status"] == 401:
            raise SystemExit("gateway rejected the API key")
        if time.monotonic() > deadline:
            print(f"gateway unavailable after wait: HTTP {p['status']} {p['error']}", flush=True)
            return
        print(f"  waiting for a usable slot (HTTP {p['status']})", flush=True)
        time.sleep(15)

    try:
        usage_before = curl_json("/v1/me/usage").get("usage")
    except Exception:
        usage_before = {}

    print(f"benchmarking {len(models)} models (tag={tag}, max_tokens={args.max_tokens})", flush=True)
    results = bench(
        models,
        args.max_tokens,
        args.sleep,
        args.max_usage_percent,
        existing,
        checkpoint_path,
        args.request_timeout,
    )

    try:
        usage_after = curl_json("/v1/me/usage").get("usage")
    except Exception:
        usage_after = {}

    meta = {
        "tag": tag,
        "date": started.strftime("%Y-%m-%d"),
        "started_utc": started.isoformat(),
        "finished_utc": dt.datetime.now(dt.timezone.utc).isoformat(),
        "base_url": BASE,
        "prompt": PROMPT,
        "max_tokens": args.max_tokens,
        "catalog_count": len(catalog),
        "selected_count": len(models),
        "plan": curl_json("/v1/me").get("plan") if catalog else None,
        "usage_before": usage_before,
        "usage_after": usage_after,
        "models": {
            model: {
                k: catalog.get(model, {}).get(k)
                for k in ("upstream_label", "input_token_limit", "max_output_tokens", "modality", "reasoning_levels")
            }
            for model in models
        },
    }
    payload = {"meta": meta, "results": results}
    json_path.write_text(json.dumps(payload, indent=2) + "\n")
    md_path.write_text(markdown(results, meta))
    checkpoint_path.unlink(missing_ok=True)
    print(f"\nwrote {json_path}\nwrote {md_path}", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"benchmark failed: {exc}", file=sys.stderr, flush=True)
        raise
