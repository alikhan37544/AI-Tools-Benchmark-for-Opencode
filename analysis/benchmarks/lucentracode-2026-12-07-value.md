# LucentraCode value lab — multiplier, usage, balance

> Measured medians over **3 passes** of the 17 vendor-recommended routes. Prompt: 1–50, `max_tokens=256`. Internal = gateway `usage.cost`; official = `official_in/out` applied to the same prompt/completion tokens (no cache on the short prompt).

## 1. Highest multiplier (official list ÷ internal)

| Model | Multiplier | Internal $/req | Official $/req | AA | req/$1 | Total |
|---|---:|---:|---:|---:|---:|---:|
| `cb/kimi-k3` | **58.82×** | $0.000070 | $0.004104 | 17 | 14,333 | 5.20s |
| `cb/glm-5.3` | **52.52×** | $0.000010 | $0.000525 | 32 | 100,000 | 2.47s |
| `lucencode/smart-auto` | **10.06×** | $0.000010 | $0.000101 | 29 | 100,000 | 2.20s |
| `cb/minimax-m3.1-flash` | **9.76×** | $0.000010 | $0.000098 | 29 | 100,000 | 2.03s |
| `cb/deepseek-v4.1-flash` | **8.25×** | $0.000010 | $0.000082 | 32 | 100,000 | 1.90s |
| `cx/gpt-6-astra` | **6.67×** | $0.000822 | $0.005480 | 57 | 1,217 | 4.41s |
| `cx/gpt-6-sol` | **6.67×** | $0.000164 | $0.001096 | 44 | 6,083 | 3.75s |
| `cx/gpt-6.1-sol` | **6.67×** | $0.000164 | $0.001096 | 55 | 6,083 | 3.95s |

**Read:** the multiplier is a discount on the *official list*, not a quality signal. **Kimi K3** has the biggest discount (58.8×) but AA 17 (low variant) and a 256-token cap in one pass. **GLM 5.3** is the best *usable* multiplier: 52.5×, AA 32, ~100k req/$1. DeepSeek/MiniMax/GLM-Flash are 6–10× at the cheap tier.

## 2. Maximum usage (requests per $1 internal)

| Model | req/$1 | Internal $/req | AA | Total | Multiplier |
|---|---:|---:|---:|---:|---:|
| `lucencode/smart-auto` | **100,000** | $0.000010 | 29 | 2.20s | 10.06× |
| `cb/deepseek-v4.1-flash` | **100,000** | $0.000010 | 32 | 1.90s | 8.25× |
| `cb/glm-5.3` | **100,000** | $0.000010 | 32 | 2.47s | 52.52× |
| `cb/minimax-m3.1-flash` | **100,000** | $0.000010 | 29 | 2.03s | 9.76× |
| `zai/glm-5.3-flash` | **100,000** | $0.000010 | 28 | 3.09s | 5.99× |
| `cx/gpt-6-luna` | **91,885** | $0.000011 | 28 | 9.90s | 5.54× |
| `cc/claude-haiku-5-5` | **42,291** | $0.000024 | 37 | 1.15s | 4.06× |
| `cb/gpt-5.6-luna` | **16,404** | $0.000061 | 24 | 2.53s | 2.08× |
| `cb/kimi-k3` | **14,333** | $0.000070 | 17 | 5.20s | 58.82× |
| `cx/gpt-6.1-terra` | **9,124** | $0.000110 | 51 | 3.47s | 5.00× |

**Read:** the hosted cheap routes tie at **~100k short requests per $1** (DeepSeek, GLM 5.3, MiniMax, GLM-Flash, Smart Auto). GPT 6 Luna is ~92k but 9.90s median; Haiku is 42k at 1.15s. On the real-session mix the *overall* capacity is ~5,583 requests/$1, so treat these as model-selection indices, not your monthly count.

## 3. Best balance — AA vs internal cost

| Tier | Model | AA | Internal $/req | req/$1 | Total | Multiplier |
|---|---|---:|---:|---:|---:|---:|
| Pareto | `cb/deepseek-v4.1-flash` | 32 | $0.000010 | 100,000 | 1.90s | 8.25× |
| Pareto | `cc/claude-haiku-5-5` | 37 | $0.000024 | 42,291 | 1.15s | 4.06× |
| Pareto | `cx/gpt-6.1-terra` | 51 | $0.000110 | 9,124 | 3.47s | 5.00× |
| Pareto | `cx/gpt-6.1-sol` | 55 | $0.000164 | 6,083 | 3.95s | 6.67× |
| Pareto | `cc/claude-opus-5-5` | 59 | $0.000793 | 1,261 | 1.53s | 3.34× |

### Picks by objective

| Objective | Pick | Why |
|---|---|---|
| **Best balance (quality + usage)** | `cx/gpt-6.1-terra` | AA 51, 9,124 req/$1, 3.47s, 5.00× |
| **Best speed + quality** | `cc/claude-sonnet-5-5` | AA 55, 2,982 req/$1, 1.52s, 5.72× |
| **Max quality** | `cc/claude-opus-5-5` | AA 59, 1.53s, 1,261 req/$1 |
| **Max usage** | `cb/deepseek-v4.1-flash` | AA 32, 100,000 req/$1, 1.90s — use Go for bulk |

**Best balance overall:** **GPT 6.1 Terra** is the Pareto knee — AA 51 at $0.000110/req, ~9.1k req/$1, 3.47s. If speed matters more, **Claude Sonnet 5.5** gives AA 55 at 1.52s and ~3.0k req/$1. **Opus 5.5** is the AA 59 ceiling; **DeepSeek V4.1 Flash** is the volume floor.

## Full table

| Model | AA | Internal $/req | Official $/req | × | req/$1 | AA/$1 | TTFT | Total | tok/s |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `cc/claude-opus-5-5` | 59 | $0.000793 | $0.002652 | 3.34× | 1,261 | 74,406 | 0.91s | 1.53s | 66.0 |
| `cx/gpt-6-astra` | 57 | $0.000822 | $0.005480 | 6.67× | 1,217 | 69,343 | 2.54s | 4.41s | 23.3 |
| `cc/claude-sonnet-5-5` | 55 | $0.000335 | $0.001918 | 5.72× | 2,982 | 163,983 | 1.16s | 1.52s | 66.3 |
| `cx/gpt-6.1-sol` | 55 | $0.000164 | $0.001096 | 6.67× | 6,083 | 334,550 | 2.08s | 3.95s | 26.1 |
| `cx/gpt-6.1-terra` | 51 | $0.000110 | $0.000548 | 5.00× | 9,124 | 465,328 | 1.85s | 3.47s | 29.7 |
| `cx/gpt-6-sol` | 44 | $0.000164 | $0.001096 | 6.67× | 6,083 | 267,640 | 2.04s | 3.75s | 27.5 |
| `cc/claude-haiku-5-5` | 37 | $0.000024 | $0.000096 | 4.06× | 42,291 | 1,564,767 | 0.93s | 1.15s | 87.8 |
| `cb/deepseek-v4.1-flash` | 32 | $0.000010 | $0.000082 | 8.25× | 100,000 | 3,200,000 | 1.88s | 1.90s | 67.3 |
| `cb/glm-5.3` | 32 | $0.000010 | $0.000525 | 52.52× | 100,000 | 3,200,000 | 2.28s | 2.47s | 52.4 |
| `lucencode/smart-auto` | 29 | $0.000010 | $0.000101 | 10.06× | 100,000 | 2,900,000 | 2.07s | 2.20s | 49.1 |
| `cb/minimax-m3.1-flash` | 29 | $0.000010 | $0.000098 | 9.76× | 100,000 | 2,900,000 | 1.96s | 2.03s | 54.4 |
| `cx/gpt-6-luna` | 28 | $0.000011 | $0.000060 | 5.54× | 91,885 | 2,572,773 | 7.47s | 9.90s | 11.5 |
| `zai/glm-5.3-flash` | 28 | $0.000010 | $0.000060 | 5.99× | 100,000 | 2,800,000 | 2.94s | 3.09s | 35.9 |
| `cb/gpt-5.6-luna` | 24 | $0.000061 | $0.000127 | 2.08× | 16,404 | 393,701 | 1.91s | 2.53s | 40.7 |
| `cb/kimi-k3` | 17 | $0.000070 | $0.004104 | 58.82× | 14,333 | 243,665 | 4.64s | 5.20s | 42.2 |
| `cb/gpt-5.4` | n/m | $0.000876 | $0.001752 | — | 1,141 | — | 2.96s | 3.42s | 33.4 |
| `cx/gpt-5.6-terra` | n/m | $0.000260 | $0.001302 | — | 3,840 | — | 1.23s | 3.56s | 28.9 |

**Caveats:** AA scores are v5.0.2 from the repo; GPT 5.4 and GPT 5.6 Terra are n/m; Kimi K3 is the low-only AA 17. The official $/req uses a short prompt with no cache; a real-session official cost is higher and cache-dependent (§11.7). req/$1 is a short-prompt index; the measured real-session capacity is ~5,583 requests/$1. The gateway’s internal cost is wholesale (`min_ask`-like), not official list.
