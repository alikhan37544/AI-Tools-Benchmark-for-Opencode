# LucentraCode benchmark summary — recommended — 2026-12-07

> Plan **Observer** · selected **17** from a **560**-model catalog · one sample per route · sequential · started `2026-12-07T14:33:55.476256+00:00` · finished `2026-12-07T14:35:20.246128+00:00`.

## Run

- **200 OK:** 17 · **errors:** 0 · statuses: 200×17
- **Unique upstream labels:** 17 across **17** successful routes
- **Usage delta:** requests **+17** · settled **+$0.003836** · allowance **+0.38 pp** (3.01% → 3.39%)
- **Average cost per successful request:** $0.000226
- **Median route latency:** 3.09s

## Advertised vs enforced

- Dashboard/API `cost_cap_usd`: **$1.000000** for this period (the CLI labels it an “internal model-cost allowance (not a bill)”).
- Marketing Observer pool: **$200**. The only visible meter is **200× smaller**.
- This run spent **$0.003836** on **17** requests. Extrapolating the measured average, $1 covers roughly **4,432** requests; $200 would imply **886,434**.

## Best route per upstream model

| Upstream model | Routes | Reply OK | Fastest route | Fastest | Cheapest route | Min $/req | Median total | Context | Modalities |
|---|---:|---:|---|---:|---|---:|---:|---:|---|
| cb/minimax-m3.1-flash | 1 | 1/1 | `lucencode/smart-auto` | 2.08s | `lucencode/smart-auto` | $0.000010 | 2.08s | — | — |
| Claude Haiku 5.5 | 1 | 1/1 | `cc/claude-haiku-5-5` | 1.15s | `cc/claude-haiku-5-5` | $0.000024 | 1.15s | 1,000,000 | image,text |
| Claude Opus 5.5 | 1 | 1/1 | `cc/claude-opus-5-5` | 1.46s | `cc/claude-opus-5-5` | $0.000793 | 1.46s | 1,000,000 | image,text |
| Claude Sonnet 5.5 | 1 | 1/1 | `cc/claude-sonnet-5-5` | 1.52s | `cc/claude-sonnet-5-5` | $0.000335 | 1.52s | 1,000,000 | image,text |
| DeepSeek V4.1 Flash | 1 | 1/1 | `cb/deepseek-v4.1-flash` | 2.17s | `cb/deepseek-v4.1-flash` | $0.000010 | 2.17s | 1,000,000 | image,text |
| GLM 5.3 | 1 | 1/1 | `cb/glm-5.3` | 2.77s | `cb/glm-5.3` | $0.000016 | 2.77s | 1,000,000 | text |
| GLM 5.3 Flash | 1 | 1/1 | `zai/glm-5.3-flash` | 3.09s | `zai/glm-5.3-flash` | $0.000011 | 3.09s | 1,000,000 | image,text,video |
| GPT 5.4 | 1 | 1/1 | `cb/gpt-5.4` | 3.94s | `cb/gpt-5.4` | $0.000936 | 3.94s | 272,000 | image,text |
| GPT 5.6 Luna | 1 | 1/1 | `cb/gpt-5.6-luna` | 2.53s | `cb/gpt-5.6-luna` | $0.000061 | 2.53s | 272,000 | image,text |
| GPT 6 Astra | 1 | 1/1 | `cx/gpt-6-astra` | 17.91s | `cx/gpt-6-astra` | $0.000822 | 17.91s | 272,000 | image,text |
| GPT 6 Luna | 1 | 1/1 | `cx/gpt-6-luna` | 9.90s | `cx/gpt-6-luna` | $0.000011 | 9.90s | 272,000 | image,text |
| GPT 6 Sol | 1 | 1/1 | `cx/gpt-6-sol` | 4.42s | `cx/gpt-6-sol` | $0.000187 | 4.42s | 272,000 | image,text |
| GPT 6.1 Sol | 1 | 1/1 | `cx/gpt-6.1-sol` | 3.95s | `cx/gpt-6.1-sol` | $0.000164 | 3.95s | 500,000 | image,text |
| GPT 6.1 Terra | 1 | 1/1 | `cx/gpt-6.1-terra` | 4.39s | `cx/gpt-6.1-terra` | $0.000110 | 4.39s | 500,000 | image,text |
| Kimi K3 | 1 | 0/1 | `cb/kimi-k3` | 6.06s | `cb/kimi-k3` | $0.000075 | 6.06s | 1,000,000 | image,text,video |
| MiniMax M3.1 Flash | 1 | 1/1 | `cb/minimax-m3.1-flash` | 2.03s | `cb/minimax-m3.1-flash` | $0.000010 | 2.03s | 1,000,000 | image,text |
| Terra | 1 | 1/1 | `cx/gpt-5.6-terra` | 3.62s | `cx/gpt-5.6-terra` | $0.000260 | 3.62s | 272,000 | image,text |

## Top 25 fastest routes

| Route | Served | Total | TTFT | tok/s | Cost | Reply |
|---|---|---:|---:|---:|---:|---|
| `cc/claude-haiku-5-5` | `cc/claude-haiku-5-5` | 1.15s | 0.93s | 87.8 | $0.000024 | ✓ |
| `cc/claude-opus-5-5` | `cc/claude-opus-5-5` | 1.46s | 0.86s | 69.2 | $0.000793 | ✓ |
| `cc/claude-sonnet-5-5` | `cc/claude-sonnet-5-5` | 1.52s | 1.16s | 66.3 | $0.000335 | ✓ |
| `cb/minimax-m3.1-flash` | `cb/minimax-m3.1-flash` | 2.03s | 1.41s | 49.7 | $0.000010 | ✓ |
| `lucencode/smart-auto` | `cb/minimax-m3.1-flash` | 2.08s | 2.07s | 56.4 | $0.000010 | ✓ |
| `cb/deepseek-v4.1-flash` | `cb/deepseek-v4.1-flash` | 2.17s | 2.17s | 56.1 | $0.000010 | ✓ |
| `cb/gpt-5.6-luna` | `cb/gpt-5.6-luna` | 2.53s | 1.91s | 40.7 | $0.000061 | ✓ |
| `cb/glm-5.3` | `cb/glm-5.3` | 2.77s | 2.59s | 72.0 | $0.000016 | ✓ |
| `zai/glm-5.3-flash` | `zai/glm-5.3-flash` | 3.09s | 2.94s | 35.9 | $0.000011 | ✓ |
| `cx/gpt-5.6-terra` | `cx/gpt-5.6-terra` | 3.62s | 1.32s | 28.4 | $0.000260 | ✓ |
| `cb/gpt-5.4` | `cb/gpt-5.4` | 3.94s | 3.58s | 30.9 | $0.000936 | ✓ |
| `cx/gpt-6.1-sol` | `cx/gpt-6.1-sol` | 3.95s | 2.15s | 26.1 | $0.000164 | ✓ |
| `cx/gpt-6.1-terra` | `cx/gpt-6.1-terra` | 4.39s | 2.85s | 23.5 | $0.000110 | ✓ |
| `cx/gpt-6-sol` | `cx/gpt-6-sol` | 4.42s | 2.58s | 26.7 | $0.000187 | ✓ |
| `cb/kimi-k3` | `cb/kimi-k3` | 6.06s | 5.04s | 42.2 | $0.000075 | ✗ |
| `cx/gpt-6-luna` | `cx/gpt-6-luna` | 9.90s | 7.47s | 11.5 | $0.000011 | ✓ |
| `cx/gpt-6-astra` | `cx/gpt-6-astra` | 17.91s | 16.12s | 5.7 | $0.000822 | ✓ |

## Top 25 cheapest routes

| Route | Total | tok/s | Cost | Reply |
|---|---:|---:|---:|---|
| `lucencode/smart-auto` | 2.08s | 56.4 | $0.000010 | ✓ |
| `cb/deepseek-v4.1-flash` | 2.17s | 56.1 | $0.000010 | ✓ |
| `cb/minimax-m3.1-flash` | 2.03s | 49.7 | $0.000010 | ✓ |
| `cx/gpt-6-luna` | 9.90s | 11.5 | $0.000011 | ✓ |
| `zai/glm-5.3-flash` | 3.09s | 35.9 | $0.000011 | ✓ |
| `cb/glm-5.3` | 2.77s | 72.0 | $0.000016 | ✓ |
| `cc/claude-haiku-5-5` | 1.15s | 87.8 | $0.000024 | ✓ |
| `cb/gpt-5.6-luna` | 2.53s | 40.7 | $0.000061 | ✓ |
| `cb/kimi-k3` | 6.06s | 42.2 | $0.000075 | ✗ |
| `cx/gpt-6.1-terra` | 4.39s | 23.5 | $0.000110 | ✓ |
| `cx/gpt-6.1-sol` | 3.95s | 26.1 | $0.000164 | ✓ |
| `cx/gpt-6-sol` | 4.42s | 26.7 | $0.000187 | ✓ |
| `cx/gpt-5.6-terra` | 3.62s | 28.4 | $0.000260 | ✓ |
| `cc/claude-sonnet-5-5` | 1.52s | 66.3 | $0.000335 | ✓ |
| `cc/claude-opus-5-5` | 1.46s | 69.2 | $0.000793 | ✓ |
| `cx/gpt-6-astra` | 17.91s | 5.7 | $0.000822 | ✓ |
| `cb/gpt-5.4` | 3.94s | 30.9 | $0.000936 | ✓ |

## Route prefixes

| Prefix | Routes |
|---|---:|
| `cb` | 6 |
| `cx` | 6 |
| `cc` | 3 |
| `lucencode` | 1 |
| `zai` | 1 |

**Caveats:** one sample per route; short non-agentic prompt; TTFT is first content delta; the catalog is dynamic (the selected set is whatever `/v1/models` returned at run time), and duplicate routes can front the same upstream model. Cost is the gateway-reported `usage.cost`, not the plan’s effective credit burn. This is a latency/cost sweep, not a coding-quality benchmark.
