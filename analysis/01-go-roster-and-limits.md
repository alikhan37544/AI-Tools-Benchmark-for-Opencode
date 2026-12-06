# 01 — OpenCode Go: Roster, Plans & Limit Mechanics

> **Snapshot: October 1, 2026; refreshed through December 6, 2026 (AA v5.0.2).** **Dec 6 deltas: +MiniMax M4 (AA 47, $15), +GLM-5.4 (AA 42, $15), +SubQ Savant 1.4 Free (4M ctx), +Beam Contributor (now trains); Hy4 flash free→paid; −Kimi K2.7 Code (Dec 1), −HungerG Free (page-silent); counts API-32 / docs-32.** **Kimi K3.1 Pro cap $15→$60** (console + API agree); **Argon promo ended → $15 cap at $4/$20**. Roster, caps and prices re-verified live **Dec 6**. Usage telemetry remains Sep 15–Oct 1 vintage; benchmark figures were refreshed Oct 25.
> Primary sources: [opencode.ai/docs/go](https://opencode.ai/docs/go/) · [opencode.ai/docs/console/models](https://opencode.ai/docs/console/models/) (replaces the old docs/zen URL — 301 redirect, content parity) · [opencode.ai/data](https://opencode.ai/data) · Console Go page (console/go#pricing, console/go#limits) — <b>the pricing and request-estimate tables moved to the Console (console/go#pricing, console/go#limits); docs defer to Console as of Nov 17</b>. The pricing values below are unchanged (verified against the morning docs + the API catalog — they remain the documented prices).
>
> 🆕 **Dec 6 — the new stuff (current):** **+MiniMax M4** (Dec 3; AA 47, $0.80/$3.10/$0.05, **$15 cap**, ~951 measured req/mo — the new premium value), **+GLM-5.4** (Dec 3; AA 42, $1.40/$4.40/$0.26, **$15 cap**, ~237/mo), **+SubQ Savant 1.4 Free** (Dec 6 beta; 4M ctx; no training but retained), **+Beam Contributor** (Dec 1; replaces Beam Free and **now trains**). **Hy4 flash moved from free to paid** Nov 30 ($0.07/$0.281/$0.003, $100 cap). **−Kimi K2.7 Code** (deprecated Dec 1), **−HungerG Free** (page-silent). **Kimi K3.1 Pro cap $15→$60** — console and API now agree (~739 req/mo). **Argon’s 50%-off promo ended Nov 30:** list $4/$20/$0.20 at a **$15 cap** (~209 req/mo). **Step 5 re-released Nov 30 and re-scored AA 40** (~562/mo). Counts **API-32 / docs-32**. **DeepSeek ZDR → Dec 31.** Free floor: **DS Free + Hy4 Flash Free** (ZDR); SubQ is no-training but retained.
>
> 🆕 **Nov 27 — history (superseded Dec 6):** roster deltas **−LongCat-2.0 (Nov 22), −GLM-5.2 (Nov 19), −LongCat 2.5 Free; +LongCat-2.5 paid ($60 cap, 11,400/5h, China-hosted), +HungerG Free**. Counts were API-31/docs-30/console-32-stale. K3.1 Pro was $15-held (API $60 contradiction). Free floor was DS + Hy4-flash + HungerG.
>
> 🆕 **Nov 18 — history (superseded Nov 27):** **GLM-5.3 caps raised ~13×: Go $15→$200, Plus $120→$400, Teams $20→$205** (prices unchanged $1.40/$4.40/$0.26; console est 198→**2,640**/5h Go, 5,280 Plus; derived week/month 6,600/13,200) — req/mo **292→3,331 measured (279→3,720 heavy)**, multiplier **1.5×→20×** (break-even 167 and 533 pts/$). **Argon retention corrected: 0-day → 55-day** (docs/go privacy table + Google-terms footnote; discount unchanged 50% off through Nov 30) — every "Argon ZDR" claim in this file is updated; Argon is now the worst retention on the roster and **K3.1 Pro is the privacy-safe escalation**. **MiniMax M3.1 Flash Free deprecated Nov 17, 2026** (PAYG deprecated-models table; absent from the live free list) — the "third free twin" line below is history; free twins are two again (DS + GLM-5.3-Flash). **/docs/zen/ links replaced with /docs/console/models/** throughout. Nov-18 usage re-pull (35,013 req / $73.41, meter 84%) is in [04](./04-limits-and-burn-rate.md) §0.
>
> 🆕 **Nov 17 refresh — the new stuff (history — DS/M3.1-Free figures superseded Nov 18):** **Go hit 34 in the morning listing and settled at 32 — the roster narrative is 29 → 34 → 32 (MiMo-V2.5/-Pro dropped Nov 17).** Added: **Qwen4 Max** ($1.50/$4.50/$0.075, cache write $1.875, $15 cap, ~543 heavy req/mo; AA 43 on the new v5-era board — not comparable with this file's v4.3.2 figures), **Hy4** GA (same prices as preview, $60 cap → ~3,900 req/mo), **Iceman Contributor Free** (**trains on prompts/completions**), **LongCat 2.5 Free** (returned; ZDR, China-hosted, needs Regions=Global), **Hy4 flash Free** (ZDR). **Step 5 is listed as “Step 5 Preview”** again (same $15 cap). **DeepSeek V4.1 Flash's cap rose $80 → $100** (Go Plus $200) → **~52,632 measured req/mo** (~32,258 at the frozen heavy mix) and a **10× face-value multiplier**. A third plan, **Go Teams ($20/member/mo, 2-member minimum — $40/mo)**, adds $5 to each model cap per member, and **Extra Usage** (opt-in) falls back to PAYG credits instead of blocking. Zen gained **MiniMax M3.1 Flash Free** (zero-retention, no training) as a third free twin. **Gemini 4 Argon's 50% discount ends Nov 30** (then $4/$20/$0.20 at a $60 cap — same ~728 req/mo).
> 🆕 **Nov 17 late refresh — history (superseded Nov 27):** **AA was fully re-baselined to v5.0.1** (v5.0 landed Oct 27, v5.0.1 Nov 3; harder tasks, four 25% categories) — this file's older AA figures are labeled **(v4.3.2, retired scale)** and are never mixed with v5.0.1 numbers in one comparison. v5.0.1 headlines: **Gemini 4 Argon (50) is now the Go ceiling**, **Kimi K3.1 Pro (46)** drops to #2, **Qwen4 Max (43)** is #3. **Hy4 GA ($60 cap) is a separate SKU from Hy4 preview ($30 cap)** — both are listed in the docs at identical token prices ($0.834/$2.501/$0.042). **MiniMax M3 has a >512K price tier** ($0.60/$2.40/$0.12 vs $0.30/$1.20/$0.06 below 512K). **Go Teams is documented**: **$20/member/mo**, each member gets own limits, **+$5 on every model cap**, **Extra Usage on by default**. **DeepSeek ZDR renewed through Nov 30, 2026** (renewed monthly — re-verify). **LongCat 2.5 Free is China-hosted** (needs Regions=Global opt-in). **Iceman Contributor Free trains on data** (Not ZDR).
> 🆕 **Oct 25 refresh — the new stuff (AA scores below are v4.3.2, retired scale; v5.0.1: K3.1 Pro 46, M3.1 Flash 29):** **Kimi K3.1 Pro** (AA 55, the highest intelligence ever listed on Go at the time) and **MiniMax M3.1 Flash** (AA 43 at $0.22/task) joined the roster. **Space Bunny** and **LongCat 2.5 Preview Free** left it. **Step 5 Preview's 4× promo ended** (back to a $15 cap). **Gemini 4 Argon** is now a plain, 50%-off SKU at **$30/mo**, and — importantly — Go's privacy table now documents it as **not used for training, 0-day retention**. The old "Argon trains on your data" warning is **withdrawn**. Go was 29 models then.

---

## 1. The plans

| Plan | Price | What you get |
|---|---|---|
| **Go** | **$10/mo** | Access to all Go models on **one shared allowance** (each per-model monthly limit shows solo-usage coverage) — counts Dec 6: **API-32 / docs-32** |
| **Go Plus** | **$40/mo** (launched Sep 28, 2026) | Same models, 2–8× the per-model allowance |
| **Go Teams** | **$20/member/mo** — **2-member minimum ($40/month)**; the second seat covers the next member at no extra charge, then $20 per mid-period joiner | Per-member own limits, **+$5/mo on every model cap**, **Extra Usage on by default** |
| **Zen (pay-as-you-go)** | per token | Same gateway, no monthly caps, list prices; overflow for Go |
| **Free tier** | $0 | Free/stealth models remain usable after Go limits are hit |

- Only **one member per workspace** can subscribe to Go/Go Plus.
- **"Use balance" is now called "Extra Usage."** Enable it on the Go page and Go falls back to your Zen pay-as-you-go balance after a model's limit instead of blocking. ([Go docs → Usage beyond limits](https://opencode.ai/docs/go/))
- After limits you can always keep using the **free models** — currently a capable floor: **DeepSeek V4.1 Flash Free, Hy4 Flash Free** (both ZDR), **SubQ Savant 1.4 Free** (no training but retained), plus Flint 40B and other trial/stealth models. Beam Contributor and Iceman now train.

---

## 2. How usage limits actually work

The docs were rewritten on Nov 17 and are now explicit — the paid models **share one allowance**:

> *"The paid models you use on Go share one allowance. On Go Teams, each member has their own allowance across models. … Switching models draws from the same allowance. … Each model's monthly limit shows how much usage your plan covers if you use only that model over the month. For example, $1.50 of usage on a model with a $15 limit uses 10% of your monthly allowance. So does $6 on a model with a $60 limit. Go responses report how much each request counted in `opencode.allowance`."* — [opencode.ai/docs/go](https://opencode.ai/docs/go/), Nov 17

Sub-limits: **5-hour = 20%** (rolling, starts on first use) · **weekly = 50%** (resets Mon 00:00 UTC) · **monthly = 100%** of the shared allowance.

So the mechanics are **one shared allowance + per-model normalization**: each model's monthly limit (the $15–$100 figures in the table below) is the plan's coverage **if you use only that model** — the "solo-usage" reading — and switching/mixing models draws from the same pool **proportionally** (each request counts as the fraction of that model's limit it consumes). **The pools are NOT additive:** spending on Kimi K3.1 Pro does draw on the same shared allowance that MiniMax M3.1 Flash uses, just normalized by each model's limit. Every "req/mo" figure in this repo is **solo-usage coverage** (which the docs explicitly endorse as the meaning of the per-model limits).

> ⚠️ **Correction (Nov 17 evening):** earlier versions of this repo claimed *"each model has its own caps: spending on Kimi K3.1 Pro does not consume your MiniMax M3.1 Flash allowance"* and a thesis of "34 independent siloed allowances; the multiplier is not transferable." That was our inference from older, ambiguous docs wording ("each model's monthly limit determines how its usage counts toward those allowances" actually meant shared counting) — the current docs say the opposite. The capacity and value tables remain valid **as solo-usage coverage**; just don't add the per-model pools together. The console's single meter set (one 5h/week/month trio) is consistent with the shared reading — see the meter callout in [04](./04-limits-and-burn-rate.md).

### The pricing table (Go, $/1M tokens)

Prices are identical on Go and Go Plus; only the monthly allowances differ. *(Tables moved to Console: console/go#pricing, console/go#limits — docs defer to Console as of Nov 17; the values below are unchanged — verified against the morning docs + the API catalog, they remain the documented prices.)*

| Model | Input | Output | Cache read | Cache write | Go monthly | Go Plus monthly |
|---|---|---|---|---|---|---|
| GLM-5.3-Flash | $0.15 | $0.50 | $0.03 | — | $60 | $180 |
| GLM-5.3 | $1.40 | $4.40 | $0.26 | — | **$200** | $400 |
| **GLM-5.4 (NEW Dec 3)** | $1.40 | $4.40 | $0.26 | — | **$15** | $60 |
| GLM-5.2 (removed Nov 19) | $1.40 | $4.40 | $0.26 | — | $60 | $180 |
| **Kimi K3.1 Pro** ✨ | **$2.00** | **$10.00** | **$0.20** | **$2.00** | **$60** | **$120** |
| Kimi K3 | $3.00 | $15.00 | $0.30 | $3.00 | **$15** | $60 |
| LongCat-2.0 (removed Nov 22) | $0.30 | $1.20 | $0.006 | — | $60 | $240 |
| Step 5 (re-released Nov 30) | $1.00 | $2.70 | $0.10 | — | **$15** | $60 |
| Beam Contributor (trains) | Free | Free | Free | — | **Unlimited\*** | Unlimited\* |
| Iceman Contributor Free (trains) | Free | Free | Free | — | Unlimited (limited time) | Unlimited |
| LongCat-2.5 paid (NEW Nov 27) | — | — | — | — | $60 (11,400/5h, China-hosted) | — |
| SubQ Savant 1.4 Free (NEW Dec 6) | Free | Free | Free | — | Unlimited (daily request limit) | Unlimited |
| Hy4 flash (paid Nov 30) | $0.07 | $0.281 | $0.003 | — | **$100** | $200 |
| Hy4 Flash Free (Zen) | Free | Free | Free | — | Unlimited (limited time) | Unlimited |
| MiMo-V2.6-Flash | $0.14 | $0.28 | $0.0028 | — | $60 | $120 |
| MiMo-V2.6-Pro | $0.435 | $0.87 | $0.003625 | — | **$15** | $60 |
| **MiniMax M3.1 Flash** ✨ | **$0.15** | **$0.60** | **$0.015** | — | **$20** | **$80** |
| **MiniMax M4 (NEW Dec 3)** | **$0.80** | **$3.10** | **$0.05** | — | **$15** | $60 |
| MiniMax M3 ≤512K | $0.30 | $1.20 | $0.06 | — | $60 | $180 |
| MiniMax M3 >512K | $0.60 | $2.40 | $0.12 | — | $60 | $180 |
| Muse Spark 1.3 Contributor | $0.10 | $0.20 | $0.002 | — | $60 | $120 |
| Muse Spark 1.2 Contributor | $0.10 | $0.20 | $0.002 | — | $60 | $120 |
| **Qwen4 Max** ✨ | **$1.50** | **$4.50** | **$0.075** | **$1.875** | **$15** | $60 |
| Qwen3.8 Max | $2.00 | $6.00 | $0.25 | $2.50 | **$15** | $60 |
| Qwen3.8 Flash | $0.15 | $0.47 | $0.016 | $0.20 | $30 | $90 |
| Qwen3.7 Plus ≤256K | $0.40 | $1.60 | $0.04 | $0.50 | $60 | $180 |
| Qwen3.7 Plus >256K | $1.20 | $4.80 | $0.12 | $1.50 | $60 | $180 |
| DeepSeek V4.1 Flash (off-peak) | $0.15 | $0.60 | $0.003 | — | **$100** | $200 |
| DeepSeek V4.1 Flash (peak) | $0.30 | $1.20 | $0.006 | — | **$100** | $200 |
| DeepSeek V4 Pro (off-peak) | $0.66 | $1.98 | $0.022 | — | **$15** | $60 |
| DeepSeek V4 Pro (peak) | $1.32 | $3.96 | $0.044 | — | **$15** | $60 |
| Hy4 (GA) ✨ | $0.834 | $2.501 | $0.042 | — | $60 | $240 |
| Hy4 preview (separate SKU) | $0.834 | $2.501 | $0.042 | — | $30 | $120 |
| Hy3 | $0.14 | $0.58 | $0.035 | — | $60 | $240 |
| Grok 4.7 ≤200K | $2.00 | $6.00 | $0.50 | — | **$15** | $60 |
| Grok 4.7 >200K | $4.00 | $12.00 | $1.00 | — | **$15** | $60 |
| GPT 6 Luna ≤272K | $0.10 | $0.50 | $0.01 | $0.125 | **$15** | $60 |
| GPT 6 Luna >272K | $0.20 | $0.75 | $0.02 | $0.25 | **$15** | $60 |
| GPT 5.6 Luna ≤272K | $0.20 | $1.20 | $0.02 | $0.25 | **$15** | $60 |
| GPT 5.6 Luna >272K | $0.40 | $1.80 | $0.04 | $0.50 | **$15** | $60 |
| Claude Haiku 5.5 ≤100K | $0.10 | $0.50 | $0.01 | $0.125 | **$15** | $60 |
| Claude Haiku 5.5 >100K | $0.50 | $2.50 | $0.05 | $0.625 | **$15** | $60 |
| **Gemini 4 Argon (promo ended)** | **$4.00** | **$20.00** | **$0.20** | — | **$15** | $60 |

\* **Beam Contributor** is free for a limited time and is **not available in several regions** (Angola, Belarus, Cambodia, China/HK/Macau, Cuba, DRC, Equatorial Guinea, Iran, Iraq, Laos, Libya, Nigeria, North Korea, Russia, Syria, Turkmenistan, Uzbekistan, Venezuela, and Crimea/Donetsk/Luhansk). 30-day retention and **trains on prompts/completions** — the old Beam Free no-training claim is withdrawn. **Gemini 4 Argon's 50% promo ended Nov 30:** list $4/$20/$0.20 at a **$15 cap** (~209 req/mo). **Step 5 was re-released Nov 30** at $1.00/$2.70/$0.10, $15 cap, AA 40, with vision and a 1M context; the API now marks it proprietary.

¹ **Kimi K3.1 Pro $60 cap (resolved Dec 6):** the console and the API now both show **$60** (Go Plus $120, Teams $65). At the measured profile that is **~739 req/mo**. The old $15/$60 contradiction is history.

**Go Teams is $20 per member per month with a 2-member minimum ($40/month)** — the second seat covers the next member who joins at no extra charge; after that, mid-period joiners pay $20. It is not shown as a column because it is mechanical: Teams cap = the Go monthly cap + $5 (e.g. $15 → $20, $20 → $25, $60 → $65, DeepSeek $100 → $105, GLM-5.3 $200 → $205; the Argon $15 cap becomes $20). Extra Usage is **on by default** on Teams. Two more fine-print points: **Hy4 (GA) and Hy4 preview are separate SKUs** at identical token prices — GA carries the $60 cap, preview $30 — and **MiniMax M3 pricing is tiered at 512K tokens** (the >512K tier doubles every rate). The free SKUs at the top of the table are Go/Zen free models for a limited time: **Beam Contributor trains** (never use it on real work), **Iceman Contributor Free trains**, **SubQ Savant 1.4 Free** is no-training but retained/reviewed (not ZDR), and **Hy4 Flash Free** is ZDR/no-training. **LongCat 2.5 Free is removed** — replaced by **LongCat-2.5 paid ($60, 11,400/5h, China-hosted)**.

### DeepSeek peak/off-peak

DeepSeek models are 2× more expensive during **peak = 01:00–04:00 and 06:00–10:00 UTC, Monday–Friday** (excluding Chinese holidays). Everything else — including all weekend — is half price. For IST (UTC+5:30) that is roughly **06:30–09:30 and 11:30–15:30 IST**; evenings, nights and weekends are off-peak. Scheduling long autonomous runs off-peak effectively **doubles** your DeepSeek headroom. Source: [DeepSeek pricing docs](https://api-docs.deepseek.com/quick_start/pricing).

### Decision & embedding SKUs (Dec 6)

Console/API surface **decision and embedding SKUs** alongside the 32 chat models. They are **not chat/coding models** — no AA scores, no req/mo math in this repo. They are **not chat/coding models** — no AA scores, no req/mo math in this repo — but they matter for billing/sub-metering: embedding calls and decision endpoints draw outside the chat allowance model. **Pay with credit** is supported on the billing page (credits cover overage/Extra Usage). Re-verify the SKU list before building on it; the console count is stale (32).

### Billing & clients (Dec 6)

- **Pay with credit:** Go/Plus checkout supports **paying with credit balance** (covers subscription + Extra Usage overflow) alongside UPI/card/Link/Alipay/WeChat.
- **Clients:** validated set adds **OpenClaw and jcode** notes (see §7) — prefer a validated client for anything session-heavy; DeepSeek Harness / Copilot Chat / Kimi Code / MiMo Code remain problematic.

---

## 3. The full Go roster (API-32 / docs-32 — verified live Dec 6, 2026; Hy4 GA, Hy4 preview and Hy4 flash count separately)

Verified live on **December 6, 2026**, from [opencode.ai/docs/go](https://opencode.ai/docs/go/) and the Console. Counts: **API-32 / docs-32**. **AA scores below are v5.0.2** unless explicitly marked as retired history; v5.0.2 is the current scale in [02](./02-benchmarks.md).

**Frontier / high-intelligence**
- **Kimi K3.1 Pro** — AA **47** (v5.0.2), 1M ctx, vision, $2/$10/$0.20 (cache write $2), **$60 cap**¹ → ~739 measured req/mo. It is tied for #2 on Go with MiniMax M4; Argon (51) is still the ceiling.
- **Gemini 4 Argon** — AA **51 — the Go ceiling**, 1M ctx, vision; the 50% promo ended Nov 30, so it is **$4/$20/$0.20 at a $15 cap → ~209 req/mo**; **55-day retention** (worst on the roster; not ZDR).
- **MiniMax M4 (NEW Dec 3)** — AA **47**, 1M ctx, text+image, $0.80/$3.10/$0.05, **$15 cap → ~951 req/mo**, Vals 61.65%. The new premium value anchor.
- **GLM-5.4 (NEW Dec 3)** — AA **42**, 1M ctx, text/image/video, $1.40/$4.40/$0.26, **$15 cap → ~237 req/mo**; dominated on capacity by Qwen4 Max.
- **Qwen4 Max** — AA **43**, 984K ctx, $1.50/$4.50/$0.075 (cache write $1.875), $15 cap → ~443 req/mo.
- Grok 4.7 (xAI) — 500K ctx, vision, reasoning low→xhigh.
- Kimi K3 (Moonshot). **Kimi K2.7 Code removed Dec 1.**
- GLM-5.3, GLM-5.3-Flash (Z.ai / Zhipu). GLM-5.2 **removed Nov 19**.
- Qwen3.8 Max, Qwen3.8 Flash, Qwen3.7 Plus (Alibaba).
- GPT 6 Luna, GPT 5.6 Luna (OpenAI).
- Claude Haiku 5.5 (Anthropic) — fastest Claude, 1M ctx, adjustable effort.

**Workhorses / volume**
- DeepSeek V4.1 Flash, DeepSeek V4 Pro.
- MiMo-V2.6-Pro, MiMo-V2.6-Flash (Xiaomi).
- **MiniMax M3.1 Flash** — AA 29, 141.3 tok/s, 1.25s TTFT, $0.15/$0.60/$0.015, $20 cap → ~4,801 req/mo (the cheap-volume anchor).
- MiniMax M3 (tiered pricing above 512K tokens).
- LongCat-2.0 **removed Nov 22** (Meituan) — replaced by **LongCat-2.5 paid ($60 cap, 11,400/5h, China-hosted)**.
- **Hy4 (GA)**, Hy4 preview and **Hy4 flash (paid Nov 30)** (Tencent) — separate SKUs: $60, $30 and $100 caps; Hy4 flash is $0.07/$0.281/$0.003, AA 24. Hy3 (Tencent).
- Muse Spark 1.3 Contributor, Muse Spark 1.2 Contributor (Meta).

**Free / limited time**
- **Beam Contributor** (Reflection AI) — 501B/23B MoE, AA **18**, 30-day retention, **trains on prompts/completions**, limited regions.
- **Hy4 Flash Free** (Zen) — ZDR/no training, still free although Go `hy4-flash` is paid.
- **SubQ Savant 1.4 Free (NEW Dec 6)** — 4M ctx; no training, but requests are retained and may be reviewed (not ZDR).
- **Iceman Contributor Free** — **trains on prompts/completions** (Not ZDR).
- **Step 5** — re-released Nov 30 at $1/$2.70/$0.10, $15 cap, **AA 40**, 1M ctx + vision; ~562 req/mo. The API now marks it proprietary.

**Removed this cycle (Dec 6):** **Kimi K2.7 Code (Dec 1)**, **HungerG Free** (page-silent), **LongCat-2.0 (Nov 22)**, **GLM-5.2 (Nov 19)**, **LongCat 2.5 Free** (→ paid), **GLM-5.3-Flash Free** (page-silent). **Added:** **MiniMax M4**, **GLM-5.4**, **SubQ Savant 1.4 Free**, **Beam Contributor** (replaced Beam Free); **Hy4 flash** moved to paid. History: Space Bunny (Oct 19), LongCat 2.5 Preview Free (window ended), MiniMax M3.1 Flash Free (deprecated Nov 17 — free twins were DS + GLM). **Nov 17 history:** MiMo-V2.5/-Pro dropped the same day — roster went 29 → 34 → 32. Previously removed: Grok 4.6, Kimi K2.6, MiniMax M2.7, DeepSeek V4 Flash/Vision Exp, GLM-5.1, Qwen3.7 Max, Qwen3.6 Plus, MiniMax M2.5, Kimi K2.5.

---

## 4. Free and stealth models (important fine print)

Zen/Go free models as of **Dec 6, 2026** ([console/models](https://opencode.ai/docs/console/models/), [Go docs](https://opencode.ai/docs/go/)). The zero-retention floor is **DeepSeek V4.1 Flash Free + Hy4 Flash Free**; **SubQ** is no-training but retained:

| Model | Notes |
|---|---|
| **DeepSeek V4.1 Flash Free** | Free on Zen for a limited time; **zero-retention, no training**. AA 32 (the 1017 checkpoint). The free twin of the daily driver. |
| **Hy4 Flash Free** | Free on Zen; **zero-retention, no training**. The Go `hy4-flash` SKU is paid since Nov 30; this free lane remains. Not on AA. |
| **SubQ Savant 1.4 Free (NEW Dec 6)** | Beta; 4M-token context, text/image/PDF. Free with its own daily request limit. **No training**, but requests are retained and may be reviewed — **not ZDR**. Not on AA. |
| **Beam Contributor (changed Dec 1)** | Reflection AI Beam (501B/23B MoE, AA 18, Apache-2.0). Free, limited regions, 30-day retention — **but now trains on prompts/completions**. Never for client/PHI. |
| **Iceman Contributor Free** | On Go. **Trains on prompts/completions** (Not ZDR) — non-sensitive exploration only. |
| **Flint 40B Free** | 30-day retention and data may be used to improve the model. Non-sensitive exploration only. |
| **Tinsel Alpha Free** | 30-day retention, not trained. Certain regions only. |
| **Tidepool Alpha Free / Seaglass Alpha Free** | During the free period, data is retained and used to improve the model — **trains**. |
| **MiMo-V2.6-Flash Free** | Xiaomi free period; data may be used for training. Open-source/non-sensitive work only. |
| **Nemotron 3.5 Super VL / 3.5 Lightning Free** | NVIDIA trial endpoints; data logged, **do not submit personal/confidential data**. |
| **Big Pickle** | Zen stealth; **data may be used to improve the model**. Identity unknown; high-variance reliability. |
| **Jev 1.13 Free** | TypeSafe structured-decision model (not a chat model). |

**Removed from the free list this cycle:** **HungerG Free** (page-silent), **GLM-5.3-Flash Free** (page-silent), **LongCat 2.5 Free** (→ paid), **MiniMax M3.1 Flash Free** (deprecated Nov 17), Space Bunny Free, LongCat 2.5 Preview Free, LL Alpha Free, Muse Spark 1.3 Contributor Free, Exo Free.

**The paid "Contributor" SKUs left on Go are Muse Spark 1.3/1.2 — they still train on your prompts/completions** (and the free **Beam Contributor** and **Iceman Contributor Free** train too). Gemini 4 Argon is **not** a Contributor SKU: training-wise it is "Not used", **but retention is 55 days** per Go's privacy table. For client/PHI work prefer **Kimi K3.1 Pro or MiniMax M4 (both 0-day, not trained)**.

---

## 5. `opencode.ai/data` — what the whole user base actually runs

From the live telemetry page (7 days ending **Dec 6, 2026**, tokens; updated 2026-12-06T08:17Z):

| # | Model | Weekly tokens | Change |
|---|---|---|---|
| 1 | deepseek-v4.1-flash | **187T** | +2% |
| 2 | hy4-flash | **19T** | **−74%** (paid move) |
| 3 | seaglass-alpha | 5.8T | +291% |
| 4 | muse-spark-1.3-contributor | 4.1T | −10% |
| 5 | glm-5.3-flash | 3.6T | −9% |
| 6 | mimo-v2.6-flash | 3.1T | +12% |
| 7 | beam-1.0-501b-a23b | 2.5T | −51% |
| 8 | iceman | 2.4T | +32% |
| 9 | glm-5.3 | 2.0T | −30% |
| 10 | **subq-savant-1.4** | **1.4T** | **New** |
| 11 | gpt-6-luna | 1.2T | −1% |
| 12 | nemotron-3.5-super-vl | 1.1T | +61% |
| 13 | step-5 | 858B | −90% |
| 14 | deepseek-v4-pro | 843B | −13% |
| 15 | kimi-k3.1-pro | 525B | +24% |

**Takeaway:** DeepSeek V4.1 Flash is still the crowd's undisputed #1 (187T, +2%), but **Hy4 flash collapsed 74% after it moved from free to paid**. **SubQ Savant 1.4 entered at #10 (1.4T) in its first days**, and seaglass-alpha is the fastest riser (+291%). Muse Spark, GLM-5.3-Flash and Beam all declined. The paid Hy4 flash is now a volume bet, not a default.

---

## 6. What changed Sep → Oct 2026 (brief history)

| Date | Change |
|---|---|
| Aug 12 | Grok 4.6 added (later removed) |
| Aug 14 | GLM-5.3 added at a $15 allowance |
| Aug 20–26 | "Ox Alpha" stealth revealed as GLM-5.3-Flash; allowance later raised to $60 |
| Sep 2–4 | Muse Spark 1.3 Contributor added |
| Sep 10 | DeepSeek V4.1 Flash added (cap later raised to $80) |
| Sep 21–22 | Grok 4.7, GPT 6 Luna, MiMo-V2.6 Flash/Pro added |
| Sep 28 | Go Plus ($40) launched |
| Oct 7 | Claude Haiku 5.5 added ($15 cap) |
| Oct 8 | Step 5 Preview Free added; DeepSeek cap $60→$80; ZDR through Oct 31 |
| Oct 12 | Beam Free added; Muse Wonder/Wonder Full released (not on Go) |
| Oct 13 | Gemini 4 Argon Contributor added; Grok 4.6/K2.6/M2.7 removed |
| Oct 14–15 | Step 5 free→paid; open weights; Zen free twins (DeepSeek/GLM) |
| **Oct 19–25** | **Space Bunny revealed as early M3.1 Flash → removed; LongCat 2.5 Free removed; Kimi K3.1 Pro + MiniMax M3.1 Flash added; Step 5 promo ended; Argon renamed/50%-off and corrected to ZDR; Flint 40B Free appears on Zen** |
| Nov 19 / Nov 22 / Nov 24 | **GLM-5.2 removed (Nov 19); LongCat-2.0 removed (Nov 22) → LongCat-2.5 paid; HungerG Free added (Nov 24); GLM-5.3-Flash Free page-silent removed; DeepSeek ZDR → Dec 31** |
| **Dec 1–6** | **Kimi K2.7 Code deprecated (Dec 1); Beam Free → Beam Contributor (trains); Hy4 flash free→paid; MiniMax M4 + GLM-5.4 added (Dec 3); SubQ Savant 1.4 Free added (Dec 6); HungerG Free page-silent; Kimi K3.1 Pro cap $15→$60; Argon promo ended → $15 cap; Step 5 re-released AA 40** |

Sources: [opencode.ai/changelog](https://opencode.ai/changelog), [julien.cloud/opencode-go-models](https://julien.cloud/opencode-go-models/), [Go docs](https://opencode.ai/docs/go/), [console/models](https://opencode.ai/docs/console/models/), [opencode.ai/data](https://opencode.ai/data).

---

## 7. Reliability caveats (community-reported)

- OpenCode's router quality has varied: 429s/503s on hot models during demand spikes, and occasional doc-vs-router mismatches.
- Meter-accuracy issue anomalyco/opencode #43032 is **CLOSED not-planned** (Nov 27) — the old “flagged” wording is closed-unresolved history; treat the console meter as approximate and keep a margin.
- Free models are intended for the OpenCode client; some report 403s through other clients.
- **The free tier is high-churn** — Step 5 went paid, Space Bunny disappeared, LongCat 2.5 ended. Keep a fallback lane configured for every free model you rely on.
- Provider quantization varies for OpenRouter, but OpenCode states it does not quantize the Go-served models it validated.
- **Client support (Go docs, Nov 27):** validated clients include **Hermes, Claude Code, Codex, ZCode, Pi, jcode and Kilo Code CLI**, with **OpenClaw + jcode notes** (see Billing above); **DeepSeek Harness, GitHub Copilot Chat, Kimi Code and MiMo Code** are listed with **problematic session support** — prefer a validated client for anything session-heavy. **Pay with credit** is supported at checkout.

---

**Next:** [02 — Benchmarks](./02-benchmarks.md) · [03 — Task Playbook](./03-task-playbook.md) · [04 — Limits & Burn Rate](./04-limits-and-burn-rate.md) · [05 — Intelligence per Dollar](./05-intelligence-per-dollar.md)
