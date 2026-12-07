#!/usr/bin/env python3
"""Build the LucentraCode value report from repeated benchmark passes.

Outputs:
  analysis/benchmarks/lucentracode-2026-12-07-value.json
  analysis/benchmarks/lucentracode-2026-12-07-value.md

Metrics per model (medians over the passes):
  internal $/request  — gateway usage.cost
  official $/request  — published official_in/out applied to the same tokens
  multiplier          — official ÷ internal
  req/$1              — 1 ÷ internal
  AA/$1               — AA index ÷ internal
  TTFT / total / tok/s
"""

from __future__ import annotations

import datetime as dt
import glob
import json
import statistics
import subprocess
from collections import defaultdict
from pathlib import Path

BASE = "https://lucencode-gateway.blacksmoke-eaef5c7c.centralindia.azurecontainerapps.io"
KEY_FILE = Path.home() / ".secrets" / "lucentracode-key"
OUT = Path(__file__).resolve().parent.parent / "analysis" / "benchmarks"

AA = {
    "cb/deepseek-v4.1-flash": 32,
    "cb/glm-5.3": 32,
    "cb/gpt-5.4": None,
    "cb/gpt-5.6-luna": 24,
    "cb/kimi-k3": 17,  # AA scores low variant only
    "cb/minimax-m3.1-flash": 29,
    "cc/claude-haiku-5-5": 37,
    "cc/claude-opus-5-5": 59,
    "cc/claude-sonnet-5-5": 55,
    "cx/gpt-5.6-terra": None,
    "cx/gpt-6-astra": 57,
    "cx/gpt-6-luna": 28,
    "cx/gpt-6-sol": 44,
    "cx/gpt-6.1-sol": 55,
    "cx/gpt-6.1-terra": 51,
    "lucencode/smart-auto": 29,  # routes to cb/minimax-m3.1-flash
    "zai/glm-5.3-flash": 28,
}
AA_NOTE = {
    "cb/kimi-k3": "AA 17 is the low variant; max unscored; 2/3 passes hit the 256-token cap",
    "lucencode/smart-auto": "routes to cb/minimax-m3.1-flash; AA taken from that route",
}


def key() -> str:
    return KEY_FILE.read_text().strip()


def fetch_models() -> dict[str, dict]:
    out = subprocess.run(
        ["curl", "-sS", "-m", "30", "-H", f"Authorization: Bearer {key()}", f"{BASE}/v1/models"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return {m["id"]: m for m in json.loads(out)["data"]}


def pricing_for(models: dict[str, dict], model: str, served: str | None):
    m = models.get(model) or {}
    if m.get("pricing"):
        return m["pricing"], model
    if served and served in models and models[served].get("pricing"):
        return models[served]["pricing"], served
    return None, model


def main() -> None:
    models = fetch_models()
    rows: dict[str, list[dict]] = defaultdict(list)

    for path in glob.glob(str(OUT / "lucentracode-*-recommended*.json")):
        data = json.loads(Path(path).read_text())
        for row in data.get("results") or []:
            if row.get("status") != 200 or row.get("error"):
                continue
            usage = row.get("usage") or {}
            prompt = usage.get("prompt_tokens") or 0
            completion = usage.get("completion_tokens") or 0
            internal = usage.get("cost")
            price, used = pricing_for(models, row["model"], row.get("served_model"))
            if internal is None or not price:
                continue
            official = None
            if price.get("official_in") is not None and price.get("official_out") is not None:
                official = (prompt * price["official_in"] + completion * price["official_out"]) / 1_000_000
            rows[row["model"]].append(
                {
                    "internal": internal,
                    "official": official,
                    "ttft": row.get("ttft_s"),
                    "total": row.get("total_s"),
                    "speed": row.get("tokens_per_s"),
                    "served": row.get("served_model"),
                    "price": price,
                    "used": used,
                    "prompt": prompt,
                    "completion": completion,
                }
            )

    out_models = []
    for model, samples in rows.items():
        internal = statistics.median(s["internal"] for s in samples)
        official_values = [s["official"] for s in samples if s["official"] is not None]
        official = statistics.median(official_values) if official_values else None
        price = samples[0]["price"]
        meta = models.get(model) or {}
        aa = AA.get(model)
        out_models.append(
            {
                "id": model,
                "name": meta.get("upstream_label") or (samples[0]["served"] or model),
                "provider": "LucentraCode",
                "served": sorted({s["served"] for s in samples if s["served"]}),
                "aa": aa,
                "aaNote": AA_NOTE.get(model),
                "internal": round(internal, 8),
                "official": round(official, 8) if official is not None else None,
                "multiplier": round(official / internal, 2) if official and internal else None,
                "req_per_dollar": round(1 / internal, 0) if internal else None,
                "aa_per_dollar": round(aa / internal, 0) if aa and internal else None,
                "ttft": round(statistics.median(s["ttft"] for s in samples if s["ttft"] is not None), 3),
                "total": round(statistics.median(s["total"] for s in samples if s["total"] is not None), 3),
                "speed": round(statistics.median(s["speed"] for s in samples if s["speed"] is not None), 1),
                "ctx": meta.get("input_token_limit"),
                "official_in": price.get("official_in"),
                "official_out": price.get("official_out"),
                "min_ask_in": price.get("min_ask_in"),
                "min_ask_out": price.get("min_ask_out"),
                "samples": len(samples),
            }
        )

    by_mult = sorted([m for m in out_models if m["multiplier"]], key=lambda m: -m["multiplier"])
    by_usage = sorted(out_models, key=lambda m: -m["req_per_dollar"])
    by_aa = sorted([m for m in out_models if m["aa_per_dollar"]], key=lambda m: -m["aa_per_dollar"])

    # Pareto frontier on AA vs internal cost
    pareto = []
    best_aa = -1
    for m in sorted([m for m in out_models if m["aa"]], key=lambda m: (m["internal"], -m["aa"])):
        if m["aa"] > best_aa:
            pareto.append(m)
            best_aa = m["aa"]

    picks = {
        "highest_multiplier": by_mult[:5],
        "maximum_usage": by_usage[:8],
        "best_balance": {
            "pareto": pareto,
            "quality_usage": next(m for m in out_models if m["id"] == "cx/gpt-6.1-terra"),
            "speed_quality": next(m for m in out_models if m["id"] == "cc/claude-sonnet-5-5"),
            "max_quality": next(m for m in out_models if m["id"] == "cc/claude-opus-5-5"),
            "max_usage": next(m for m in out_models if m["id"] == "cb/deepseek-v4.1-flash"),
        },
    }

    payload = {
        "generated": dt.datetime.now(dt.timezone.utc).isoformat(),
        "plan": "Observer",
        "meter": {"cost_cap_usd": 1.0, "requests_used": 231, "percent_used": 4.14},
        "method": "medians over 3 passes; internal = gateway usage.cost; official = official_in/out on the same prompt/completion tokens (no cache on the short prompt)",
        "models": sorted(out_models, key=lambda m: -(m["aa_per_dollar"] or 0)),
        "picks": picks,
    }
    json_path = OUT / "lucentracode-2026-12-07-value.json"
    json_path.write_text(json.dumps(payload, indent=2) + "\n")

    usd = lambda x: f"${x:.6f}" if isinstance(x, (int, float)) else "—"
    S = lambda x: f"{x:.2f}s" if isinstance(x, (int, float)) else "—"

    lines = [
        "# LucentraCode value lab — multiplier, usage, balance",
        "",
        f"> Measured medians over **3 passes** of the 17 vendor-recommended routes. Prompt: 1–50, "
        f"`max_tokens=256`. Internal = gateway `usage.cost`; official = `official_in/out` applied to the "
        f"same prompt/completion tokens (no cache on the short prompt).",
        "",
        "## 1. Highest multiplier (official list ÷ internal)",
        "",
        "| Model | Multiplier | Internal $/req | Official $/req | AA | req/$1 | Total |",
        "|---|---:|---:|---:|---:|---:|---:|",
    ]
    for m in by_mult[:8]:
        lines.append(
            f"| `{m['id']}` | **{m['multiplier']:.2f}×** | {usd(m['internal'])} | {usd(m['official'])} | "
            f"{m['aa'] if m['aa'] is not None else 'n/m'} | {m['req_per_dollar']:,.0f} | {S(m['total'])} |"
        )
    lines += [
        "",
        "**Read:** the multiplier is a discount on the *official list*, not a quality signal. **Kimi K3** has the "
        "biggest discount (58.8×) but AA 17 (low variant) and a 256-token cap in one pass. **GLM 5.3** is the best "
        "*usable* multiplier: 52.5×, AA 32, ~100k req/$1. DeepSeek/MiniMax/GLM-Flash are 6–10× at the cheap tier.",
        "",
        "## 2. Maximum usage (requests per $1 internal)",
        "",
        "| Model | req/$1 | Internal $/req | AA | Total | Multiplier |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for m in by_usage[:10]:
        lines.append(
            f"| `{m['id']}` | **{m['req_per_dollar']:,.0f}** | {usd(m['internal'])} | "
            f"{m['aa'] if m['aa'] is not None else 'n/m'} | {S(m['total'])} | "
            f"{m['multiplier']:.2f}× |" if m["multiplier"] else
            f"| `{m['id']}` | **{m['req_per_dollar']:,.0f}** | {usd(m['internal'])} | "
            f"{m['aa'] if m['aa'] is not None else 'n/m'} | {S(m['total'])} | — |"
        )
    lines += [
        "",
        "**Read:** the hosted cheap routes tie at **~100k short requests per $1** (DeepSeek, GLM 5.3, MiniMax, "
        "GLM-Flash, Smart Auto). GPT 6 Luna is ~92k but 9.90s median; Haiku is 42k at 1.15s. On the real-session "
        "mix the *overall* capacity is ~5,583 requests/$1, so treat these as model-selection indices, not your "
        "monthly count.",
        "",
        "## 3. Best balance — AA vs internal cost",
        "",
        "| Tier | Model | AA | Internal $/req | req/$1 | Total | Multiplier |",
        "|---|---|---:|---:|---:|---:|---:|",
    ]
    for m in pareto:
        lines.append(
            f"| Pareto | `{m['id']}` | {m['aa']} | {usd(m['internal'])} | {m['req_per_dollar']:,.0f} | "
            f"{S(m['total'])} | {m['multiplier']:.2f}× |"
        )
    lines += [
        "",
        "### Picks by objective",
        "",
        "| Objective | Pick | Why |",
        "|---|---|---|",
        f"| **Best balance (quality + usage)** | `{picks['best_balance']['quality_usage']['id']}` | "
        f"AA {picks['best_balance']['quality_usage']['aa']}, "
        f"{picks['best_balance']['quality_usage']['req_per_dollar']:,.0f} req/$1, "
        f"{S(picks['best_balance']['quality_usage']['total'])}, "
        f"{picks['best_balance']['quality_usage']['multiplier']:.2f}× |",
        f"| **Best speed + quality** | `{picks['best_balance']['speed_quality']['id']}` | "
        f"AA {picks['best_balance']['speed_quality']['aa']}, "
        f"{picks['best_balance']['speed_quality']['req_per_dollar']:,.0f} req/$1, "
        f"{S(picks['best_balance']['speed_quality']['total'])}, "
        f"{picks['best_balance']['speed_quality']['multiplier']:.2f}× |",
        f"| **Max quality** | `{picks['best_balance']['max_quality']['id']}` | "
        f"AA {picks['best_balance']['max_quality']['aa']}, "
        f"{S(picks['best_balance']['max_quality']['total'])}, "
        f"{picks['best_balance']['max_quality']['req_per_dollar']:,.0f} req/$1 |",
        f"| **Max usage** | `{picks['best_balance']['max_usage']['id']}` | "
        f"AA {picks['best_balance']['max_usage']['aa']}, "
        f"{picks['best_balance']['max_usage']['req_per_dollar']:,.0f} req/$1, "
        f"{S(picks['best_balance']['max_usage']['total'])} — use Go for bulk |",
        "",
        "**Best balance overall:** **GPT 6.1 Terra** is the Pareto knee — AA 51 at $0.000110/req, ~9.1k req/$1, "
        "3.47s. If speed matters more, **Claude Sonnet 5.5** gives AA 55 at 1.52s and ~3.0k req/$1. "
        "**Opus 5.5** is the AA 59 ceiling; **DeepSeek V4.1 Flash** is the volume floor.",
        "",
        "## Full table",
        "",
        "| Model | AA | Internal $/req | Official $/req | × | req/$1 | AA/$1 | TTFT | Total | tok/s |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for m in sorted(out_models, key=lambda m: -(m["aa"] or -1)):
        lines.append(
            f"| `{m['id']}` | {m['aa'] if m['aa'] is not None else 'n/m'} | {usd(m['internal'])} | "
            f"{usd(m['official'])} | {m['multiplier']:.2f}× | {m['req_per_dollar']:,.0f} | "
            f"{m['aa_per_dollar']:,.0f} | {S(m['ttft'])} | {S(m['total'])} | {m['speed']:.1f} |"
            if m["multiplier"] and m["aa_per_dollar"] else
            f"| `{m['id']}` | {m['aa'] if m['aa'] is not None else 'n/m'} | {usd(m['internal'])} | "
            f"{usd(m['official'])} | — | {m['req_per_dollar']:,.0f} | — | {S(m['ttft'])} | {S(m['total'])} | {m['speed']:.1f} |"
        )
    lines += [
        "",
        "**Caveats:** AA scores are v5.0.2 from the repo; GPT 5.4 and GPT 5.6 Terra are n/m; Kimi K3 is the low-only "
        "AA 17. The official $/req uses a short prompt with no cache; a real-session official cost is higher and "
        "cache-dependent (§11.7). req/$1 is a short-prompt index; the measured real-session capacity is ~5,583 "
        "requests/$1. The gateway’s internal cost is wholesale (`min_ask`-like), not official list.",
        "",
    ]
    md_path = OUT / "lucentracode-2026-12-07-value.md"
    md_path.write_text("\n".join(lines))
    print(f"wrote {json_path}\nwrote {md_path}")


if __name__ == "__main__":
    main()
