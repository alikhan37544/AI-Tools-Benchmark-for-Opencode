# 05 — Intelligence per Dollar: Value, Tiers & “Pay More for a Jump”

> **Snapshot: October 1, 2026; refreshed through December 6, 2026 — AA v5.0.2; Dec 6 usage/caps refresh.** Intelligence = Artificial Analysis Intelligence Index **v5.0.2** (Nov 24 re-baseline; TB4.1 rescore + FrontierCode regrade). Every old score is **(v4.3.2, retired scale)** — history only, never mixed into a table or comparison. Costs are **measured per-request costs** on the **MEASURED profile** (30-day provider-side logs, Go account + all machines, window Nov 6–Dec 6 — see [04](./04-limits-and-burn-rate.md) §0): **3,272 input / 816 output+reasoning / 212,380 cache-read** per request (+5k cache-write where a model bills it; **Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — labeled frozen**) — the realistic fleet average, subagent traffic included. DeepSeek's measured cost is **$0.002204/req pinned** (35.2% peak share, Dec 6 pull). The old frozen **heavy mix** (7.8k in / 1.1k out / 146k cache) is kept as the conservative secondary column labeled "heavy".
>
> 🆕 **Dec 6 — the new stuff (current):** value podium on the new triple: **Muse Spark 1.3 (40,430 pts/$, ⚠ trains) · Hy4 flash (21,908) · MiMo-V2.6-Flash (21,074) · DeepSeek V4.1 Flash (14,522 — 45,382 req/mo, 10×)**. **MiniMax M4 (AA 47, 2,981 pts/$, ~951 req/mo)** is the new premium value anchor; **K3.1 Pro (AA 47, 579 pts/$, ~739 req/mo)** is the privacy-safe specialist. **Argon (AA 51, 709 pts/$, ~209 req/mo)** is still the ceiling but the promo ended. **GLM-5.3 bulk AA-32 lane (3,155 req/mo, 505 pts/$, 20×)**. **Step 5 re-scored 40 (1,497 pts/$, ~562/mo)**. Cheap tier: M3.1 Flash 29; Qwen3.8 Flash / GLM-5.3-Flash / GPT 6 Luna 28; MiMo-Flash 27.
>
> 🆕 **Nov 27 — history (superseded Dec 6):** AA v5.0.2 re-baseline (Argon 51, K3.1 Pro 47, Haiku 37, DS 32, Q3.8 Flash 28). Podium was Muse 41,124 · MiMo-Flash 21,435 · DS 14,925 (46,642/mo); Argon 851/mo at the $30 promo cap; K3.1 Pro 188/mo at the $15 hold.
> 🆕 **Nov 18 — history (superseded Nov 27):** podium was Muse 40,969 · MiMo-Flash 21,355 · DS 15,714 (47,619 req/mo); GLM-5.3 bulk lane 3,331/533; Argon AA 50/1,437/862; K3.1 Pro AA 46; Haiku 36; cheap tier 27–29.

---

## 1. Why flat-plan math is different

On a $10 flat plan, the “price” of using a model isn’t tokens — it’s **how much of the shared monthly allowance each request consumes** (normalized by that model's limit). Your real currency is *requests at a given intelligence level*.

Four metrics matter:

1. **AA points per $ of limit spend** — `AA ÷ $/request`. How efficiently limit-dollars buy intelligence.
2. **Monthly request capacity** — `allowance ÷ $/request`, on the **measured profile** (primary) and the **heavy mix** (conservative).
3. **Break-even vs $10** — requests/month at which the plan's $10 equals paying Go list prices per-token; also reads as "requests bought per $10 of list spend".
4. **Go multiplier** — face value of the monthly allowance: `cap ÷ $10` (DeepSeek's **10×** is the biggest on the platform).

A model can win on one and lose badly on another (K3.1 Pro has AA 47 at ~739 req/mo measured; MiMo-V2.6-Flash has 46,830 req/mo but AA 27).

---

## 2. The master value table (MEASURED profile — primary, Nov 27 basis)

Sorted by AA pts/$. AA = v5.0.2 (Nov 24 re-baseline). Heavy = the frozen conservative mix (labeled history). $/req = (3272·pi + 816·po + 212380·pcr + write·pcw)/1e6 (write 5k; Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — labeled frozen). DS measured $0.002204/req pinned (35.2% peak — do NOT recompute).

| Model | AA | $/req | Req/mo (measured) | Req/mo (heavy) | AA pts/$ | Break-even vs $10 | Go mult | Role |
|---|---|---|---|---|---|---|---|---|
| **Muse Spark 1.3 Contributor** | 37 | $0.00092 | 65,562 | 46,440 | **40,430** | 10,927 | 6.0× | 🥇 value — **⚠ trains on data** |
| **MiMo-V2.6-Flash** | 27 | $0.00128 | 46,830 | 33,171 | **21,074** | 7,805 | 6.0× | 🥈 value — cheap smart volume |
| **Hy4 flash** | 24 | $0.00110 | 91,285 | 77,334 | **21,908** | 9,128 | 10.0× | 🥉 value — cheapest AA task, 10× |
| **DeepSeek V4.1 Flash** | 32 | $0.00220 | 45,382 | 32,607 | **14,522** | 4,538 | 10.0× | volume king — 10× |
| **Claude Haiku 5.5 (≤100K)** | 37 | $0.00348 | 4,305 | 4,392 | **10,620** | 2,870 | 1.5× | best cheap lab / subagent |
| **MiMo-V2.6-Pro** | 30 | $0.00290 | 5,167 | 3,074 | **10,334** | 3,445 | 1.5× | premium value |
| **GPT 6 Luna (≤272K)** | 28 | $0.00327 | 4,594 | 4,693 | **8,576** | 3,063 | 1.5× | cheap lab |
| **MiniMax M3.1 Flash** | 29 | $0.00417 | 4,801 | 4,975 | **6,961** | 2,400 | 2.0× | cheap paid volume |
| **Qwen3.8 Flash** | 28 | $0.00527 | 5,690 | 5,973 | **5,311** | 1,897 | 3.0× | bulk vision |
| **GLM-5.3-Flash** | 28 | $0.00727 | 8,253 | 9,836 | **3,851** | 1,375 | 6.0× | cheap automation |
| **GPT 5.6 Luna (≤272K)** | 24 | $0.00713 | 2,103 | 2,128 | **3,365** | 1,402 | 1.5× | second opinion |
| **DeepSeek V4 Pro (0813)** | 23 | $0.00845 | 1,776 | 1,423 | **2,723** | 1,184 | 1.5× | legacy — off-peak basis |
| **Hy4 (GA)** | 35 | $0.01369 | 4,383 | 3,899 | **2,557** | 730 | 6.0× | best mid-tier AA |
| **Claude Haiku 5.5 (>100K)** | 37 | $0.01742 | 861 | 878 | **2,124** | 574 | 1.5× | what the fleet mix bills |
| **Gemini 4 Argon** | 51 | $0.07188 | 209 | 182 | **709** | 139 | 1.5× | **ceiling** — 55-day, ~209/mo |
| **MiniMax M4** | 47 | $0.01577 | 951 | 885 | **2,981** | 634 | 1.5× | **premium value** — AA 47 |
| **MiniMax M3 (≤512K)** | 19 | $0.01470 | 4,081 | 4,831 | **1,292** | 680 | 6.0× | capacity, low AA |
| **Qwen4 Max** | 43 | $0.03388 | 443 | 406 | **1,269** | 295 | 1.5× | top Go score after Argon |
| **GLM-5.4** | 42 | $0.06339 | 237 | 279 | **663** | 158 | 1.5× | GLM flagship — capacity-poor |
| **Step 5** | 40 | $0.02671 | 562 | 591 | **1,497** | 374 | 1.5× | re-released AA 40 |
| **Kimi K3.1 Pro** | 47 | $0.08119 | 739 | 752 | **579** | 123 | 6.0× | 1M-ctx / Max-effort specialist |
| **GLM-5.3** | 32 | $0.06339 | 3,155 | 3,723 | **505** | 158 | 20.0× | bulk AA-32 lane (20×) |
| **Qwen3.8 Max** | 34 | $0.06453 | 232 | 256 | **527** | 155 | 1.5× | visual-QA ration |
| **Grok 4.7 (≤200K)** | 35 | $0.11763 | 128 | 158 | **298** | 85 | 1.5× | reasoning ration |
| **Kimi K3** | 17 | $0.10077 | 149 | 152 | **169** | 99 | 1.5× | ⚠ low-only score |
| **Beam Contributor** | 18 | $0 | ∞ | ∞ | **∞** | — | free | free — **⚠ now trains** |

> **DeepSeek V4 Pro basis note:** the row's $0.00845/req is **off-peak basis; peak = 2×** (the 35.2% peak blend was applied only to V4.1 Flash's pinned $0.002204). Blended at 35.2% peak it would be ≈$0.01142/req → 1,313 req/mo · 2,014 pts/$ · break-even 876. **DS V4 Pro flat repricing noted Nov 27 — verify live before relying.**

**Free (∞ pts/$):** **DeepSeek V4.1 Flash Free (zero-retention)** · **Hy4 Flash Free (not on AA, zero-retention)** · **SubQ Savant 1.4 Free (4M ctx; no training but retained/reviewed)** · **Beam Contributor (AA 18; free but now trains)**. **GLM-5.3-Flash Free and HungerG Free are gone** (page-silent). **LongCat is paid** (LongCat-2.5 $60, 11,400/5h, China-hosted). ⚠ **Beam Contributor, Iceman Contributor Free, Flint 40B Free, the MiMo free tier, Tidepool / Seaglass train or log on data** — never for client work.

**AA-unmeasured (v5.0.2) — capacity only (Dec 6 triple):** Hy3 ($0.008365 → 7,173) · Qwen3.7 Plus ($0.013610 → 4,409) · LongCat-2.5 paid ($0.003235 → 18,547, $60/11,400-5h, China-hosted) · Muse Spark 1.2 (same price as 1.3 → 65,562 ⚠ trains) · Hy4 preview ($0.013690 → 2,191) · SubQ Savant 1.4 Free (∞, 4M ctx). Removed: Kimi K2.7 Code (Dec 1; was 1,313) · HungerG Free · LongCat-2.0 · GLM-5.2 legacy · MiMo-V2.5 & -Pro.

**Legacy / removed from Go (Zen or deprecated; avoid for new work):** Grok 4.6 (Zen only), DeepSeek V4 Flash (retired), Kimi K2.6, MiniMax M2.7, Space Bunny (revealed as an early M3.1 Flash). Their headline scores are all (v4.3.2, retired scale).

> **Haiku two-tier pricing:** the measured mix (170k prompt) **always bills the >100K tier** ($0.50/$2.50/$0.05 per 1M): **$0.017118/req → 876 req/mo, 2,161 pts/$**. The **≤100K row** ($0.10/$0.50/$0.01 → **$0.003424/req, 4,381 req/mo, 10,807 pts/$**) is the **subagent-context option** — keep explore/subagent contexts under 100K. Above that boundary, DeepSeek V4.1 Flash or MiMo-V2.6-Flash is cheaper and stronger. (Context: **Muse Ember** scores 36 max / 34 xhigh at $0.10/$0.50 — the cheapest 36-pt model anywhere — but it is not on Go; Haiku 5.5 is the 36-pt pick inside the roster.)

### The winners on v5.0.2

1. **Most intelligence per limit-dollar — Muse Spark 1.3 Contributor** (40,430 pts/$; 65,562 req/mo measured) — the mathematical winner, with the data-policy caveat: **it trains on your prompts**.
2. **Best free intelligence — the zero-retention floor.** DeepSeek V4.1 Flash Free and Hy4 Flash Free can carry real non-critical work; **SubQ Savant 1.4 Free** adds a 4M context but is retained/reviewed, not ZDR. Beam Contributor now trains.
3. **Best sustainable intelligence per dollar — DeepSeek V4.1 Flash.** **45,382 requests/month measured** (32,607 heavy), **14,522 pts/$**, **10× multiplier** — and the free twin makes the marginal cost $0.
4. **Best premium value — MiniMax M4 (AA 47).** **~951 req/mo**, **2,981 pts/$**, 0-day, 1M ctx — it ties K3.1 Pro on AA and gives ~4.5× Argon's capacity. **K3.1 Pro (AA 47, ~739/mo, 579 pts/$)** is the max-effort/1M-ctx specialist and the privacy-safe pick.
5. **Highest raw intelligence — Gemini 4 Argon (AA 51).** 709 pts/$ at **~209 req/mo** after the promo ended — **55-day retention (worst on the roster)**, so it is a non-client luxury lane, not the default. **Haiku 5.5 (AA 37)** remains the best cheap lab model and subagent pick (10,620 pts/$ at ≤100K).

### AA cost per task (v5.0.2 — AA's measured token usage; TB4.1 rescore + FrontierCode regrade Nov 24)

| Model | AA $/task | Model | AA $/task |
|---|---|---|---|
| Hy4 flash | **$0.0562** | MiniMax M3 | $1.29 |
| GPT 6 Luna | $0.15 | Step 5 | $1.48 |
| MiMo-V2.6-Pro | $0.26 | MiniMax M4 | $1.74 |
| Beam Contributor | $0.28 | DeepSeek V4 Pro | $1.77 |
| GPT 5.6 Luna | $0.33 | Kimi K3 | $2.37 |
| Claude Haiku 5.5 | $0.41 | Muse Spark 1.3 | $2.39 |
| MiniMax M3.1 Flash | $0.49 | Qwen4 Max | $3.27 |
| Qwen3.8 Flash | $0.57 | Kimi K3.1 Pro | $3.68 |
| GLM-5.3-Flash | $0.58 | Argon | $4.97 |
| DeepSeek V4.1 Flash 1017 | $0.60 | GLM-5.3 | $5.01 |
| Hy4 (GA) | $1.03 | GLM-5.4 | $5.08 |
| MiMo-V2.6-Flash | $0.13 | Grok 4.7 | $7.77 |
| | | Qwen3.8 Max | $10.02 |

AA's **Cost per Task** = weighted-average USD to complete one index task from actual measured token usage (input, cache hit, cache write, reasoning, answer prices) ÷ task count — **not** AA "Price (Blended)". The old v4.3.2-era "cost to run the entire index" totals are **(v4.3.2, retired scale — history only)** and are not carried over to the new scale. Qwen3.8 Max remains the most expensive Go model per unit of work; MiMo-V2.6-Flash the cheapest measured.

---

## 3. Tier structure

### Tier 0 — Free (limited-time windows)
**DeepSeek V4.1 Flash Free (zero-retention) · Hy4 Flash Free (zero-retention) · SubQ Savant 1.4 Free (4M ctx; no training but retained/reviewed) · Beam Contributor (AA 18; now trains) · Flint 40B Free (may train) · MiMo-V2.6-Flash Free (may train) · Iceman Contributor Free (trains).**
Unlimited, zero-allowance. Only **DeepSeek Free + Hy4 Flash Free** are zero-retention; SubQ is no-training but retained. **Beam Contributor, Iceman, Flint and MiMo free train or log on data — never for client work.**

### Tier 1 — Workhorses (effectively unlimited at your pace)
**DeepSeek V4.1 Flash (45,382/mo measured) · Hy4 flash (91,285) · Muse Spark 1.3 Contrib (65,562, ⚠ trains) · MiMo-V2.6-Flash (46,830) · GLM-5.3 (3,155/mo — the bulk AA-32 lane since the $200 cap) · LongCat-2.5 paid (18,547, $60/11,400-5h, China-hosted) · GLM-5.3-Flash (8,253) · Hy3 (7,173, AA unmeasured) · Qwen3.8 Flash (5,690) · MiniMax M3.1 Flash (4,801) · Hy4 GA (4,383) · MiniMax M3 (4,081) · Claude Haiku 5.5 ≤100K (4,305 — subagent contexts) · MiniMax M4 (951 — premium value) · Step 5 (562, AA 40).**
$15–200 allowances, 500–91k requests/month measured. This is where 90% of your work lives. Best quartet: **DeepSeek V4.1 Flash (general/volume) + its free twin (bulk) + MiniMax M4 (premium quality) + GLM-5.3-Flash (cheap automation)** — plus **Haiku 5.5 (37) for subagents** and **Hy4 flash for the cheapest AA task**.

### Tier 2 — Quality step-ups (AA 24–43, 0.2k–5.2k req/mo)
**GLM-5.4 (42, ~237/mo) · Qwen4 Max (43, ~443/mo) · Hy4 GA (35) · MiMo-V2.6-Pro (30) · GPT 6 Luna (28) · Step 5 (40, ~562/mo) · Qwen3.8 Flash (28) / GLM-5.3-Flash (28) · GPT 5.6 Luna (24).**
Smoother than the volume lane, far cheaper than the top end. Use for planning drafts, hard debugging, design review.

### Tier 3 — Top-end (ceiling vs value)
**Gemini 4 Argon (AA 51 — ceiling; ~209 req/mo after the promo ended; 55-day retention, worst on the roster) · Kimi K3.1 Pro (AA 47 — $60 cap, ~739/mo; 1M ctx + Max effort; 0-day) · MiniMax M4 (AA 47 — ~951/mo; the premium value pick; 0-day) · Qwen4 Max (AA 43 — ~443/mo) · GLM-5.4 (AA 42 — ~237/mo).**

### Tier 4 — Specialist rations (~128–232 req/mo)
**Grok 4.7 (35 — deep-reasoning) · Qwen3.8 Max (34 ⚠ 0902 snapshot — visual QA, OSWorld #1) · Kimi K3 (17 ⚠ low-only — marathon legacy code).**
~1–6 substantial tasks per week each. Reserve for what cheap models fail at.

### Tier 5 — Beyond Go (the real frontier, AA v5.0.2)
**Claude Fable 5.2 (65) · Gemini 4 Neon (62) · GPT-6.2 Astra (62) · Gemini 4 Carbon (60) · Claude Opus 5.5 (59) · GPT-6.2 Sol (57) / GPT-6 Astra (57) · Claude Sonnet 5.5 (55) / GPT-6.1 Sol (55) · Gemini 4 Hydrogen (54) · GPT-6.1 Terra (51) · Muse Wonder Full (50) · Claude Fable 5.1 · GPT-6 Sol (44).**
Not on Go. Available via **GitHub Copilot** or Zen pay-as-you-go.

---

## 4. “Pay a little more, maybe run out of limits, but get a huge jump”

Each row is a switch from **DeepSeek V4.1 Flash** (your baseline — **AA 32** for the 1017 checkpoint on v5.0.2; the base checkpoint is not measured). Capacity = req/mo on the measured profile (**45,382 baseline, Dec 6 triple**).

| Switch to | ΔAA | $/req (vs DeepSeek) | Capacity | When the jump is worth it |
|---|---|---|---|---|
| **DeepSeek Free / Hy4 Flash Free / SubQ** | **n/a** (free floor) | **$0** | 45.4k → **∞** | Always, for non-critical work — the two ZDR twins; SubQ is no-training but retained. |
| **Muse Spark 1.3 Contrib** | **+5** | $0.000915 (**×0.42 — cheaper!**) | → 65,562 (+44%) | Always — if the data policy is acceptable (⚠ it trains). |
| **Hy4 flash** | −8 | $0.001096 (×0.50) | → 91,285 (+101%) | Cheapest AA task on Go; paid since Nov 30, but the free twin is $0. |
| **MiMo-V2.6-Flash** | −5 | $0.001281 (×0.58) | → 46,830 (+3%) | Bulk/explore lane: more capacity, cheaper, 5 AA lower. |
| **Claude Haiku 5.5 (≤100K / >100K)** | **+5** | $0.003484 (×1.58) / $0.017421 (×7.9) | → 4,305 / 861 | Subagents, quick edits, compactions — best cheap lab model (AA 37). |
| **MiMo-V2.6-Pro** | −2 | $0.002903 (×1.32) | → 5,167 | Any task where first-try success matters. |
| **MiniMax M3.1 Flash** | −3 | $0.004166 (×1.89) | → 4,801 | Cheap paid volume: 141 tok/s, 1.25s TTFT, 6,961 pts/$. |
| **Qwen3.8 Flash** | −4 | $0.005273 (×2.39) | → 5,690 | Bulk vision; thin independent cover. |
| **GLM-5.3-Flash** | −4 | $0.007271 (×3.30) | → 8,253 | Cheap automation. |
| **GPT 5.6 Luna** | −8 | $0.007131 (×3.24) | → 2,103 | Second opinion. |
| **DeepSeek V4 Pro (legacy)** | −9 | $0.008448 (×3.83; off-peak, peak = 2×) | → 1,776 | Legacy — avoid. |
| **Hy4 (GA)** | **+3** | $0.013690 (×6.21) | → 4,383 | Best AA under the top end, at workhorse capacity. |
| **MiniMax M4** | **+15** | $0.015767 (×7.15) | → **951** (−98%) | **The premium value jump**: AA 47, 0-day, 1M ctx, ~4.5× Argon's capacity. |
| **Qwen4 Max** | **+11** | $0.033884 (×15.4) | → **443** (−99%) | Top Go score after Argon; 984K ctx. |
| **GLM-5.4** | +10 | $0.063390 (×28.8) | → **237** (−99.5%) | GLM/Spider lineage; capacity-poor vs Qwen4 Max. |
| **Gemini 4 Argon** | **+19** | $0.071880 (×32.6) | → **209** (−99.5%) | **The quality jump**: AA 51 at 55-day retention — non-client only. |
| **GLM-5.3** | 0 | $0.063390 (×28.8) | → **3,155** (−93%) | Bulk AA-32 lane (20×) — terminal/security, deep refactors, harness work. |
| **Kimi K3.1 Pro** | **+15** | $0.081190 (×36.8) | → **739** (−98.4%) | 1M ctx + Max effort — the privacy-safe specialist. |
| **Qwen3.8 Max** | +2 (0902 ⚠) | $0.064530 (×29.3) | → 232 (−99.5%) | Visual QA (OSWorld #1), screenshot/vision verification. |
| **Kimi K3** | −15 (low ⚠) | $0.100770 (×45.7) | → 149 (−99.7%) | Legacy 1M-context marathons; superseded by K3.1 Pro. |
| **Grok 4.7** | +3 | $0.117630 (×53.4) | → 128 (−99.7%) | Deep-reasoning specialist. |
| **Claude Opus 5.5** (not Go) | **+27** | ~×100–300 (estimate) | ~50–150 req/mo via Copilot | Genuinely impossible tasks; must-not-fail deliverables. |

### How to think about “huge jump” economics

- **Retry math:** if DeepSeek V4.1 Flash needs 3 attempts where Opus 5.5 (AA 59) needs 1, DeepSeek still costs **orders of magnitude less** (~100–300×, estimate unchanged from the Oct 25 cycle). So for *convergent* tasks (bugs you can reproduce, code you can test), cheap-model retries beat premium every time.
- **Premium is worth it when:** failure is expensive (production deploy, security, data migration), the task is **non-convergent** (one-shot long-horizon planning, ambiguous architecture), or cheap models demonstrably loop. **MiniMax M4 is the premium value driver** (AA 47, ~951/mo); **Argon (AA 51, ~209/mo, 55-day)** is the non-client quality ceiling; **K3.1 Pro** is the privacy-safe 1M-ctx / Max-effort escalation.
- **The rational portfolio (Dec 6):** ~50% DeepSeek V4.1 Flash (+free twin/bulk: DS Free + Hy4 Flash Free) + ~15% MiniMax M4 (premium quality) + ~10% Hy4 flash / MiMo-Flash (cheap volume) + ~8% Haiku 5.5 (explore/subagents) + ~8% Argon (planning/agentic, 55-day — contract-check) + ~5% K3.1 Pro (AA 47, 1M ctx / Max effort, privacy-safe) + ~2% Step 5 / MiMo-Pro + ~1% Qwen4 Max / Qwen3.8 Max (visual) + <1% Opus-class + GLM-5.3 bulk overflow (20×).

---

## 5. Value vs the outside world (Go vs BYOK)

- **The multiplier is the core Go deal:** $10 buys up to **$200 of usage** at list rates (**GLM-5.3, 20×**), **$100** (DeepSeek V4.1 Flash and Hy4 flash, 10×), **$60** (Kimi K3.1 Pro, MiMo-V2.6-Flash, GLM-5.3-Flash, Muse Spark, Hy4 GA, LongCat-2.5, MiniMax M3 — 6×), **$30** (Qwen3.8 Flash, Hy4 preview — 3×), **$20** (MiniMax M3.1 Flash — 2×), or **$15** (Argon, MiniMax M4, GLM-5.4, Step 5, Qwen4 Max, Qwen3.8 Max, Grok, Kimi K3, Haiku, GPT — 1.5×). Per-model detail in [12](./12-opencode-vs-direct.md).
- **Go vs direct API:** a light user (100M tokens/month at agentic cache mix) might spend $25–30 on DeepSeek’s API, making Go’s $10 superior; very light users (<$10 equivalent) are better off pure BYOK. **Kimi Code/Z.ai/Xiaomi/StepFun** can beat Go for single-model focus — see [13](./13-best-value-coding-plans.md).
- **Revealed preference (telemetry, week to Dec 6):** DeepSeek V4.1 Flash **187T** tokens (#1, +2%), Hy4 flash **19T (#2, −74%)**, seaglass-alpha 5.8T (+291%), Muse Spark 4.1T (−10%), GLM-5.3-Flash 3.6T, MiMo-Flash 3.1T, Beam 2.5T, iceman 2.4T, GLM-5.3 2T, **SubQ 1.4T (new)**. The market has already voted: **cheap near-frontier models win the bulk of agent traffic**; Hy4 flash’s collapse shows what a free→paid move does.
- **Zen overflow** is the flexible pressure valve: keep **Extra Usage** enabled so Go gracefully degrades instead of blocking. Zen also carries the free DS/Hy4 twins.
- **Go Plus verdict:** worth it if your usage concentrates on the $15-tier rations (4×: Argon, M4, GLM-5.4, Step 5), K3.1 Pro ($60→$120, 2×), M3.1 Flash ($20→$80, 4×), Qwen3.8 Flash (3×), or GLM-5.3 overflow (2× → $400); poor for DeepSeek V4.1 Flash / MiMo / Muse (2×). **Go Teams ($20/member/mo)** gives every member their own limits, adds **+$5/mo on every model cap** (GLM-5.3 $200→$205, DeepSeek $100→$105, K3.1 Pro $60→$65), and starts with **Extra Usage ON**. For DeepSeek-heavy users, **Go + Zen balance > Go Plus**.

---

## 6. The single most important value conclusion

> **The ceiling and the value story changed again — and they changed together.**
>
> **Gemini 4 Argon (AA 51)** is still the intelligence ceiling on Go (709 pts/$) — but the 50% promo ended, list price returned, and the cap reset to **$15 → ~209 req/mo**, with **55-day retention (worst on the roster)**. It is a non-client luxury lane, not the default. The new premium value is **MiniMax M4 (AA 47, ~951 req/mo, 2,981 pts/$, 0-day)**, with **Kimi K3.1 Pro (AA 47, ~739/mo, 579 pts/$, $60 cap, 0-day)** as the max-effort/1M-ctx specialist. The **cheap tier changed shape**: **Step 5 was re-released and re-scored 40**, so it left the 27–29 band; M3.1 Flash 29, Qwen3.8 Flash / GLM-5.3-Flash / GPT 6 Luna 28, MiMo-Flash 27 — pick those on capacity/price/speed/privacy. **Haiku 5.5 (AA 37)** remains the best cheap lab model and subagent pick (10,620 pts/$ at ≤100K). The value podium is **Muse Spark 1.3 (40,430 pts/$ ⚠ trains) · Hy4 flash (21,908) · MiMo-V2.6-Flash (21,074) · DeepSeek V4.1 Flash (14,522, 45,382 req/mo, 10×)**. **GLM-5.3: $200 cap → 3,155 req/mo, 20× — a bulk AA-32 lane. DS is AA 32.**
>
> The winning strategy is **portfolio routing v6**: bulk on **DeepSeek V4.1 Flash + its free twins (DS Free + Hy4 Flash Free)**, premium quality on **MiniMax M4**, cheap volume on **Hy4 flash / M3.1 Flash**, explore/subagents on **MiMo-V2.6-Flash / Haiku 5.5 (37)**, planning and non-convergent work on **Argon (55-day — non-client only)**, the 1M-context/Max-effort 5% on **K3.1 Pro (privacy-safe)**, bulk overflow on **GLM-5.3 (20×)**, visual QA on **Qwen3.8 Max / Qwen4 Max**, and keep the $15 rations for tasks where their specific strengths matter. Escalate outside Go only for must-not-fail work.

---



**Next:** [06 — Free Models & Privacy](./06-free-models-and-privacy.md) · [07 — Recommended Config](./07-recommended-config.md)
