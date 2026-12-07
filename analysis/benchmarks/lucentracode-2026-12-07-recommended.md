# LucentraCode benchmark — recommended — 2026-12-07

> Plan: **Observer** · prompt: “Write the numbers 1 through 50 separated by single spaces. No other text.” · max_tokens=256 · streaming with usage · one sample per model · sequential.
> Selected **17** models from a **560**-model catalog. Run started `2026-12-07T14:33:55.476256+00:00`, finished `2026-12-07T14:35:20.246128+00:00`.

## Summary

- **200 OK:** 17 · **errors:** 0
- **Fastest total:** `cc/claude-haiku-5-5` 1.15s · `cc/claude-opus-5-5` 1.46s · `cc/claude-sonnet-5-5` 1.52s · `cb/minimax-m3.1-flash` 2.03s · `lucencode/smart-auto` → `cb/minimax-m3.1-flash` 2.08s
- **Slowest total:** `cx/gpt-6-astra` 17.91s · `cx/gpt-6-luna` 9.90s · `cb/kimi-k3` 6.06s · `cx/gpt-6-sol` 4.42s · `cx/gpt-6.1-terra` 4.39s
- **Cheapest per request:** `lucencode/smart-auto` → `cb/minimax-m3.1-flash` $0.000010 · `cb/deepseek-v4.1-flash` $0.000010 · `cb/minimax-m3.1-flash` $0.000010 · `cx/gpt-6-luna` $0.000011 · `zai/glm-5.3-flash` $0.000011
- **Most expensive per request:** `cb/gpt-5.4` $0.000936 · `cx/gpt-6-astra` $0.000822 · `cc/claude-opus-5-5` $0.000793 · `cc/claude-sonnet-5-5` $0.000335 · `cx/gpt-5.6-terra` $0.000260
- **Median:** TTFT 2.17s · total 3.09s
- **Usage delta (gateway meter):** requests **+17** · settled **+$0.003836** · allowance **+0.38 pp** (3.01% → 3.39%).

## Advertised vs enforced

- Dashboard/API cost cap: **$1.000000** for this period (`cost_cap_usd`; the CLI calls it an “internal model-cost allowance (not a bill)”).
- Marketing pool: **$200** for Observer. That is a **200× gap** between the only visible meter and the advertised pool.
- This run spent **$0.003836** for **17** requests (average **$0.000226**/request).

## Results

| Model | Status | TTFT | Total | tok/s | Cost | Reply | Served | Notes |
|---|---:|---:|---:|---:|---:|---:|---|---|
| `cc/claude-haiku-5-5` | 200 | 0.93s | 1.15s | 87.8 | $0.000024 | ✓ | cc/claude-haiku-5-5 |  |
| `cc/claude-opus-5-5` | 200 | 0.86s | 1.46s | 69.2 | $0.000793 | ✓ | cc/claude-opus-5-5 |  |
| `cc/claude-sonnet-5-5` | 200 | 1.16s | 1.52s | 66.3 | $0.000335 | ✓ | cc/claude-sonnet-5-5 |  |
| `cb/minimax-m3.1-flash` | 200 | 1.41s | 2.03s | 49.7 | $0.000010 | ✓ | cb/minimax-m3.1-flash |  |
| `lucencode/smart-auto` | 200 | 2.07s | 2.08s | 56.4 | $0.000010 | ✓ | cb/minimax-m3.1-flash | 15 reasoning |
| `cb/deepseek-v4.1-flash` | 200 | 2.17s | 2.17s | 56.1 | $0.000010 | ✓ | cb/deepseek-v4.1-flash | 22 reasoning |
| `cb/gpt-5.6-luna` | 200 | 1.91s | 2.53s | 40.7 | $0.000061 | ✓ | cb/gpt-5.6-luna |  |
| `cb/glm-5.3` | 200 | 2.59s | 2.77s | 72.0 | $0.000016 | ✓ | cb/glm-5.3 | 99 reasoning |
| `zai/glm-5.3-flash` | 200 | 2.94s | 3.09s | 35.9 | $0.000011 | ✓ | zai/glm-5.3-flash | 10 reasoning |
| `cx/gpt-5.6-terra` | 200 | 1.32s | 3.62s | 28.4 | $0.000260 | ✓ | cx/gpt-5.6-terra |  |
| `cb/gpt-5.4` | 200 | 3.58s | 3.94s | 30.9 | $0.000936 | ✓ | cb/gpt-5.4 | 17 reasoning |
| `cx/gpt-6.1-sol` | 200 | 2.15s | 3.95s | 26.1 | $0.000164 | ✓ | cx/gpt-6.1-sol |  |
| `cx/gpt-6.1-terra` | 200 | 2.85s | 4.39s | 23.5 | $0.000110 | ✓ | cx/gpt-6.1-terra |  |
| `cx/gpt-6-sol` | 200 | 2.58s | 4.42s | 26.7 | $0.000187 | ✓ | cx/gpt-6-sol |  |
| `cb/kimi-k3` | 200 | 5.04s | 6.06s | 42.2 | $0.000075 | ✗ | cb/kimi-k3 | 155 reasoning; finish=length |
| `cx/gpt-6-luna` | 200 | 7.47s | 9.90s | 11.5 | $0.000011 | ✓ | cx/gpt-6-luna |  |
| `cx/gpt-6-astra` | 200 | 16.12s | 17.91s | 5.7 | $0.000822 | ✓ | cx/gpt-6-astra |  |

**Caveats:** one sample per model; TTFT is first *content* delta (reasoning models can show a long TTFT while thinking); gateway and upstream load vary; the prompt is short and non-agentic, so this is a latency/cost sweep, not a coding-quality benchmark. The gateway caps completion tokens at **32,768** regardless of the larger per-model maxima advertised by `/v1/models`. Cost is the gateway-reported `usage.cost`, not the plan’s effective credit burn.
