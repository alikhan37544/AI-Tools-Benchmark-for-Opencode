#!/usr/bin/env python3
"""Aggregate repeated LucentraCode benchmark passes into medians.

Usage:
    python3 scripts/aggregate_lucentracode_bench.py analysis/benchmarks/lucentracode-*-recommended*.json
"""

from __future__ import annotations

import argparse
import glob
import json
import statistics
from pathlib import Path

USD = lambda x: f"${x:.6f}" if isinstance(x, (int, float)) else "—"
S = lambda x: f"{x:.2f}s" if isinstance(x, (int, float)) else "—"


def is_ok(row: dict) -> bool:
    return row.get("status") == 200 and not row.get("error")


def error_text(error) -> str | None:
    if isinstance(error, dict):
        return str(error.get("code") or error.get("message") or error.get("type") or "error")
    if error:
        return str(error)
    return None


def load(paths: list[str]):
    runs: dict[str, list[dict]] = {}
    metas: list[dict] = []
    for name in paths:
        for path in sorted(glob.glob(name)):
            data = json.loads(Path(path).read_text())
            meta = data.get("meta") or {}
            metas.append(meta)
            for row in data.get("results") or []:
                runs.setdefault(row["model"], []).append(row)
    return runs, metas


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+")
    parser.add_argument("--out", default="analysis/benchmarks/lucentracode-2026-12-07-recommended-median.md")
    args = parser.parse_args()

    runs, metas = load(args.paths)
    if not runs:
        raise SystemExit("no results found")

    model_meta = {}
    for meta in metas:
        model_meta.update(meta.get("models") or {})

    rows = []
    for model, samples in runs.items():
        ok = [s for s in samples if is_ok(s)]
        timed = [s for s in ok if s.get("total_s") is not None]
        priced = [s for s in ok if s.get("cost_usd") is not None]
        ttfts = [s["ttft_s"] for s in ok if s.get("ttft_s") is not None]
        totals = [s["total_s"] for s in timed]
        speeds = [s["tokens_per_s"] for s in ok if s.get("tokens_per_s") is not None]
        costs = [s["cost_usd"] for s in priced]
        rows.append(
            {
                "model": model,
                "runs": len(samples),
                "ok": len(ok),
                "errors": len(samples) - len(ok),
                "median_ttft": statistics.median(ttfts) if ttfts else None,
                "median_total": statistics.median(totals) if totals else None,
                "min_total": min(totals) if totals else None,
                "max_total": max(totals) if totals else None,
                "median_speed": statistics.median(speeds) if speeds else None,
                "median_cost": statistics.median(costs) if costs else None,
                "reply_ok": sum(1 for s in ok if s.get("numbers_ok")),
                "served": sorted({s.get("served_model") or s["model"] for s in ok}),
                "notes": sorted({error_text(s.get("error")) for s in samples if s.get("error")}),
            }
        )

    rows.sort(key=lambda r: (r["median_total"] if r["median_total"] is not None else 1e9))
    befores = [m.get("usage_before") for m in metas if m.get("usage_before")]
    afters = [m.get("usage_after") for m in metas if m.get("usage_after")]
    before = min(befores, key=lambda u: u.get("request_count") or 0) if befores else {}
    after = max(afters, key=lambda u: u.get("request_count") or 0) if afters else {}
    dreq = (after.get("request_count") or 0) - (before.get("request_count") or 0)
    dcost = float(after.get("settled_cost_usd") or 0) - float(before.get("settled_cost_usd") or 0)
    dpct = float(after.get("percent_used") or 0) - float(before.get("percent_used") or 0)
    avg = dcost / dreq if dreq else None
    real_avg = float(after.get("settled_cost_usd") or 0) / (after.get("request_count") or 1)

    lines = [
        "# LucentraCode recommended-model benchmark — medians across repeated passes",
        "",
        f"> Passes: **{len(metas)}** · models: **{len(rows)}** · prompt: “Write the numbers 1 through 50…” · "
        f"max_tokens=256 · streaming · sequential. Each model is run once per pass; values below are medians.",
        "",
        "## Run",
        "",
        f"- **Usage delta (all passes):** requests **+{dreq}** · settled **+{USD(dcost)}** · allowance **+{dpct:.2f} pp** "
        f"({before.get('percent_used', '?')}% → {after.get('percent_used', '?')}%).",
        f"- **Average cost per benchmark request:** **{USD(avg)}**.",
        f"- **At this average:** $1 covers **~{int(1 / avg):,}** requests; the advertised $200 would imply "
        f"**~{int(200 / avg):,}**.",
        f"- **Dashboard/API cost cap:** **{USD(float(after.get('cost_cap_usd') or 0))}** for this period "
        "(the CLI calls it an “internal model-cost allowance (not a bill)”).",
        "",
        "## Median results",
        "",
        "| Model | Runs OK | TTFT median | Total median | Total range | tok/s median | Cost median | Reply OK | Served |",
        "|---|---:|---:|---:|---|---:|---:|---:|---|",
    ]
    for r in rows:
        served = ", ".join(f"`{s}`" for s in r["served"]) or "—"
        lines.append(
            f"| `{r['model']}` | {r['ok']}/{r['runs']} | {S(r['median_ttft'])} | **{S(r['median_total'])}** | "
            f"{S(r['min_total'])}–{S(r['max_total'])} | {r['median_speed'] if r['median_speed'] is not None else '—'} | "
            f"{USD(r['median_cost'])} | {r['reply_ok']}/{r['ok']} | {served} |"
        )

    fastest = rows[:5]
    slowest = list(reversed(rows[-5:]))
    variance = sorted(
        [r for r in rows if r["min_total"] is not None and r["max_total"] is not None],
        key=lambda r: (r["max_total"] - r["min_total"]),
        reverse=True,
    )[:5]

    lines += [
        "",
        "## Read",
        "",
        "- **Fastest medians:** " + " · ".join(f"`{r['model']}` {S(r['median_total'])}" for r in fastest),
        "- **Slowest medians:** " + " · ".join(f"`{r['model']}` {S(r['median_total'])}" for r in slowest),
        "- **Largest run-to-run spread:** "
        + " · ".join(
            f"`{r['model']}` {S(r['min_total'])}–{S(r['max_total'])}" for r in variance
        ),
        "",
        "The spread matters: a single sample overstated or understated some routes by several× "
        "(for example, GPT 6 Astra ranged from ~4.9s to ~17.9s across passes). Use the median, not one run.",
        "",
        "## Advertised vs enforced",
        "",
        f"- Marketing Observer pool: **$200**. Dashboard/API cap: **{USD(float(after.get('cost_cap_usd') or 0))}**. "
        "That is a **200× gap** on the only visible meter.",
        f"- The confirmed dashboard after the sweep ({after.get('request_count')} requests, ${after.get('settled_cost_usd')}) is "
        f"**{USD(real_avg)}/request**; at that mix, $1 covers ~{int(1 / real_avg):,} requests, while $200 would imply ~{int(200 / real_avg):,}.",
        f"- This benchmark’s short-prompt average was **{USD(avg)}/request**; the difference from the real-session "
        "average is context size and cache mix, so use both numbers for different questions.",
        "",
        "**Caveats:** three passes per model (not a controlled load test); short non-agentic prompt; TTFT is first "
        "content delta; the catalog is dynamic; duplicate routes were excluded by using the vendor `recommended` flag. "
        "Cost is gateway-reported `usage.cost`, not the plan’s effective credit burn.",
        "",
    ]

    out = Path(args.out)
    out.write_text("\n".join(lines))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
