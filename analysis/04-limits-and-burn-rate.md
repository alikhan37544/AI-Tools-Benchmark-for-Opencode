# 04 — Limits, Requests & Realistic Continuous Programming

> **Snapshot: October 1, 2026; refreshed through December 6, 2026 (AA v5.0.2 + provider-side measured usage).** Usage history remains **Sep 15–Oct 1** (from the primary machine’s v1 DB) as the frozen calibration (§1); **§0** adds **provider-side measured usage (Dec 6 pull, Go account + all machines, window Nov 6–Dec 6)** — the primary basis for capacity math. Caps and prices re-verified **Dec 6**. No session content or client data is used — only aggregate token counts.
>
> 🆕 **Dec 6 — the new stuff (current):** new **§0** with the Dec 6 provider-side re-pull (**38,541 requests/30d, $81.34 list, DeepSeek $0.002204/req pinned at 35.2% peak; fleet triple 3,272/816/212,380**) and the **new period Nov 24→Dec 24 (meter month 13.0%, $7.81/$60; MTD 5,041/$12.71; single account)**. Capacity tables recomputed on the new triple (heavy columns stay labeled history). **Kimi K3.1 Pro ~739 req/mo measured** at the new **$60 cap** (frozen write); **MiniMax M4 ~951/mo** at $15; **Argon ~209/mo** after the promo ended; **Step 5 re-released AA 40 (~562/mo)**; **GLM-5.4 ~237/mo**. Meter-bug **anomalyco/opencode#43032 CLOSED not-planned**. DeepSeek ZDR through **Dec 31**. Free floor: **DS Free + Hy4 Flash Free** (ZDR); SubQ no-training but retained; Beam Contributor and Iceman train.
>
> 🆕 **Nov 27 — history (superseded Dec 6):** the Nov 27 pull was **38,901 requests/30d, $78.31 list, DeepSeek $0.002144/req at 33.2% peak; fleet triple 3,250/800/207,357**; meter 3.62% ($2.17/$60), MTD 1,096/$3.54. K3.1 Pro was ~188 req/mo at the $15 hold; Argon 851 at the $30 promo cap; M3.1 Flash 4,905.
> 🆕 **Nov 18 — history (superseded Nov 27):** new **§0** with the Nov 18 provider-side re-pull (**35,013 requests/30d, $73.41 list, DeepSeek $0.00210/req at a 28.7% peak share**) and the **meter at 84.0% ($50.38/$60, resets Nov 24)** — the $60-vs-$100 discrepancy stands as closed-unresolved history (anomalyco/opencode#43032 CLOSED not-planned). Capacity tables now carry **both profiles**: **measured (3,457/799/198,806 — realistic fleet average, subagent traffic included)** and **heavy (7.8k/1.1k/146k — conservative)**. DeepSeek V4.1 Flash's cap is **$100** (5h $20 / week $50; **10×** face value; **47,619 req/mo measured / 32,258 heavy**). **GLM-5.3 caps raised ~13×: Go $15→$200, Plus $120→$400, Teams $20→$205** (console est 198→**2,640**/5h) — it is now a bulk AA-32 lane (**3,331 req/mo measured / 3,720 heavy, 20×**), not a ration. **Argon retention corrected to 55-day** (was 0-day — every ZDR claim in this file is updated). **MiniMax M3.1 Flash Free deprecated Nov 17** — free twins are two again (DS + GLM). **Go Teams** = $20/member/mo (**2-member minimum — $40/mo**; second seat free for the next member) with +$5 on every model cap; Extra Usage on by default. DeepSeek ZDR is renewed monthly (**through Nov 30, 2026** — now Dec 31, see Nov 27).
> 🆕 **Nov 17 — the new stuff (history):** new **§0** with provider-side measured usage (**24,160 requests/30d, $46.44 list, DeepSeek $0.00190/req at a 28% peak share — lower than the frozen 40% assumption**) and the **meter discrepancy callout** (console $60 vs docs $100 — plan on $100; anomalyco/opencode#43032, now CLOSED not-planned). Capacity tables now carry **both profiles**: **measured (3,477/768/166k — realistic fleet average, subagent traffic included)** and **heavy (7.8k/1.1k/146k — conservative)**. DeepSeek V4.1 Flash's cap is **$100** (5h $20 / week $50; **10×** face value; **52,632 req/mo measured / 32,258 heavy**). New pricing findings: **MiniMax M3 >512K tier**, **Qwen3.7 Plus >256K tier**, **Haiku >100K tier**, Grok/GPT long-context tiers, and **Hy4 (GA) ≠ Hy4 preview — separate SKUs**. **Go Teams** = $20/member/mo (**2-member minimum — $40/mo**; second seat free for the next member) with +$5 on every model cap; Extra Usage on by default. DeepSeek ZDR is renewed monthly (**through Nov 30, 2026** — now Dec 31, see Nov 27).
> 🆕 **Oct 25 — the new stuff:** (heavy-mix figures) **K3.1 Pro gives ~269 heavy requests/month** (5h: 54, week: 134). **M3.1 Flash gives ~4,975/month** (5h: 995, week: 2,488). **Argon gives ~728/month** at the 50%-off $30 cap. **Step 5 is back to ~591/month** at $15. The fresh v2 DB (Oct 25) confirmed the frozen profile within ~5%.

---

## 0. Provider-side measured usage (Dec 6 re-pull — Go account, all machines, window Nov 6–Dec 6; current basis)

This is the realistic fleet picture straight from the provider's console API (undocumented but verified working with a Go API key), across **the Go account and every machine, window Nov 6–Dec 6** — not one box's local DB. It is the **primary basis** for value/capacity math in [05](./05-intelligence-per-dollar.md); the frozen heavy profile in §1 stays as the conservative secondary column (labeled history).

**Accounts:** `alikhan37544` (Go sub, **period Nov 24–Dec 24**, UPI/INR, **Extra Usage OFF**) — **single active account** (`frisky.business.now` access ended Oct 31 — history only).

**30-day usage (combined) — Dec 6 pull (window Nov 6–Dec 6): 38,541 requests / $81.34 list.** Breakdown: DeepSeek 35,884 req / $79.07; Muse Spark 1.3 2,596 / $2.26; GPT-6 Luna 61 / $0.0043. DeepSeek measured **$0.002204/req pinned (35.2% peak blend)**. Fleet triple: **3,272 input / 816 output+reasoning / 212,380 cache-read per req** (write 5,000/req except Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — both labeled frozen). $/req = (3272·pi + 816·po + 212380·pcr + write·pcw)/1e6; req/mo = cap/$/req. **Nov 27 pull (38,901 req / $78.31; triple 3,250/800/207,357; DS $0.002144 at 33.2% peak) is history — superseded.**

**Measured fleet profile (per request):** **3,272 input / 816 output+reasoning / 212,380 cache-read** (cache-write 5k/req only where billed; **Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 — labeled frozen**). It **includes subagent traffic**, so it is the realistic fleet average. Against it, the **frozen heavy profile** (§1, labeled history): 7,800 / 1,100 / 146,000 → DeepSeek $0.0031/req. DeepSeek's measured **peak share ≈ 35.2%** — the freeze assumed **40%**; DS measured **$0.002204/req pinned**.

**Peak-heavy watch:** keep daily blends separate — a peak-heavy partial day bills ≈2× the fleet average (Nov 17 = 9,320 req / $18.70; Nov 18 partial = 2,700 req / $10.73 — history). Do NOT blend a peak-heavy partial into one rate.

**Current Go period (Nov 24 – Dec 24, `alikhan37544`), MTD:** **5,041 requests, $12.71 list value** (all models). Busiest days: Nov 27 (1,380 req / $2.72), Dec 1 (1,255 / $3.68), Nov 25 (565 / $1.42).

**Console meter status (Dec 6):** month **13.0%** ($7.81/$60), week **12.6%** ($3.78/$30), 5-hour **0.2%** ($0.02/$12); monthly resets Dec 24.

⚠ **Meter discrepancy — closed unresolved:** the console's monthly meter shows **$60** while the docs list DeepSeek's cap at **$100** (history: $60 → $80 (Oct 8) → $100 (late Oct)). Meter-accuracy issue **anomalyco/opencode#43032 is CLOSED not-planned** — the earlier "flagged" wording is now closed-unresolved history. → **Plan against the docs' caps** and keep a 10% margin; treat meter readings as verbatim telemetry.

**Local supplement (this machine only, not mixed into the totals):** 849 `opencode-go/deepseek-v4.1-flash` requests plus 69 `opencode/deepseek-v4.1-flash-free` requests in the same 30-day window. This box is **~2.4%** of the account's Go requests, which is why the provider-side pull is the primary basis. No non-Go provider traffic appeared in the 30-day local window.

**History (superseded):** Nov 27 pull 38,901 req / $78.31 (DS $0.002144 at 33.2% peak; triple 3,250/800/207,357; MTD 1,096/$3.54; meter month 3.62% $2.17/$60) · Nov 18 pull 35,013 req / $73.41 (DS $0.00210 at 28.7% peak; triple 3,457/799/198,806; MTD 31,752/$65.93; meter month 84.0% $50.38/$60) · Nov 17 pull 24,160 req / $46.44 (DS $0.00190 at 28% peak; MTD 20,405/$37.75).

---

## 1. Your real usage profile (Sep 15 – Oct 1, 2026)

This is the **frozen calibration** — the basis for the "heavy mix" column throughout the repo (7.8k in / 1.1k out / 146k cache, DeepSeek $0.0031/req). It stays frozen as the conservative secondary basis; §0's measured profile is primary.

| Metric | Value |
|---|---|
| Model | `opencode-go/deepseek-v4.1-flash` @ **max** effort |
| Requests (assistant messages) | **12,973** |
| Input tokens | **101.5M** |
| Output + reasoning tokens | **14.21M** |
| Cache-read tokens | **1,893M** (96% of input!) |
| Cache-write tokens | ~1.3M |
| Recorded cost | $29.43 (DB, Zen-style prices) |
| **Cost at Go peak/off-peak pricing** | **≈ $39.05** |
| Average per request | **7.8k input, 1.1k output+reasoning, 146k cache read** |
| Average cost per request (Go blend) | **$0.0031** (0.31¢) |
| Sessions | 232 (≈ 56 requests/session) |
| Days active | 16 (avg 811 req/day) |

### Oct 25 sanity check (fresh v2 DB, all-time)

The second machine’s v2 DB now has enough history to check the frozen profile:

| Model | Assistant msgs | Avg in / out+reasoning / cache | Avg $/msg |
|---|---|---|---|
| `deepseek-v4.1-flash` | 1,419 | 8.2k / 1.25k / 153k | $0.00244 |
| `gemini-4-argon-contributor` (old SKU/pricing) | 565 | 10.9k / 0.77k / 134k | $0.0857 |
| `kimi-k3.1-pro` | 96 | — | $0.0383 |
| `muse-spark-1.3-contributor` | 4,966 | — | $0.00079 |
| `gpt-5.6-luna` | 3,850 | — | — |
| `deepseek-v4-flash` (retired) | 3,811 | — | — |
| `deepseek-v4-pro` (retired) | 2,506 | — | — |

The paid DeepSeek lane is **8.2k in / 1.25k out / 153k cache** — within ~5% of the frozen 7.8k/1.1k/146k. The Argon row is the old Contributor SKU at the old $0.0857 pricing; the current Go SKU is `gemini-4-argon` at $2/$10/$0.10 with a $30 cap. **The calibration stays frozen**; the v2 DB is a consistency check, not a new baseline.

### Your peak intensity (measured, not estimated)

| Window | Max observed | Cap on DS V4.1 Flash | Headroom used |
|---|---|---|---|
| Requests per hour | **630** | — | — |
| Requests per 5h | **1,953** | ~5,097 ($16) | **38%** |
| Requests per 24h | **3,146** | — | — |
| Requests per 7d | **7,036** | ~12,742 ($40) | **55%** |
| 16-day spend | **$39.05** | $80/month | **49%** |
| Max rolling 5h spend | **$5.99** | $16 | **37%** |
| Max rolling 7d spend | **$24.77** | $40 | **62%** |
| Max rolling 24h spend | **$8.97** | — | — |

**The key insight:** you barely dent the **5-hour** window (peak 37% of the $16 cap) and the weekly peak sits at **62%** of the $40 cap. At your current pace (~$5–8/day recently) you project to **$45–73/month — under the $80 cap in normal months, binding only in crunch months** (caps at the time of this measurement; DeepSeek's cap has since risen to **$100** — 5h $20 / week $50 — so there is even more headroom now).

---

## 2. Why the vendor's "estimated requests" look so much higher than your reality

The vendor estimates assume a light request (e.g. DeepSeek: 410 input / 71,300 cached / 310 output per request; GLM-5.3-Flash 1,000/55,000/200; K3.1 Pro 1,050/76,500/300; Haiku 1,100/55,000/240; MiMo-Flash 830/71,500/295; Muse 620/71,400/300; Qwen4 Max 420/66,000/200). You run far heavier — **3,272 input / 212,380 cached / 816 output (measured fleet mix, Nov 27)** or 7.8k / 146k / 1.1k (frozen heavy mix, labeled history). The multiplier:

### The estimate-table multiplier update (Nov 27 — Console values, now stale: console still shows 32)

**Source: Console Go page estimates (per 5h); week/month derived ×2.5/×5.** The docs no longer publish the tables — they defer to the Console (console/go#pricing, console/go#limits) as of Nov 17.

| Model | Console est. req/month (derived ×5) | **Measured req/mo** | Heavy req/mo | Ratio (console ÷ measured) |
|---|---|---|---|---|
| DeepSeek V4.1 Flash 1017 | 216,500 | **45,382** | 32,258 | 4.6× |
| **GLM-5.3** | 13,200 (derived) | **3,155** | 3,723 | 4.2× |
| GLM-5.3-Flash | 31,600 | **8,253** | 9,836 | 3.8× |
| MiMo-V2.6-Flash | 150,400 | **46,830** | 33,171 | 3.2× |
| MiMo-V2.6-Pro | 16,300 | **5,167** | 3,074 | 3.2× |
| Muse Spark 1.3 | 226,500 | **65,562** | 46,440 | 3.5× |
| GPT 6 Luna | 21,150 | **4,594** | 4,693 | 4.6× |
| Claude Haiku 5.5 (≤100K) | 19,250 | **4,305** | 4,392 | 4.5× |
| **Gemini 4 Argon** | 2,830 | **209** | 182 | 13.5× |
| **Kimi K3.1 Pro** | 735 | **739** | 752 | 1.0× |
| **MiniMax M4** | 3,950 | **951** | 885 | 4.2× |
| **GLM-5.4** | 990 | **237** | 279 | 4.2× |
| **Hy4 flash** | 303,500 | **91,285** | 77,334 | 3.3× |
| **MiniMax M3.1 Flash** | 19,400 | **4,801** | 4,975 | 4.0× |
| **Step 5** | 2,130 | **562** | 591 | 3.8× |
| **Qwen4 Max** | 2,315 | **443** | 406 | 5.2× |
| **Hy4 (GA)** | 13,550 | **4,383** | 3,899 | 3.1× |
| Kimi K3 | 490 | **149** | 152 | 3.3× |
| Grok 4.7 | 845 | **128** | 158 | 6.6× |
| MiniMax M3 | 16,050 | **4,081** | 4,831 | 3.9× |
| LongCat-2.0 (removed Nov 22) | 57,000 | **18,873** | 13,228 | 3.0× |

So yes — for heavy agentic users, take the vendor's request counts and divide by **2–5×** (measured basis) or **3–7×** (heavy basis). Console Go-page estimates (per 5h; week/month = derived ×2.5/×5): DS 43,300/108,250/216,500 · GLM-5.3-Flash 6,320/15,800/31,600 · GLM-5.3 **2,640/6,600/13,200** (week/month derived) · K3.1 Pro 147/368/735 · Haiku 3,850/9,625/19,250 · Argon 566/1,415/2,830 (week/month derived) · M3.1 Flash 3,880/9,700/19,400 · Qwen4 Max 463/1,158/2,315 · Hy4 2,710/6,775/13,550 · Hy4 preview 1,350/3,375/6,750. *(The docs' own tables are gone — they defer to the Console: console/go#pricing, console/go#limits, as of Nov 17; all console estimates unchanged overnight Nov 18 except GLM-5.3's 198→2,640 cap-driven jump; console count (32) is stale Nov 27 — API 31 / docs 30.)*

---

## 3. The definitive capacity table (both profiles — measured & heavy)

Cost per request is shown on the **heavy mix** (7.8k in / 1.1k out+reasoning / 146k cache; DeepSeek at the old ~40% peak blend → $0.0031/req) — the conservative column, labeled history. The **Req/mo (measured)** column is the realistic fleet average from §0 (3,272/816/212,380, subagent traffic included; DeepSeek **$0.002204/req pinned at the 35.2% peak blend**) and is the primary basis in [05](./05-intelligence-per-dollar.md). **Req/5h / Req/week / Sessions / Continuous are heavy-mix numbers** (sub-limits: 5h = 20% of monthly, weekly = 50%). “Sessions” assumes 50 requests per typical session. **Bold** = can sustain your current pace.

| Model | $/req (heavy) | Req/5h | Req/week | Req/mo (heavy) | **Req/mo (measured)** | Sessions/mo | Continuous hours¹ | Sustains your pace? |
|---|---|---|---|---|---|---|---|---|
| **DeepSeek V4.1 Flash Free** | $0 | ∞ | ∞ | **∞** | **∞** | ∞ | ∞ | ✅ (zero-retention) |
| **Hy4 Flash Free** (Zen) | $0 | ∞ | ∞ | **∞** | **∞** | ∞ | ∞ | ✅ (zero-retention) |
| **SubQ Savant 1.4 Free** (no training, retained) | $0 | ∞ | ∞ | **∞** | **∞** | ∞ | ∞ | ✅ (4M ctx; not ZDR) |
| Beam Contributor (trains) | $0 | ∞ | ∞ | **∞** | **∞** | ∞ | ∞ | ⚠ (trains) |
| Iceman Contributor Free (trains) | $0 | ∞ | ∞ | **∞** | **∞** | ∞ | ∞ | ⚠ (trains) |
| **DeepSeek V4.1 Flash** | $0.0031 | 6,521 | 16,304 | **32,607** | **45,382** | 652.1 | ~2 min | ✅ |
| Hy4 flash (paid Nov 30) | $0.0013 | 15,467 | 38,667 | **77,334** | **91,285** | 1546.7 | ~2 min | ✅ |
| MiMo-V2.6-Flash | $0.0018 | 6,634 | 16,586 | **33,171** | **46,830** | 663.4 | ~1 min | ✅ |
| **Muse Spark 1.3 Contrib** | $0.0013 | 9,288 | 23,220 | **46,440** | **65,562** | 928.8 | ~1 min | ✅ |
| GLM-5.3-Flash | $0.0061 | 1,967 | 4,918 | **9,836** | **8,253** | 196.7 | ~1 min | ❌ |
| Hy3 | $0.0068 | 1,754 | 4,386 | **8,772** | **7,173** | 175.4 | ~1 min | ❌ |
| Qwen3.8 Flash | $0.0050 | 1,195 | 2,986 | **5,973** | **5,690** | 119.5 | ~1 min | ❌ |
| **MiniMax M3.1 Flash** | $0.0040 | 995 | 2,487 | **4,975** | **4,801** | 99.5 | ~0 min | ❌ (cheap volume lane) |
| **MiniMax M4** | $0.0169 | 177 | 442 | **885** | **951** | 17.7 | ~0 min | ✅ (premium value) |
| MiniMax M3 | $0.0124 | 966 | 2,416 | **4,831** | **4,081** | 96.6 | ~1 min | ❌ |
| Claude Haiku 5.5 (≤100K)² | $0.0034 | 878 | 2,196 | **4,392** | **4,305** | 87.8 | ~0 min | ❌ |
| GPT 6 Luna | $0.0032 | 939 | 2,346 | **4,693** | **4,594** | 93.9 | ~0 min | ❌ |
| Hy4 (GA) | $0.0154 | 780 | 1,950 | **3,899** | **4,383** | 78.0 | ~1 min | ❌ |
| **MiMo-V2.6-Pro** | $0.0049 | 615 | 1,537 | **3,074** | **5,167** | 61.5 | ~0 min | ❌ |
| GPT 5.6 Luna | $0.0070 | 426 | 1,064 | **2,128** | **2,103** | 42.6 | ~0 min | ❌ |
| Hy4 preview | $0.0154 | 390 | 975 | **1,950** | **2,191** | 39.0 | ~1 min | ❌ |
| **Gemini 4 Argon** | $0.0824 | 36 | 91 | **182** | **209** | 3.6 | ~0 min | ❌ (quality ceiling) |
| **Step 5** | $0.0254 | 118 | 296 | **591** | **562** | 11.8 | ~0 min | ❌ (re-released AA 40) |
| **GLM-5.3** | $0.0537 | 745 | 1,862 | **3,723** | **3,155** | 74.5 | ~4 min | ✅ (bulk lane) |
| **Kimi K3.1 Pro** | $0.0798 | 150 | 376 | **752** | **739** | 15.0 | ~1 min | ❌ (739/mo, specialist) |
| Qwen3.8 Max | $0.0586 | 51 | 128 | **256** | **232** | 5.1 | ~0 min | ❌ |
| Qwen4 Max | $0.0369 | 81 | 203 | **406** | **443** | 8.1 | ~0 min | ❌ |
| GLM-5.4 | $0.0538 | 56 | 140 | **279** | **237** | 5.6 | ~0 min | ❌ |
| Kimi K3 | $0.0987 | 30 | 76 | **152** | **149** | 3.0 | ~0 min | ❌ |
| Grok 4.7 | $0.0949 | 32 | 79 | **158** | **128** | 3.2 | ~0 min | ❌ |

¹ *Continuous hours at your maximum observed burst rate (630 req/h) before the 5h rolling cap bites. “∞” means even at max burst you can’t fill the 5h cap.*

² **Haiku 100K-tier footnote:** the ≤100K row assumes a prompt of **≤100K tokens**. The measured mix (170k prompt) and the frozen heavy mix are both above that boundary, so Haiku is billed at the **>100K tier** — $0.50 input / $2.50 output / $0.05 cache read per 1M: **$0.01712/req measured → 876 req/mo** (heavy: ~$0.014 → 1,075 req/mo, 5h ~215, week ~538). Keep Haiku on explore/subagent contexts under 100K; above that, DeepSeek V4.1 Flash or MiMo-V2.6-Flash is cheaper and stronger.

³ Derived: Hy4 preview's $30 cap ÷ $0.01342/req (measured) → 2,235 req/mo. ⁴ Qwen4 Max's heavy $/req is derived from the heavy token mix at $1.50/$4.50/$0.075 (excludes cache-write, like all heavy figures); measured $/req is $0.03340.

**Read it like this:** at your observed intensity, one heavy agent task ≈ 50–150 requests. So (measured-profile capacity):
- **Kimi K3.1 Pro** gives you **~5–15 substantial tasks/month** (739 req/mo measured, 752 heavy) — AA 47, 1M ctx, Max effort, 0-day.
- **Argon** gives **~1–4 heavy tasks/month** (209) — still the AA 51 ceiling, but the promo ended and it is now a luxury lane.
- **MiniMax M4** gives **~6–19 tasks/month** (951) — AA 47, the premium value pick.
- **Step 5** gives **~4–11 tasks/month** (562) — re-released AA 40.
- **M3.1 Flash** gives **~32–96 tasks/month** (4,801) — the cheap paid volume lane.
- **GLM-5.3** gives **~21–63 tasks/month** (3,155) — a bulk AA-32 lane since the $200 cap, not a ration.
- **DeepSeek V4.1 Flash** gives **~310–930 tasks/month** (45,382 requests).
- The **free floor is effectively unlimited** (DeepSeek Free + Hy4 Flash Free, zero-retention; SubQ no-training but retained; Beam/Iceman now train).

---

## 4. “How long can I keep programming continuously?”

### On DeepSeek V4.1 Flash (your current model, max effort)

- **5-hour window:** your peak 5h used 1,953 requests ≈ $5.99 = **30% of the $20 cap**. You could roughly **triple** your highest observed intensity before throttling. At your max burst rate (630 req/h) you’d need **~15 hours** of unbroken maximum-intensity agent work to fill a 5h window — and because it’s a rolling window, normal work never gets walled.
- **Daily:** you peaked at 3,146 requests/24h ($8.97). Typical heavy day is 2,500–3,000. (Nov 17 set the #1 day: 9,320 req / $18.70 — history, see §0; Nov 26 peak-heavy watch applies.)
- **Weekly:** your heaviest 7 days cost **$24.77 of $50 (50%)**. A crunch week can still throttle by the weekend, but normal weeks clear it.
- **Monthly:** 16 days cost $39.05 (49% of the then-current $80 cap). At the recent pace you land **under the $100 cap in normal months, binding only in crunch months** (§0: new period Nov 24–Dec 24, MTD 1,096/$3.54, meter month 3.62% — resets Dec 24).
- **Verdict:** you can program **continuously, all day, at your current pace, effectively all month.** Keep the weekly meter in view during crunch weeks; otherwise use off-peak, shift volume to the cheapest high-coverage lanes, or Zen overflow.

### Shift-to-off-peak cheat code (DeepSeek only)

DeepSeek peak = 01:00–04:00 and 06:00–10:00 UTC Mon–Fri. For IST that’s ~06:30–09:30 and ~11:30–15:30 local. **Evenings, nights and all weekend are 50% off.** Your logs show a lot of activity in 06:00–10:00 UTC (peak) — shifting those same requests to after ~15:30 IST **roughly doubles** your effective monthly capacity (the measured mix is pinned at a 35.2% peak share — $0.002204/req → 45,382 req/mo; pure off-peak would bill less still).

### On the premium models (K3.1 Pro, Argon, Step 5, M3.1 Flash)

At your intensity these are **minutes-to-hours-per-5h, tasks-per-week** models (measured-profile capacity):
- **Kimi K3.1 Pro:** **~739/month** measured at the $60 cap (5h ≈148, week ≈370; heavy: 752).
- **Gemini 4 Argon:** **~209/month** measured (5h ≈42, week ≈105; heavy: 182) — the AA 51 ceiling, now a low-capacity luxury lane.
- **Step 5:** **~562/month** measured (5h ≈112, week ≈281; heavy: 591) — re-released AA 40.
- **MiniMax M4:** **~951/month** measured (5h ≈190, week ≈476; heavy: 885) — the premium value pick at AA 47.
- **MiniMax M3.1 Flash:** **~4,801/month** measured (5h ≈960, week ≈2,400; heavy: 4,975) — the cheap paid volume lane.

**Plan to use the $15 rations (K3.1 Pro, Qwen3.8 Max, Grok, Step 5) for 1–4 elevated tasks per week**, not as drivers — GLM-5.3 graduated to a $200 bulk lane on Nov 18. This matches the community: users who run K3/GLM everywhere burn 73% of their weekly cap in 24 hours.

---

## 5. What Go Plus and Go Teams actually buy

**Go Plus:** $40/mo. Multipliers vs Go are **2×–8×** depending on the model (not a flat 4×):

| Model | Go | Plus | Multiplier |
|---|---|---|---|
| GLM-5.3 | $200 | $400 | **2×** |
| Kimi K3.1 Pro | $15 | $60 | 4× |
| Kimi K3 | $15 | $60 | 4× |
| Grok 4.7 | $15 | $60 | 4× |
| Qwen3.8 Max | $15 | $60 | 4× |
| Qwen4 Max | $15 | $60 | 4× |
| MiMo-V2.6-Pro | $15 | $60 | 4× |
| **Gemini 4 Argon** | $30 | $120 | **4×** |
| **Hy4 preview** | $30 | $120 | **4×** |
| **MiniMax M3.1 Flash** | $20 | $80 | **4×** |
| GPT 6 / 5.6 Luna | $15 | $60 | 4× |
| Claude Haiku 5.5 | $15 | $60 | 4× |
| Step 5 (AA 40) | $15 | $60 | 4× |
| LongCat-2.5 paid / Hy3 / Hy4 (GA) | $60 | $240 | 4× |
| MiniMax M3 / K2.7 / Qwen3.7 | $60 | $180 | 3× |
| **GLM-5.3-Flash** | $60 | $180 | 3× |
| **Qwen3.8 Flash** | $30 | $90 | 3× |
| **DeepSeek V4.1 Flash** | **$100** | **$200** | **2×** |
| **MiMo-V2.6-Flash / Muse Spark** | $60 | $120 | **2×** |
| Free models (DS Free / Hy4 Flash Free / SubQ) | Free | Free | — |

**Go Teams — $20/member/mo, 2-member minimum ($40/month):** the second seat covers the next member who joins at no extra charge; after that, mid-period joiners pay $20. Every member gets **their own allowance** (shared across models, normalized per model), every model cap gets **+$5/mo** (DeepSeek $100→$105, K3.1 Pro $15→$20, GLM-5.3 $200→$205, Argon $30→$35, M3.1 Flash $20→$25), and **Extra Usage is ON by default** (falls back to Zen PAYG balance past limits instead of blocking). Sub-limits everywhere: 5h = 20% of monthly, weekly = 50% — of the one shared allowance, per member (see §0 / [01](./01-go-roster-and-limits.md) §2 for the per-model normalization).

**Long-context price tiers (new findings — same cap, doubled/tripled token prices above the threshold):**

| Model | Tier | Input / Output / Cache-read (/ Cache-write) |
|---|---|---|
| MiniMax M3 | ≤512K → **>512K** | $0.30/$1.20/$0.06 → **$0.60/$2.40/$0.12** |
| Qwen3.7 Plus | ≤256K → **>256K** | $0.40/$1.60/$0.04/$0.50 → **$1.20/$4.80/$0.12/$1.50** |
| Claude Haiku 5.5 | ≤100K → **>100K** | $0.10/$0.50/$0.01/$0.125 → **$0.50/$2.50/$0.05/$0.625** |
| Grok 4.7 | ≤200K → **>200K** | $2/$6/$0.50 → **$4/$12/$1** |
| GPT 6 Luna | ≤272K → **>272K** | $0.10/$0.50/$0.01/$0.125 → **$0.20/$0.75/$0.02/$0.25** |
| GPT 5.6 Luna | ≤272K → **>272K** | $0.20/$1.20/$0.02/$0.25 → **$0.40/$1.80/$0.04/$0.50** |

Also new: **Hy4 (GA) ($60/$240/$65) ≠ Hy4 preview ($30/$120/$35)** — separate SKUs at identical token prices; and **Gemini 4 Argon is 50%-off ($2/$10/$0.10) through Nov 30** (list returns to $4/$20/$0.20 — use-or-lose; Dec-1 time-bomb).

**So:** Go Plus is **great if you live on the $15-tier rations (+4×)** — and it also quadruples Argon's cap to $120, Hy4 preview's to $120 and M3.1 Flash's to $80. GLM-5.3 is now only 2× ($200→$400) since its Go cap went to $200. It is **poor value if your daily driver is DeepSeek V4.1 Flash, MiMo-V2.6-Flash, Muse Spark or GLM-5.3 (only 2×)**. For a DeepSeek-heavy workflow, **Go + $30 of Zen overflow** gives more total capacity with full flexibility for the same $40. Community verdict on Plus was mixed (“4× price for 3× limits”).

---

## 6. Community burn-rate reality check

- *“Hit 73% weekly limit in 24 hours”* — Kimi K3, r/opencode, Aug 30, 2026. Top reply: *“OC go is worthless for the expensive models, only worth it for MiMo, possibly a bit of deepseek.”*
- *“You only get $15 total per month [K3]; the 5 hr limit is $12 which is actually $3 in Kimi usage.”* — r/opencode, Aug 4, 2026.
- *“I hit the 5 hour usage today — using DS flash for gods sake.”* — r/opencode.
- *“It’s limited usage for Kimi 3, GLM, and Qwen Max, but for the rest… a billion+ tokens.”* — happy light user, r/opencodeCLI.
- Measured light user: 109M tokens ≈ “$19.13” over 3 weeks; *“$10 of quota ≈ 35M GLM-5 tokens or 115M MiniMax M2.7 tokens.”*
- Research on agent cost: **~4.17M tokens / ~$1.86 per SWE-bench task** across models (arXiv 2604.22750); Kimi K3’s max vs low thinking effort raises cost **3.6–6.5×** (arXiv 2608.25399). Reasoning effort is the single biggest cost lever you control.

Sources: [r/opencode](https://www.reddit.com/r/opencode/comments/1w2muhx/), [r/opencodeCLI](https://www.reddit.com/r/opencodeCLI/comments/1vbkpk6/), [Patshead](https://blog.patshead.com/2026/03/opencode-go-coding-plan-from-a-light-users-perspective.html), [arXiv 2604.22750](https://arxiv.org/pdf/2604.22750), [arXiv 2608.25399](https://arxiv.org/html/2608.25399).

---

## 7. Practical limit-management playbook

1. **Watch the console, not the 5h window.** The weekly and monthly meters are the ones that bind: [opencode.ai/auth](https://opencode.ai/auth) → usage. ⚠ Dec 6: month meter **13.0%** ($7.81/$60, resets Dec 24). The old $60-vs-$100 discrepancy is closed-unresolved history (anomalyco/opencode#43032 CLOSED not-planned). Plan against the docs' caps and keep a 10% margin.
2. **Route by role** (see `03-task-playbook.md`): high-volume routine work on DeepSeek V4.1 Flash / M3.1 Flash / MiMo-V2.6-Flash / the free twins; premium models only for planning, hard debugging, design review, and visual verification.
3. **Lower default reasoning effort for bulk work.** Max effort multiplies cost 3.6–6.5×. Use `max` only for planning/hard tasks; `medium`/`low` for routine edits.
4. **Shift DeepSeek work off-peak** (after ~15:30 IST and weekends) for a free 2×.
5. **Keep free models as your floor.** When premium caps run out, **DeepSeek V4.1 Flash Free and Hy4 Flash Free** — both zero-retention — keep you working. **SubQ Savant 1.4 Free** adds a 4M context but is retained/reviewed, not ZDR. **Beam Contributor and Iceman now train**; GLM-5.3-Flash Free and HungerG Free are gone; LongCat is paid. **Flint 40B Free / Iceman Contributor Free / MiMo free train on data** — non-sensitive only. **Tidepool / Seaglass / Iceman-Free carry training warnings.**
6. **Use the workhorse value lanes.** DeepSeek V4.1 Flash (45,382 req/mo measured), Hy4 flash (91,285), MiMo-V2.6-Flash (46,830) and GLM-5.3 (3,155 — the bulk AA-32 lane) are the volume lanes; **MiniMax M4** (951/mo, AA 47) is the premium value lane; **M3.1 Flash** (4,801/mo) is the cheap paid volume lane. Full pts/$ in [05](./05-intelligence-per-dollar.md).
7. **When you need headroom:** options in order of cost — (a) off-peak shift, (b) the free twins (real capability, $0), (c) shift volume to the highest solo-coverage lanes (DeepSeek / MiMo-Flash / GLM-5.3 / M3.1 Flash — one shared allowance, normalized per model, so these consume the least of it per request), (d) add Zen balance overflow (DeepSeek at Zen rates; Argon 50% off through Nov 30 — use-or-lose), (e) Go Plus (best if you use the $15-tier rations or Argon; worst if you use DeepSeek/MiMo/Muse/GLM-5.3), (f) frontier models via GitHub Copilot or Zen for the 5% hardest work.
8. **Remember free session-title/small-model calls** also consume tiny amounts on cheap models; nothing to optimize there.

---

**Next:** [05 — Intelligence per Dollar](./05-intelligence-per-dollar.md)
