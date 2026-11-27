# 05 — Intelligence per Dollar: Value, Tiers & “Pay More for a Jump”

> **Snapshot: October 1, 2026; refreshed October 13, 16, 25, November 17, 18 and 27, 2026 — full AA v5.0.2 re-baseline; Nov 27 usage/caps refresh.** Intelligence = Artificial Analysis Intelligence Index **v5.0.2** (Nov 24 re-baseline; TB4.1 rescore + FrontierCode regrade). Every old score is **(v4.3.2, retired scale)** — history only, never mixed into a table or comparison. Costs are **measured per-request costs** on the **MEASURED profile** (30-day provider-side logs, Go account + all machines, window Oct 28–Nov 27 — see [04](./04-limits-and-burn-rate.md) §0): **3,250 input / 800 output+reasoning / 207,357 cache-read** per request (+5k cache-write where a model bills it; **Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — labeled frozen**) — the realistic fleet average, subagent traffic included. DeepSeek's measured cost is **$0.002144/req pinned** (33.2% peak share, Nov 27 pull). The old frozen **heavy mix** (7.8k in / 1.1k out / 146k cache) is kept as the conservative secondary column labeled "heavy".
>
> 🆕 **Nov 27 — the new stuff (current):** AA re-baselined **v5.0.1→v5.0.2** (Nov 24: Argon 50→51, K3.1 Pro 46→47, Haiku 36→37, DS 33→32, Q3.8 Flash 29→28; Neon 62 frontier entry). Value podium recomputed on the new triple: **Muse Spark 1.3 (41,124 pts/$, ⚠ trains) · MiMo-V2.6-Flash (21,435) · DeepSeek V4.1 Flash (14,925 — 46,642 req/mo, 10×)**. **GLM-5.3 bulk AA-32 lane (3,227 req/mo, 516 pts/$, 20×)**. **Argon (AA 51, 1,447 pts/$, 851 req/mo)** is the ceiling at 55-day retention; privacy-safe escalation **K3.1 Pro (AA 47, 588 pts/$, 188 req/mo)**. Cheap tier: **Q3.8 Flash drops to the 28-tier** (with GLM-5.3-Flash / GPT 6 Luna); **DS is now 32**; **Haiku 5.5 (37) is the best cheap lab model**.
> 🆕 **Nov 18 — history (superseded Nov 27):** podium was Muse 40,969 · MiMo-Flash 21,355 · DS 15,714 (47,619 req/mo); GLM-5.3 bulk lane 3,331/533; Argon AA 50/1,437/862; K3.1 Pro AA 46; Haiku 36; cheap tier 27–29.

---

## 1. Why flat-plan math is different

On a $10 flat plan, the “price” of using a model isn’t tokens — it’s **how much of the shared monthly allowance each request consumes** (normalized by that model's limit). Your real currency is *requests at a given intelligence level*.

Four metrics matter:

1. **AA points per $ of limit spend** — `AA ÷ $/request`. How efficiently limit-dollars buy intelligence.
2. **Monthly request capacity** — `allowance ÷ $/request`, on the **measured profile** (primary) and the **heavy mix** (conservative).
3. **Break-even vs $10** — requests/month at which the plan's $10 equals paying Go list prices per-token; also reads as "requests bought per $10 of list spend".
4. **Go multiplier** — face value of the monthly allowance: `cap ÷ $10` (DeepSeek's **10×** is the biggest on the platform).

A model can win on one and lose badly on another (K3.1 Pro has AA 47 but only 188 req/mo measured; MiMo-V2.6-Flash has 47,634 req/mo but AA 27).

---

## 2. The master value table (MEASURED profile — primary, Nov 27 basis)

Sorted by AA pts/$. AA = v5.0.2 (Nov 24 re-baseline). Heavy = the frozen conservative mix (labeled history). $/req = (3250·pi + 800·po + 207357·pcr + write·pcw)/1e6 (write 5k; Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — labeled frozen). DS measured $0.002144/req pinned (33.2% peak — do NOT recompute).

| Model | AA | $/req | Req/mo (measured) | Req/mo (heavy) | AA pts/$ | Break-even vs $10 | Go mult | Role |
|---|---|---|---|---|---|---|---|---|
| **Muse Spark 1.3 Contrib** | 37 (max) | $0.000900 | **66,688** | 46,440 | **41,124** | 11,115 | 6.0× | 🥇 value — **⚠ trains on data** |
| **MiMo-V2.6-Flash** | 27 | $0.001260 | **47,634** | 33,171 | **21,435** | 7,939 | 6.0× | 🥈 value — cheapest smart volume |
| **DeepSeek V4.1 Flash** | 32 (1017) | $0.002144 | **46,642** | 32,258 | **14,925** | 4,664 | **10.0×** | 🥉 value — volume king |
| **Claude Haiku 5.5 (≤100K)** | 37 (max) | $0.003424 | 4,381 | 5,376 | **10,807** | 2,921 | 1.5× | best cheap lab / subagent |
| **MiMo-V2.6-Pro** | 30 | $0.002861 | 5,242 | 3,074 | **10,484** | 3,495 | 1.5× | premium value |
| **GPT 6 Luna** | 28 (max) | $0.003205 | 4,681 | 5,376 | 8,738 | 3,121 | 1.5× | cheap lab |
| **MiniMax M3.1 Flash** | 29 | $0.004078 | 4,905 | 4,975 | 7,112 | 2,452 | 2.0× | paid quality/value |
| **Qwen3.8 Flash** | 28 | $0.005181 | 5,790 | 7,457 | 5,404 | 1,930 | 3.0× | thin independent cover |
| **GLM-5.3-Flash** | 28 | $0.007108 | 8,441 | 9,836 | 3,939 | 1,407 | 6.0× | cheap automation |
| **GPT 5.6 Luna** | 24 (max) | $0.007007 | 2,141 | 2,586 | 3,425 | 1,427 | 1.5× | second opinion |
| **DeepSeek V4 Pro (legacy)** | 23 (max) | $0.008291 (off-peak basis; peak = 2×) | 1,809 | 1,423 | 2,774 | 1,206 | 1.5× | legacy — avoid |
| **Hy4 (GA)** | 35 | $0.013420 | 4,471 | 3,899 | 2,608 | 745 | 6.0× | best mid-tier AA |
| **Claude Haiku 5.5 (>100K)** | 37 (max) | $0.017118 | 876 | 1,075 | 2,161 | 584 | 1.5× | what the fleet mix bills |
| **Gemini 4 Argon** | 51 (high) | $0.035236 | **851** | 728 | **1,447** | 284 | 3.0× | **ceiling** (55-day retention; 50%-off to Nov 30 — use-or-lose) |
| **MiniMax M3** | 19 | $0.014376 | 4,174 | 4,831 | 1,322 | 696 | 6.0× | capacity, low AA |
| **Qwen4 Max** | 43 | $0.033402 | 449 | 543 | 1,287 | 299 | 1.5× | fresh #3 (rel Nov 16) |
| **Step 5 Preview** | 29 | $0.026146 | 574 | 591 | 1,109 | 382 | 1.5× | open weights |
| **Kimi K3.1 Pro** | 47 (max) | $0.079979 | 188 | 269 | 588 | 125 | 1.5× | the ration — 1M ctx / Max effort |
| **GLM-5.3** | 32 (max) | $0.061983 | **3,227** | 3,720 | 516 | 161 | **20.0×** | bulk AA-32 lane (cap $200; Plus $400, Teams $205) |
| **Qwen3.8 Max** | 34 (0902 ⚠) | $0.075639 | 198 | 256 | 449 | 132 | 1.5× | visual-QA ration (OSWorld #1) |
| **Grok 4.7** | 35 (xhigh) | $0.114979 | 130 | 158 | 304 | 87 | 1.5× | reasoning ration |
| **Kimi K3** | 17 (low ⚠) | $0.098957 | 152 | 179 | 172 | 101 | 1.5× | ⚠ low-only score — do not over-read |
| **Beam Free** | 18 | $0 | ∞ | ∞ | ∞ | — | free | free mid-tier |

> **DeepSeek V4 Pro basis note:** the row's $0.008291/req is **off-peak basis; peak = 2×** (the 33.2% peak blend was applied only to V4.1 Flash's pinned $0.002144). Blended at 33.2% peak it would be ≈$0.01066/req → 1,407 req/mo · 2,157 pts/$ · break-even 938. **DS V4 Pro flat repricing noted Nov 27 — verify live before relying.**

**Free (∞ pts/$):** **DeepSeek V4.1 Flash Free (zero-retention)** · **Hy4 Flash Free (not on AA, zero-retention)** · **HungerG Free (NEW Nov 24, no training)** · **Beam Free (AA 18 on v5.0.1 — (v4.3.2, retired scale: 30); no training, 30-day retention)**. **GLM-5.3-Flash Free is page-silent removed (Nov 27)** — use Hy4 Flash Free instead. **LongCat free→paid** (LongCat-2.5 paid $60/11,400-5h/China-hosted; LongCat 2.5 Free removed). ⚠ **Iceman Contributor Free, Flint 40B Free, the MiMo free tier, Tidepool / Seaglass / Iceman-Free train or log on data** — never for client work.

**AA-unmeasured (v5.0.2) — capacity only (Nov 27 triple):** Hy3 ($0.008177 → 7,338) · Qwen3.7 Plus ($0.013374 → 4,486) · Kimi K2.7 Code ($0.045685 → 1,313) · LongCat-2.5 paid ($0.00318 → 18,873, $60/11,400-5h, China-hosted) · Muse Spark 1.2 (same price as 1.3 → 66,688 ⚠ trains). Removed: LongCat-2.0 (removed Nov 22; was 18,873) · GLM-5.2 legacy (removed Nov 19; was 968) · MiMo-V2.5 & -Pro (dropped Nov 17).

**Legacy / removed from Go (Zen or deprecated; avoid for new work):** Grok 4.6 (Zen only), DeepSeek V4 Flash (retired), Kimi K2.6, MiniMax M2.7, Space Bunny (revealed as an early M3.1 Flash). Their headline scores are all (v4.3.2, retired scale).

> **Haiku two-tier pricing:** the measured mix (170k prompt) **always bills the >100K tier** ($0.50/$2.50/$0.05 per 1M): **$0.017118/req → 876 req/mo, 2,161 pts/$**. The **≤100K row** ($0.10/$0.50/$0.01 → **$0.003424/req, 4,381 req/mo, 10,807 pts/$**) is the **subagent-context option** — keep explore/subagent contexts under 100K. Above that boundary, DeepSeek V4.1 Flash or MiMo-V2.6-Flash is cheaper and stronger. (Context: **Muse Ember** scores 36 max / 34 xhigh at $0.10/$0.50 — the cheapest 36-pt model anywhere — but it is not on Go; Haiku 5.5 is the 36-pt pick inside the roster.)

### The winners on v5.0.2

1. **Most intelligence per limit-dollar — Muse Spark 1.3 Contributor** (41,124 pts/$; 66,688 req/mo measured) — the mathematical winner, with the data-policy caveat: **it trains on your prompts**.
2. **Best free intelligence — the free floor.** DeepSeek V4.1 Flash Free and Hy4 Flash Free (both zero-retention) plus HungerG Free (NEW Nov 24, no training) can carry real non-critical work; **Beam Free** covers the no-training case (AA 18). GLM-5.3-Flash Free is page-silent removed (Nov 27); LongCat free→paid.
3. **Best sustainable intelligence per dollar — DeepSeek V4.1 Flash.** **46,642 requests/month measured** (32,258 heavy), **14,925 pts/$**, **10× multiplier** — and the free twin makes the marginal cost $0.
4. **Highest raw intelligence — Gemini 4 Argon (AA 51).** 1,447 pts/$ at 851 req/mo measured, 50%-off through Nov 30 (use-or-lose) — **but 55-day retention (worst on the roster)**, so it is no longer the privacy-safe pick. **K3.1 Pro (AA 47)** is the ration (188 req/mo, 588 pts/$) — reserve it for 1M-context and Max-effort work — and the **privacy-safe escalation** (0-day, not trained). **Haiku 5.5 (AA 37)** is the best cheap lab model and the best subagent pick (10,807 pts/$ at ≤100K).

### AA cost per task (v5.0.2 — AA's measured token usage; TB4.1 rescore + FrontierCode regrade Nov 24)

| Model | AA $/task | Model | AA $/task |
|---|---|---|---|
| MiMo-V2.6-Flash | **$0.13** | MiniMax M3 | $1.29 |
| GPT 6 Luna | $0.15 | DeepSeek V4 Pro | $1.77 |
| MiMo-V2.6-Pro | $0.26 | Step 5 Preview | $2.35 |
| Beam Free | $0.28 | Kimi K3 | $2.37 |
| GPT 5.6 Luna | $0.33 | Muse Spark 1.3 | $2.39 |
| Claude Haiku 5.5 | $0.41 | Qwen4 Max | $3.27 |
| MiniMax M3.1 Flash | $0.49 | Kimi K3.1 Pro | $3.68 |
| Qwen3.8 Flash | $0.57 | Gemini 4 Argon | $4.97 |
| GLM-5.3-Flash | $0.58 | GLM-5.3 | $5.01 |
| DeepSeek V4.1 Flash 1017 | $0.60 | Grok 4.7 | $7.77 |
| Hy4 (GA) | $1.03 | Qwen3.8 Max | $10.02 |

AA's **Cost per Task** = weighted-average USD to complete one index task from actual measured token usage (input, cache hit, cache write, reasoning, answer prices) ÷ task count — **not** AA "Price (Blended)". The old v4.3.2-era "cost to run the entire index" totals are **(v4.3.2, retired scale — history only)** and are not carried over to the new scale. Qwen3.8 Max remains the most expensive Go model per unit of work; MiMo-V2.6-Flash the cheapest measured.

---

## 3. Tier structure

### Tier 0 — Free (limited-time windows)
**DeepSeek V4.1 Flash Free (zero-retention) · Hy4 Flash Free (zero-retention) · HungerG Free (NEW Nov 24, no training) · Beam Free (AA 18, no training, 30-day) · Flint 40B Free (may train) · MiMo-V2.6-Flash Free (may train) · Iceman Contributor Free (trains on data).**
Unlimited, zero-allowance. The zero-retention pair + HungerG can carry real (non-critical) work. **GLM-5.3-Flash Free is page-silent removed (Nov 27); LongCat free→paid. Iceman / Flint / MiMo free + Tidepool / Seaglass train or log on data — never for client work.**

### Tier 1 — Workhorses (effectively unlimited at your pace)
**DeepSeek V4.1 Flash (46,642/mo measured) · Muse Spark 1.3 Contrib (66,688, ⚠ trains) · MiMo-V2.6-Flash (47,634) · GLM-5.3 (3,227/mo measured — the bulk AA-32 lane since the $200 cap) · LongCat-2.5 paid (18,873, $60/11,400-5h, China-hosted) · GLM-5.3-Flash (8,441) · Hy3 (7,338, AA unmeasured) · Qwen3.8 Flash (5,790) · MiniMax M3.1 Flash (4,905) · Hy4 GA (4,471) · MiniMax M3 (4,174) · Claude Haiku 5.5 ≤100K (4,381 — subagent contexts).**
$15–100 allowances, 5k–72k requests/month measured. This is where 90% of your work lives. Best quartet: **DeepSeek V4.1 Flash (general/volume) + its free twin (bulk) + MiniMax M3.1 Flash (paid quality) + GLM-5.3-Flash (cheap automation)** — plus **Haiku 5.5 (37) for subagents** and **MiMo-V2.6-Flash for cheap smart volume**.

### Tier 2 — Quality step-ups (AA 24–35, 0.7k–5.4k req/mo)
**Hy4 GA (35) · MiMo-V2.6-Pro (30) · GPT 6 Luna (28) · Step 5 Preview (29, open weights) · Qwen3.8 Flash (28) / GLM-5.3-Flash (28) · GPT 5.6 Luna (24).**
Smoother than the volume lane, far cheaper than the rations. Use for planning drafts, hard debugging, design review.

### Tier 3 — Top-end (ceiling = value on raw pts/$, with a privacy asterisk)
**Gemini 4 Argon (AA 51 — ceiling; 851 req/mo measured; 50%-off through Nov 30 use-or-lose — but 55-day retention, worst on the roster) · Qwen4 Max (AA 43 — fresh #3, 449 req/mo) · Kimi K3.1 Pro (AA 47 — the ration at 188 req/mo; 1M ctx + Max effort where they matter; the privacy-safe escalation at 0-day, not trained).**

### Tier 4 — Specialist rations ($15, ~160–260 req/mo)
**Grok 4.7 (35 — deep-reasoning) · Qwen3.8 Max (34 ⚠ 0902 snapshot — visual QA, OSWorld #1) · Kimi K3 (17 ⚠ low-only — marathon legacy code).**
~1–6 substantial tasks per week each. Reserve for what cheap models fail at.

### Tier 5 — Beyond Go (the real frontier, AA v5.0.2)
**Neon 62 frontier entry · Claude Fable 5.2 (65) · GPT-6.2 Astra (62) · Gemini 4 Carbon (60) · Claude Opus 5.5 (59) · GPT-6.2 Sol (57) / GPT-6 Astra (57) · Claude Sonnet 5.5 (55) / GPT-6.1 Sol (55) · Gemini 4 Hydrogen (54) · GPT-6.1 Terra (51) · Muse Wonder Full (50) · Claude Fable 5.1 · GPT-6 Sol (44).**
Not on Go. Available via **GitHub Copilot** or Zen pay-as-you-go.

---

## 4. “Pay a little more, maybe run out of limits, but get a huge jump”

Each row is a switch from **DeepSeek V4.1 Flash** (your baseline — **AA 32** for the 1017 checkpoint on v5.0.2; the base checkpoint is not measured). Capacity = req/mo on the measured profile (46,642 baseline, Nov 27 triple).

| Switch to | ΔAA | $/req (vs DeepSeek) | Capacity | When the jump is worth it |
|---|---|---|---|---|
| **DeepSeek V4.1 Flash Free / Hy4 Flash Free / HungerG Free** | **n/a** (free floor) | **$0 (×0 — free!)** | 46.6k → **∞** | Always, for non-critical work — zero-retention/no-training free floor. (GLM-5.3-Flash Free page-silent removed Nov 27.) |
| **Muse Spark 1.3 Contrib** | **+5** | $0.000900 (**×0.42 — cheaper!**) | → 66,688 (+43%) | Always — if the data policy is acceptable (⚠ it trains). |
| **MiMo-V2.6-Flash** | −5 | $0.001260 (×0.59) | → 47,634 (+2%) | Bulk/explore lane: more capacity, cheaper, 5 AA lower. |
| **Claude Haiku 5.5 (≤100K / >100K)** | **+5** | $0.003424 (×1.6) / $0.017118 (×8.0) | → 4,381 / 876 | Subagents, quick edits, compactions — best cheap lab model (AA 37). |
| **MiMo-V2.6-Pro** | −2 | $0.002861 (×1.3) | → 5,242 | Any task where first-try success matters. |
| **MiniMax M3.1 Flash** | −3 | $0.004078 (×1.9) | → 4,905 | The paid quality lane: 141 tok/s, 1.25s TTFT, 7,112 pts/$. |
| **Qwen3.8 Flash** | −4 | $0.005181 (×2.4) | → 5,790 | Now the 28-tier with GLM-5.3-Flash / GPT 6 Luna — thin independent cover. |
| **GLM-5.3-Flash** | −4 | $0.007108 (×3.3) | → 8,441 | Cheap automation. |
| **GPT 5.6 Luna** | −8 | $0.007007 (×3.3) | → 2,141 | Second opinion. |
| **DeepSeek V4 Pro (legacy)** | −9 | $0.008291 (×3.9; off-peak basis, peak = 2×) | → 1,809 | Legacy — avoid (flat repricing noted Nov 27). |
| **Hy4 (GA)** | **+3** | $0.013420 (×6.3) | → 4,471 | Best AA under the top end, at workhorse capacity. |
| **Gemini 4 Argon** | **+19** | $0.035236 (×16.4) | → **851** (−98%) | **The jump**: ceiling at 55-day retention — fine for non-client work, contract-check for client/PHI. |
| **Qwen4 Max** | **+11** | $0.033402 (×15.6) | → **449** (−99%) | Fresh flagship (rel Nov 16), 984K ctx, scored on v5.0.1 out of the box. |
| **GLM-5.3** | 0 | $0.061983 (×28.9) | → **3,227** (−93%) | Bulk AA-32 lane since the $200 cap (20×) — terminal/security, deep refactors, harness work at volume. |
| **Kimi K3.1 Pro** | **+15** | $0.079979 (×37.3) | → **188** (−99.6%) | 1M ctx + Max effort — the specialist ration and privacy-safe escalation. |
| **Qwen3.8 Max** | +2 (0902 ⚠) | $0.075639 (×35.3) | → 198 (−99.6%) | Visual QA (OSWorld #1), screenshot/vision verification. |
| **Kimi K3** | −15 (low ⚠) | $0.098957 (×46.1) | → 152 (−99.7%) | Multi-hour marathons on 1M-context legacy code; superseded by K3.1 Pro. |
| **Grok 4.7** | +3 | $0.114979 (×53.6) | → 130 (−99.7%) | Deep-reasoning specialist. |
| **Claude Opus 5.5** (not Go) | **+27** | ~×100–300 (estimate) | ~50–150 req/mo via Copilot | Genuinely impossible tasks; must-not-fail deliverables. |

### How to think about “huge jump” economics

- **Retry math:** if DeepSeek V4.1 Flash needs 3 attempts where Opus 5.5 (AA 59) needs 1, DeepSeek still costs **orders of magnitude less** (~100–300×, estimate unchanged from the Oct 25 cycle). So for *convergent* tasks (bugs you can reproduce, code you can test), cheap-model retries beat premium every time.
- **Premium is worth it when:** failure is expensive (production deploy, security, data migration), the task is **non-convergent** (one-shot long-horizon planning, ambiguous architecture), or cheap models demonstrably loop. **Argon at AA 51 is the “non-convergent” workhorse for non-client work** — 851 req/mo, 55-day retention (contract-check before client/PHI). **K3.1 Pro** is the escalation when 1M context or Max effort matters more than volume — and the privacy-safe one.
- **The rational portfolio (Nov 27):** ~50% DeepSeek V4.1 Flash (+free twin/bulk: DS Free + Hy4 Flash Free + HungerG) + ~15% MiniMax M3.1 Flash (paid quality) + ~8% MiMo-V2.6-Flash/Haiku 5.5 (37) (explore/subagents) + ~8% Argon (planning/agentic, 55-day retention — contract-check for client work) + ~5% K3.1 Pro (AA 47, 1M ctx / Max effort, privacy-safe) + ~2% Step 5/MiMo-V2.6-Pro + ~1% Qwen4 Max/Qwen3.8 Max (visual) + <1% Opus-class + GLM-5.3 bulk overflow (20×). This concentrates usage on the high solo-coverage lanes — the models are one shared allowance (normalized per model limit), so those lanes consume the least of it per request.

---

## 5. Value vs the outside world (Go vs BYOK)

- **The multiplier is the core Go deal:** $10 buys up to **$200 of usage** at list rates (**GLM-5.3, 20×** — the biggest on the platform since the Nov 18 cap raise), **$100** (DeepSeek V4.1 Flash, 10×), **$60** (MiMo-V2.6-Flash, GLM-5.3-Flash, Muse Spark, Hy4 GA, LongCat-2.5 paid, MiniMax M3 — 6×), **$30** (Argon, Qwen3.8 Flash — 3×), **$20** (MiniMax M3.1 Flash — 2×), or **$15** (the premium rations — 1.5×). Per-model detail in [12](./12-opencode-vs-direct.md).
- **Go vs direct API:** a light user (100M tokens/month at agentic cache mix) might spend $25–30 on DeepSeek’s API, making Go’s $10 superior; very light users (<$10 equivalent) are better off pure BYOK. **Kimi Code/Z.ai/Xiaomi/StepFun** can beat Go for single-model focus — see [13](./13-best-value-coding-plans.md).
- **Revealed preference (telemetry, week to Oct 25):** DeepSeek V4.1 Flash **119T** tokens (#1, +39%), **MiniMax M3.1 Flash 37T (#2, +92%)**, GLM-5.3-Flash 8.9T, Muse Spark 7.6T (−76%), MiMo-Flash 7.2T, Beam 5.3T. The market has already voted: **cheap near-frontier models win the bulk of agent traffic**.
- **Zen overflow** is the flexible pressure valve: keep **Extra Usage** enabled so Go gracefully degrades instead of blocking. Zen also carries the free DS/GLM twins and the paid Argon (50% off through Nov 30).
- **Go Plus verdict:** worth it if your usage concentrates on the $15-tier rations (4×), Argon (4× → $120), M3.1 Flash (4× → $80), Qwen3.8 Flash (3×), or GLM-5.3 overflow (2× → $400); poor for DeepSeek V4.1 Flash / MiMo / Muse (2×). **Go Teams ($20/member/mo)** gives every member their own limits, adds **+$5/mo on every model cap** (e.g. GLM-5.3 $200→$205, DeepSeek $100→$105, K3.1 Pro $15→$20), and starts with **Extra Usage ON**. For DeepSeek-heavy users, **Go + Zen balance > Go Plus**.

---

## 6. The single most important value conclusion

> **The ceiling and the value story both changed — and they changed together.**
>
> **Gemini 4 Argon (AA 51)** is the intelligence ceiling on Go (1,447 pts/$, 851 req/mo measured, 50%-off through Nov 30 use-or-lose) — **but 55-day retention (worst on the roster)**, so the old "privacy-clean / best top-end value" framing is withdrawn: use it for non-client work, contract-check for client/PHI, and escalate privacy-safe to **K3.1 Pro (AA 47, 0-day, not trained)**. The **cheap tier is re-derived**: Step 5 / M3.1 Flash = 29, **Q3.8 Flash drops to the 28-tier** (with GLM-5.3-Flash / GPT 6 Luna), MiMo-V2.6-Flash = 27 — pick those on capacity/price/speed/privacy, not on a 2-point AA delta. **Haiku 5.5 (AA 37) is the best cheap lab model** and the best subagent pick (10,807 pts/$ at ≤100K). The value podium is **Muse Spark 1.3 (41,124 pts/$ ⚠ trains) · MiMo-V2.6-Flash (21,435) · DeepSeek V4.1 Flash (14,925, 46,642 req/mo, 10×)** — the volume king unchanged in role, upgraded in evidence (measured provider-side, not frozen). **GLM-5.3: $200 cap → 3,227 req/mo, 20× — a bulk AA-32 lane, not a ration. DS is now AA 32.**
>
> The winning strategy is **portfolio routing v5**: bulk on **DeepSeek V4.1 Flash + its free twins (DS Free + Hy4 Flash Free + HungerG)**, paid quality on **M3.1 Flash**, free quality on **DS Free / Hy4 Flash Free**, explore/subagents on **MiMo-V2.6-Flash / Haiku 5.5 (37)**, planning and non-convergent work on **Argon (55-day retention — non-client only)**, the 1M-context/Max-effort 5% on **K3.1 Pro (privacy-safe)**, bulk overflow on **GLM-5.3 (20×)**, visual QA on **Qwen3.8 Max / Qwen4 Max**, and keep the $15 rations for the few tasks where their specific strengths matter. Escalate outside Go only for must-not-fail work.

---

**Next:** [06 — Free Models & Privacy](./06-free-models-and-privacy.md) · [07 — Recommended Config](./07-recommended-config.md)
