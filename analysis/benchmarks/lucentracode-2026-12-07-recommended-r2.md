# LucentraCode benchmark — recommended-r2 — 2026-12-07

> Plan: **Observer** · prompt: “Write the numbers 1 through 50 separated by single spaces. No other text.” · max_tokens=256 · streaming with usage · one sample per model · sequential.
> Selected **17** models from a **560**-model catalog. Run started `2026-12-07T14:35:58.439305+00:00`, finished `2026-12-07T14:37:07.036160+00:00`.

## Summary

- **200 OK:** 17 · **errors:** 0
- **Fastest total:** `cc/claude-haiku-5-5` 1.11s · `cc/claude-sonnet-5-5` 1.33s · `cc/claude-opus-5-5` 1.62s · `cb/deepseek-v4.1-flash` 1.90s · `cb/minimax-m3.1-flash` 1.96s
- **Slowest total:** `cx/gpt-6-luna` 9.33s · `cb/kimi-k3` 4.88s · `cx/gpt-6.1-sol` 4.78s · `zai/glm-5.3-flash` 4.50s · `cx/gpt-6-astra` 4.41s
- **Cheapest per request:** `lucencode/smart-auto` → `cb/minimax-m3.1-flash` $0.000010 · `cb/deepseek-v4.1-flash` $0.000010 · `cb/glm-5.3` $0.000010 · `cb/minimax-m3.1-flash` $0.000010 · `zai/glm-5.3-flash` $0.000010
- **Most expensive per request:** `cb/gpt-5.4` $0.000876 · `cx/gpt-6-astra` $0.000822 · `cc/claude-opus-5-5` $0.000793 · `cc/claude-sonnet-5-5` $0.000335 · `cx/gpt-5.6-terra` $0.000260
- **Median:** TTFT 1.96s · total 3.42s
- **Usage delta (gateway meter):** requests **+17** · settled **+$0.003741** · allowance **+0.38 pp** (3.39% → 3.77%).

## Advertised vs enforced

- Dashboard/API cost cap: **$1.000000** for this period (`cost_cap_usd`; the CLI calls it an “internal model-cost allowance (not a bill)”).
- Marketing pool: **$200** for Observer. That is a **200× gap** between the only visible meter and the advertised pool.
- This run spent **$0.003741** for **17** requests (average **$0.000220**/request).

## Results

| Model | Status | TTFT | Total | tok/s | Cost | Reply | Served | Notes |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `cc/claude-haiku-5-5` | 200 | 0.81s | 1.11s | 90.8 | $0.000024 | ✓ | cc/claude-haiku-5-5 |  |
| `cc/claude-sonnet-5-5` | 200 | 0.91s | 1.33s | 76.0 | $0.000335 | ✓ | cc/claude-sonnet-5-5 |  |
| `cc/claude-opus-5-5` | 200 | 1.01s | 1.62s | 62.5 | $0.000793 | ✓ | cc/claude-opus-5-5 |  |
| `cb/deepseek-v4.1-flash` | 200 | 1.88s | 1.90s | 67.3 | $0.000010 | ✓ | cb/deepseek-v4.1-flash | 28 reasoning |
| `cb/minimax-m3.1-flash` | 200 | 1.96s | 1.96s | 59.1 | $0.000010 | ✓ | cb/minimax-m3.1-flash | 14 reasoning |
| `lucencode/smart-auto` | 200 | 2.38s | 2.38s | 49.1 | $0.000010 | ✓ | cb/minimax-m3.1-flash | 15 reasoning |
| `cb/gpt-5.6-luna` | 200 | 1.82s | 2.46s | 42.0 | $0.000061 | ✓ | cb/gpt-5.6-luna |  |
| `cb/glm-5.3` | 200 | 2.28s | 2.47s | 43.8 | $0.000010 | ✓ | cb/glm-5.3 | 8 reasoning |
| `cb/gpt-5.4` | 200 | 2.96s | 3.42s | 33.4 | $0.000876 | ✓ | cb/gpt-5.4 | 9 reasoning |
| `cx/gpt-6.1-terra` | 200 | 1.58s | 3.46s | 29.8 | $0.000110 | ✓ | cx/gpt-6.1-terra |  |
| `cx/gpt-6-sol` | 200 | 1.71s | 3.47s | 29.7 | $0.000164 | ✓ | cx/gpt-6-sol |  |
| `cx/gpt-5.6-terra` | 200 | 1.22s | 3.56s | 28.9 | $0.000260 | ✓ | cx/gpt-5.6-terra |  |
| `cx/gpt-6-astra` | 200 | 2.04s | 4.41s | 23.3 | $0.000822 | ✓ | cx/gpt-6-astra |  |
| `zai/glm-5.3-flash` | 200 | 4.33s | 4.50s | 25.1 | $0.000010 | ✓ | zai/glm-5.3-flash | 12 reasoning |
| `cx/gpt-6.1-sol` | 200 | 2.06s | 4.78s | 21.5 | $0.000164 | ✓ | cx/gpt-6.1-sol |  |
| `cb/kimi-k3` | 200 | 4.62s | 4.88s | 51.8 | $0.000070 | ✓ | cb/kimi-k3 | 144 reasoning |
| `cx/gpt-6-luna` | 200 | 6.95s | 9.33s | 12.3 | $0.000011 | ✓ | cx/gpt-6-luna |  |

**Caveats:** one sample per model; TTFT is first *content* delta (reasoning models can show a long TTFT while thinking); gateway and upstream load vary; the prompt is short and non-agentic, so this is a latency/cost sweep, not a coding-quality benchmark. The gateway caps completion tokens at **32,768** regardless of the larger per-model maxima advertised by `/v1/models`. Cost is the gateway-reported `usage.cost`, not the plan’s effective credit burn.
