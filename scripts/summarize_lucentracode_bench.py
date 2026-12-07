#!/usr/bin/env python3
"""Summarize a LucentraCode benchmark JSON.

Groups the concrete routes by upstream model label, picks the fastest/cheapest
route for each, and writes a compact markdown summary next to the raw JSON.

Usage:
    python3 scripts/summarize_lucentracode_bench.py analysis/benchmarks/lucentracode-2026-12-07-all.json
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
from collections import Counter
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


def label_for(row: dict, meta: dict) -> str:
    info = (meta.get("models") or {}).get(row["model"]) or {}
    label = info.get("upstream_label") or row.get("served_model") or row["model"]
    return str(label).strip()


def cost_of(row: dict):
    value = row.get("cost_usd")
    if value is None:
        value = (row.get("usage") or {}).get("cost")
    return value


def reply_ok(row: dict) -> bool:
    if row.get("numbers_ok") is not None:
        return bool(row["numbers_ok"])
    text = row.get("text") or ""
    found = {int(x) for x in re.findall(r"\b\d{1,2}\b", text)}
    return set(range(1, 51)).issubset(found)


def summarize(data: dict) -> str:
    meta = data.get("meta") or {}
    results = data.get("results") or []
    ok = [r for r in results if is_ok(r)]
    errors = [r for r in results if not is_ok(r)]
    before = meta.get("usage_before") or {}
    after = meta.get("usage_after") or {}
    dreq = (after.get("request_count") or 0) - (before.get("request_count") or 0)
    dcost = float(after.get("settled_cost_usd") or 0) - float(before.get("settled_cost_usd") or 0)
    dpct = float(after.get("percent_used") or 0) - float(before.get("percent_used") or 0)

    groups: dict[str, list[dict]] = {}
    for row in ok:
        groups.setdefault(label_for(row, meta), []).append(row)

    group_rows = []
    for label, routes in groups.items():
        timed = [r for r in routes if r.get("total_s") is not None]
        priced = [r for r in routes if cost_of(r) is not None]
        infos = [((meta.get("models") or {}).get(r["model"]) or {}) for r in routes]
        ctx = max([int(i.get("input_token_limit") or 0) for i in infos] or [0])
        modalities = sorted({m for i in infos for m in str(i.get("modality") or "").split(",") if m})
        fastest = min(timed, key=lambda r: r["total_s"]) if timed else None
        cheapest = min(priced, key=cost_of) if priced else None
        group_rows.append(
            {
                "label": label,
                "routes": routes,
                "count": len(routes),
                "ok": len([r for r in routes if reply_ok(r)]),
                "fastest": fastest,
                "cheapest": cheapest,
                "median_total": statistics.median([r["total_s"] for r in timed]) if timed else None,
                "min_cost": cost_of(cheapest) if cheapest else None,
                "max_cost": max([cost_of(r) for r in priced], default=None),
                "ctx": ctx,
                "modalities": modalities,
            }
        )

    group_rows.sort(key=lambda g: g["label"].lower())
    fastest_all = sorted([r for r in ok if r.get("total_s") is not None], key=lambda r: r["total_s"])[:25]
    cheapest_all = sorted([r for r in ok if cost_of(r) is not None], key=cost_of)[:25]
    statuses = Counter(str(r.get("status")) for r in results)
    prefixes = Counter(r["model"].split("/")[0] if "/" in r["model"] else "root" for r in results)

    lines = [
        f"# LucentraCode benchmark summary — {meta.get('tag', '?')} — {meta.get('date', '?')}",
        "",
        f"> Plan **{(meta.get('plan') or {}).get('name', '?')}** · selected **{meta.get('selected_count', len(results))}** "
        f"from a **{meta.get('catalog_count', '?')}**-model catalog · one sample per route · sequential · "
        f"started `{meta.get('started_utc')}` · finished `{meta.get('finished_utc')}`.",
        "",
        "## Run",
        "",
        f"- **200 OK:** {statuses.get('200', 0)} · **errors:** {len(errors)} · statuses: "
        + ", ".join(f"{k}×{v}" for k, v in statuses.most_common()),
        f"- **Unique upstream labels:** {len(group_rows)} across **{len(ok)}** successful routes",
        f"- **Usage delta:** requests **+{dreq}** · settled **+{USD(dcost)}** · allowance **+{dpct:.2f} pp** "
        f"({before.get('percent_used', '?')}% → {after.get('percent_used', '?')}%)",
        f"- **Average cost per successful request:** {USD(dcost / dreq) if dreq else '—'}",
        f"- **Median route latency:** {S(statistics.median([r['total_s'] for r in ok])) if ok else '—'}",
        "",
        "## Advertised vs enforced",
        "",
        f"- Dashboard/API `cost_cap_usd`: **{USD(float(after.get('cost_cap_usd') or 0))}** for this period "
        "(the CLI labels it an “internal model-cost allowance (not a bill)”).",
        "- Marketing Observer pool: **$200**. The only visible meter is **200× smaller**.",
        f"- This run spent **{USD(dcost)}** on **{dreq}** requests. Extrapolating the measured average, "
        f"$1 covers roughly **{int(1 / (dcost / dreq)) if dreq and dcost else 0:,}** requests; $200 would imply "
        f"**{int(200 / (dcost / dreq)) if dreq and dcost else 0:,}**.",
        "",
        "## Best route per upstream model",
        "",
        "| Upstream model | Routes | Reply OK | Fastest route | Fastest | Cheapest route | Min $/req | Median total | Context | Modalities |",
        "|---|---:|---:|---|---:|---|---:|---:|---:|---|",
    ]
    for g in group_rows:
        f = g["fastest"]
        c = g["cheapest"]
        lines.append(
            "| {label} | {count} | {ok}/{count} | `{froute}` | {ftotal} | `{croute}` | {cost} | {median} | {ctx} | {mods} |".format(
                label=g["label"],
                count=g["count"],
                ok=g["ok"],
                froute=f["model"] if f else "—",
                ftotal=S(f["total_s"]) if f else "—",
                croute=c["model"] if c else "—",
                cost=USD(g["min_cost"]),
                median=S(g["median_total"]),
                ctx=f"{g['ctx']:,}" if g["ctx"] else "—",
                mods=",".join(g["modalities"]) or "—",
            )
        )

    lines += ["", "## Top 25 fastest routes", "", "| Route | Served | Total | TTFT | tok/s | Cost | Reply |", "|---|---|---:|---:|---:|---:|---|"]
    for r in fastest_all:
        lines.append(
            f"| `{r['model']}` | `{r.get('served_model') or '—'}` | {S(r['total_s'])} | {S(r.get('ttft_s'))} | "
            f"{r['tokens_per_s'] if r.get('tokens_per_s') is not None else '—'} | {USD(r.get('cost_usd'))} | "
            f"{'✓' if r.get('numbers_ok') else '✗'} |"
        )

    lines += ["", "## Top 25 cheapest routes", "", "| Route | Total | tok/s | Cost | Reply |", "|---|---:|---:|---:|---|"]
    for r in cheapest_all:
        lines.append(
            f"| `{r['model']}` | {S(r['total_s'])} | {r['tokens_per_s'] if r.get('tokens_per_s') is not None else '—'} | "
            f"{USD(cost_of(r))} | {'✓' if reply_ok(r) else '✗'} |"
        )

    lines += [
        "",
        "## Route prefixes",
        "",
        "| Prefix | Routes |",
        "|---|---:|",
        *[f"| `{p}` | {n} |" for p, n in prefixes.most_common()],
    ]

    if errors:
        lines += ["", "## Errors", "", "| Route | Status | Error |", "|---|---:|---|"]
        for r in errors:
            msg = error_text(r.get("error")) or r.get("curl_stderr") or "—"
            lines.append(f"| `{r['model']}` | {r.get('status')} | {msg} |")

    lines += [
        "",
        "**Caveats:** one sample per route; short non-agentic prompt; TTFT is first content delta; "
        "the catalog is dynamic (the selected set is whatever `/v1/models` returned at run time), and duplicate "
        "routes can front the same upstream model. Cost is the gateway-reported `usage.cost`, not the plan’s "
        "effective credit burn. This is a latency/cost sweep, not a coding-quality benchmark.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("json_path")
    parser.add_argument("--out", default=None)
    args = parser.parse_args()
    path = Path(args.json_path)
    data = json.loads(path.read_text())
    out = Path(args.out) if args.out else path.with_suffix(".summary.md")
    out.write_text(summarize(data))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
