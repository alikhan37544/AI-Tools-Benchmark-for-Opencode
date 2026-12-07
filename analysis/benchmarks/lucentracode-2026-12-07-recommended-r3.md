# LucentraCode benchmark — recommended-r3 — 2026-12-07

> Plan: **Observer** · prompt: “Write the numbers 1 through 50 separated by single spaces. No other text.” · max_tokens=256 · streaming with usage · one sample per model · sequential.
> Selected **17** models from a **560**-model catalog. Run started `2026-12-07T14:37:07.294820+00:00`, finished `2026-12-07T14:38:25.443366+00:00`.

## Summary

- **200 OK:** 17 · **errors:** 0
- **Fastest total:** `cc/claude-haiku-5-5` 1.23s · `cc/claude-opus-5-5` 1.53s · `cb/deepseek-v4.1-flash` 1.72s · `zai/glm-5.3-flash` 1.83s · `cb/minimax-m3.1-flash` 2.06s
- **Slowest total:** `cx/gpt-6-luna` 20.50s · `cb/kimi-k3` 5.20s · `cx/gpt-6.1-sol` 3.92s · `cx/gpt-6-astra` 3.92s · `cx/gpt-6-sol` 3.75s
- **Cheapest per request:** `lucencode/smart-auto` → `cb/minimax-m3.1-flash` $0.000010 · `cb/deepseek-v4.1-flash` $0.000010 · `cb/glm-5.3` $0.000010 · `cb/minimax-m3.1-flash` $0.000010 · `zai/glm-5.3-flash` $0.000010
- **Most expensive per request:** `cb/gpt-5.4` $0.000869 · `cx/gpt-6-astra` $0.000822 · `cc/claude-opus-5-5` $0.000793 · `cc/claude-sonnet-5-5` $0.000335 · `cx/gpt-5.6-terra` $0.000260
- **Median:** TTFT 2.04s · total 3.22s
- **Usage delta (gateway meter):** requests **+17** · settled **+$0.003702** · allowance **+0.37 pp** (3.77% → 4.14%).

## Advertised vs enforced

- Dashboard/API cost cap: **$1.000000** for this period (`cost_cap_usd`; the CLI calls it an “internal model-cost allowance (not a bill)”).
- Marketing pool: **$200** for Observer. That is a **200× gap** between the only visible meter and the advertised pool.
- This run spent **$0.003702** for **17** requests (average **$0.000218**/request).

## Results

| Model | Status | TTFT | Total | tok/s | Cost | Reply | Served | Notes |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `cc/claude-haiku-5-5` | 200 | 0.93s | 1.23s | 81.9 | $0.000024 | ✓ | cc/claude-haiku-5-5 |  |
| `cc/claude-opus-5-5` | 200 | 0.91s | 1.53s | 66.0 | $0.000793 | ✓ | cc/claude-opus-5-5 |  |
| `cb/deepseek-v4.1-flash` | 200 | 1.71s | 1.72s | 76.0 | $0.000010 | ✓ | cb/deepseek-v4.1-flash | 31 reasoning |
| `zai/glm-5.3-flash` | 200 | 1.78s | 1.83s | 60.0 | $0.000010 | ✓ | zai/glm-5.3-flash | 9 reasoning |
| `cb/minimax-m3.1-flash` | 200 | 2.06s | 2.06s | 54.4 | $0.000010 | ✓ | cb/minimax-m3.1-flash | 10 reasoning |
| `cb/glm-5.3` | 200 | 2.01s | 2.15s | 52.4 | $0.000010 | ✓ | cb/glm-5.3 | 13 reasoning |
| `lucencode/smart-auto` | 200 | 1.66s | 2.20s | 45.8 | $0.000010 | ✓ | cb/minimax-m3.1-flash |  |
| `cb/gpt-5.6-luna` | 200 | 2.26s | 2.92s | 35.2 | $0.000061 | ✓ | cb/gpt-5.6-luna |  |
| `cb/gpt-5.4` | 200 | 2.89s | 3.22s | 35.1 | $0.000869 | ✓ | cb/gpt-5.4 | 8 reasoning |
| `cx/gpt-6.1-terra` | 200 | 1.85s | 3.47s | 29.7 | $0.000110 | ✓ | cx/gpt-6.1-terra |  |
| `cx/gpt-5.6-terra` | 200 | 1.23s | 3.55s | 29.0 | $0.000260 | ✓ | cx/gpt-5.6-terra |  |
| `cc/claude-sonnet-5-5` | 200 | 3.17s | 3.62s | 27.9 | $0.000335 | ✓ | cc/claude-sonnet-5-5 |  |
| `cx/gpt-6-sol` | 200 | 2.04s | 3.75s | 27.5 | $0.000164 | ✓ | cx/gpt-6-sol |  |
| `cx/gpt-6-astra` | 200 | 2.54s | 3.92s | 26.3 | $0.000822 | ✓ | cx/gpt-6-astra |  |
| `cx/gpt-6.1-sol` | 200 | 2.08s | 3.92s | 26.2 | $0.000164 | ✓ | cx/gpt-6.1-sol |  |
| `cb/kimi-k3` | 200 | 4.64s | 5.20s | 25.0 | $0.000038 | ✓ | cb/kimi-k3 | 21 reasoning |
| `cx/gpt-6-luna` | 200 | 18.57s | 20.50s | 5.0 | $0.000011 | ✓ | cx/gpt-6-luna |  |

**Caveats:** one sample per model; TTFT is first *content* delta (reasoning models can show a long TTFT while thinking); gateway and upstream load vary; the prompt is short and non-agentic, so this is a latency/cost sweep, not a coding-quality benchmark. The gateway caps completion tokens at **32,768** regardless of the larger per-model maxima advertised by `/v1/models`. Cost is the gateway-reported `usage.cost`, not the plan’s effective credit burn.
