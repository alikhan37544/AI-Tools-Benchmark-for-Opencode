# LucentraCode recommended-model benchmark — medians across repeated passes

> Passes: **3** · models: **17** · prompt: “Write the numbers 1 through 50…” · max_tokens=256 · streaming · sequential. Each model is run once per pass; values below are medians.

## Run

- **Usage delta (all passes):** requests **+53** · settled **+$0.011298** · allowance **+1.13 pp** (3.01% → 4.14%).
- **Average cost per benchmark request:** **$0.000213**.
- **At this average:** $1 covers **~4,691** requests; the advertised $200 would imply **~938,207**.
- **Dashboard/API cost cap:** **$1.000000** for this period (the CLI calls it an “internal model-cost allowance (not a bill)”).

## Median results

| Model | Runs OK | TTFT median | Total median | Total range | tok/s median | Cost median | Reply OK | Served |
|---|---:|---:|---:|---|---:|---:|---:|---|
| `cc/claude-haiku-5-5` | 3/3 | 0.93s | **1.15s** | 1.11s–1.23s | 87.8 | $0.000024 | 3/3 | `cc/claude-haiku-5-5` |
| `cc/claude-sonnet-5-5` | 3/3 | 1.16s | **1.52s** | 1.33s–3.62s | 66.3 | $0.000335 | 3/3 | `cc/claude-sonnet-5-5` |
| `cc/claude-opus-5-5` | 3/3 | 0.91s | **1.53s** | 1.46s–1.62s | 66.0 | $0.000793 | 3/3 | `cc/claude-opus-5-5` |
| `cb/deepseek-v4.1-flash` | 3/3 | 1.88s | **1.90s** | 1.72s–2.17s | 67.3 | $0.000010 | 3/3 | `cb/deepseek-v4.1-flash` |
| `cb/minimax-m3.1-flash` | 3/3 | 1.96s | **2.03s** | 1.96s–2.06s | 54.4 | $0.000010 | 3/3 | `cb/minimax-m3.1-flash` |
| `lucencode/smart-auto` | 3/3 | 2.07s | **2.20s** | 2.08s–2.38s | 49.1 | $0.000010 | 3/3 | `cb/minimax-m3.1-flash` |
| `cb/glm-5.3` | 3/3 | 2.28s | **2.47s** | 2.15s–2.77s | 52.4 | $0.000010 | 3/3 | `cb/glm-5.3` |
| `cb/gpt-5.6-luna` | 3/3 | 1.91s | **2.53s** | 2.46s–2.92s | 40.7 | $0.000061 | 3/3 | `cb/gpt-5.6-luna` |
| `zai/glm-5.3-flash` | 3/3 | 2.94s | **3.09s** | 1.83s–4.50s | 35.9 | $0.000010 | 3/3 | `zai/glm-5.3-flash` |
| `cb/gpt-5.4` | 3/3 | 2.96s | **3.42s** | 3.22s–3.94s | 33.4 | $0.000876 | 3/3 | `cb/gpt-5.4` |
| `cx/gpt-6.1-terra` | 3/3 | 1.85s | **3.47s** | 3.46s–4.39s | 29.7 | $0.000110 | 3/3 | `cx/gpt-6.1-terra` |
| `cx/gpt-5.6-terra` | 3/3 | 1.23s | **3.56s** | 3.55s–3.62s | 28.9 | $0.000260 | 3/3 | `cx/gpt-5.6-terra` |
| `cx/gpt-6-sol` | 3/3 | 2.04s | **3.75s** | 3.47s–4.42s | 27.5 | $0.000164 | 3/3 | `cx/gpt-6-sol` |
| `cx/gpt-6.1-sol` | 3/3 | 2.08s | **3.95s** | 3.92s–4.78s | 26.1 | $0.000164 | 3/3 | `cx/gpt-6.1-sol` |
| `cx/gpt-6-astra` | 3/3 | 2.54s | **4.41s** | 3.92s–17.91s | 23.3 | $0.000822 | 3/3 | `cx/gpt-6-astra` |
| `cb/kimi-k3` | 3/3 | 4.64s | **5.20s** | 4.88s–6.06s | 42.2 | $0.000070 | 2/3 | `cb/kimi-k3` |
| `cx/gpt-6-luna` | 3/3 | 7.47s | **9.90s** | 9.33s–20.50s | 11.5 | $0.000011 | 3/3 | `cx/gpt-6-luna` |

## Read

- **Fastest medians:** `cc/claude-haiku-5-5` 1.15s · `cc/claude-sonnet-5-5` 1.52s · `cc/claude-opus-5-5` 1.53s · `cb/deepseek-v4.1-flash` 1.90s · `cb/minimax-m3.1-flash` 2.03s
- **Slowest medians:** `cx/gpt-6-luna` 9.90s · `cb/kimi-k3` 5.20s · `cx/gpt-6-astra` 4.41s · `cx/gpt-6.1-sol` 3.95s · `cx/gpt-6-sol` 3.75s
- **Largest run-to-run spread:** `cx/gpt-6-astra` 3.92s–17.91s · `cx/gpt-6-luna` 9.33s–20.50s · `zai/glm-5.3-flash` 1.83s–4.50s · `cc/claude-sonnet-5-5` 1.33s–3.62s · `cb/kimi-k3` 4.88s–6.06s

The spread matters: a single sample overstated or understated some routes by several× (for example, GPT 6 Astra ranged from ~4.9s to ~17.9s across passes). Use the median, not one run.

## Advertised vs enforced

- Marketing Observer pool: **$200**. Dashboard/API cap: **$1.000000**. That is a **200× gap** on the only visible meter.
- The measured real-session average from the dashboard (173 requests, $0.02878) was **$0.000166/request**; at that mix, $1 covers **~6,000** requests, while $200 would imply **~1.2M**.
- This benchmark’s short-prompt average was **$0.000213/request**; the difference from the real-session average is context size and cache mix, so use both numbers for different questions.

**Caveats:** three passes per model (not a controlled load test); short non-agentic prompt; TTFT is first content delta; the catalog is dynamic; duplicate routes were excluded by using the vendor `recommended` flag. Cost is gateway-reported `usage.cost`, not the plan’s effective credit burn.
