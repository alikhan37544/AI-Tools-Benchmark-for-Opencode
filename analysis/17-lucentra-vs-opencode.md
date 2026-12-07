# 17 — LucentraCode vs OpenCode Go: the $10 switch, stress-tested

> **Snapshot: December 7, 2026.** Primary sources retrieved the same day: `lucentracode.com/{pricing,models,privacy,terms,usage-policy,refund-policy,security,getting-started,cli-commands,integrations,configuration,supported-models,api-reference,community}`, `platform.lucentracode.com/plans` in **US** and **IN** regions, npm registry (`lucentracode@0.2.10`), the public JS bundle, Product Hunt, HN Algolia, PullPush/Reddit, GitHub, and MCA aggregators. Go figures use the **Dec 6 measured profile**: 38,541 requests/30d; **3,272 input / 816 output+reasoning / 212,380 cache-read** per request; DeepSeek pinned at **$0.002204/req**. AA scores are v5.0.2 unless marked. ₹ at **₹88/$** (assumption for the rupee columns).

## 1. The finding that decides the switch

**Lucentra's marketing page and its live platform checkout do not agree on what $10 buys.** The marketing `/pricing` table says Observer includes **$3,000 of DeepSeek V4.1 Flash and GLM-5.3 Flash**. The live `platform.lucentracode.com/plans` Observer card says **~$40 of GLM-5.3 Flash** and **“Varies” for DeepSeek**. That is a **75× gap on the same plan, same day**.

| Observer $10 | Marketing `/pricing` | Live platform US | Live platform IN |
|---|---:|---:|---:|
| GLM-5.3 Flash | **$3,000** | **~$40** | **~$80 / week** |
| DeepSeek V4.1 Flash | **$3,000** | **“Varies”** | **~$80 / week** |
| Kimi K3 | **$3,000** | **~$40** | **~$80 / week** |
| GLM-5.3 | ~$200 | ~$40 | ~$40 / week |
| GPT 6 Luna | ~$200 | ~$35 | ~$40 / week |
| Claude Opus 5.5 | ~$35 | ~$10 | ~$7 / week |
| Kimi K3.1 Pro | $200 | $200 | $50 / week |
| MiniMax M3.1 Flash | $300 | $300 | $60 / week |

Other contradictions:
- **Some Observer cells exceed the $200 pool** (Terra $200, K3.1 Pro $200, M3.1 $300), which is impossible if the pool is a hard cap.
- **Kimi K3 goes $3,000 → ~$400** when upgrading Observer → Operator (a 7.5× drop when the price doubles). Confirmed vendor data bug.
- The same platform page says **“$200 credits”** in the header and **~$40** for models in the list — a 5× gap within one card.
- “Unlimited” is claimed for two models on Obsessed, contradicted by `/codex-alternative` (Operator too) and by the homepage (“no plan should be interpreted as unlimited unless explicitly stated”). No fair-use threshold is published.

**The only number that survives both pages is the pool:** **20× the pre-tax price** — $10→$200, $20→$400, $40→$800. Even that has **no published token conversion**; the CLI reports usage as a percentage, not tokens.

## 2. Plans and the India difference

| Plan | INTL price | Pool | India price | India pool | Parallel |
|---|---:|---:|---|---:|---:|
| Observer | $10/mo | $200 | **₹189 / 7 days** + 18% GST | **$40 / week** | 1 |
| Operator | $20/mo | $400 | ₹1,899/mo + 18% GST | $400/mo | 3 |
| Obsessed | $40/mo | $800 | ₹3,799/mo + 18% GST | $800/mo | 6 |

- **India Observer is weekly**, not monthly. At ₹95/$ (the site's own peg), ₹189 + 18% GST ≈ **₹223/week ≈ ₹966/mo ≈ $10.17**. Post-tax the multiple is **~17×**, not 20×.
- Operator/Obsessed are **~27% above the USD ticket** after GST (₹1,899→₹2,241 ≈ $25.5; ₹3,799→₹4,483 ≈ $51).
- **GST copy contradicts itself:** `/pricing` says “Includes 18% GST at checkout”; the platform says “18% GST is applied at checkout” and “prices above exclude 18% GST”.
- **UPI is not documented.** Payment is Razorpay; UPI is likely but unverified. Go is the documented UPI path.
- **Non-refundable**, auto-renew. Cancel immediately if you are only testing the weekly Observer.

## 3. Common models — the four numbers per model

`Pool 1:1` = $200 pool spent at list (the theoretical maximum; the live platform card is lower on most models). `Marketing` = the page you linked. `Platform US/IN` = the live Observer card. Go = explicit cap. All Lucentra figures are **vendor estimates**, not measured.

| Model | AA | Go $10 | Pool 1:1 | Marketing | Platform US | Platform IN |
|---|---:|---:|---:|---:|---:|---:|
| Gemini 4 Argon | 51 | $15 | $200 | ~$120 | “Varies” | ~$24/wk |
| Kimi K3.1 Pro | 47 | $60 | $200 | $200 | $200 | ~$50/wk |
| Claude Haiku 5.5 | 37 | $15 | $200 | ~$35 | “Varies” | ~$7/wk |
| DeepSeek V4.1 Flash | 32 | $100 | $200 | **$3,000** | “Varies” | ~$80/wk |
| GLM-5.3 | 32 | $200 | $200 | ~$200 | ~$40 | ~$40/wk |
| GLM-5.3 Flash | 28 | $60 | $200 | **$3,000** | **~$40** | ~$80/wk |
| MiniMax M3.1 Flash | 29 | $20 | $200 | $300 | $300 | ~$60/wk |
| GPT 6 Luna | 28 | $15 | $200 | ~$200 | ~$35 | ~$40/wk |
| GPT 5.6 Luna | 24 | $15 | $200 | ~$175 | ~$40 | ~$35/wk |
| Kimi K3 | 17 | $15 | $200 | **$3,000 ⚠** | ~$40 | ~$80/wk |

## 4. Capacity and value at $10 — Go vs pool vs marketing

`req/mo = model-equivalent ÷ $/req` on the measured profile. Go = cap ÷ $/req. Pool = $200 ÷ $/req. Marketing = vendor figure ÷ $/req. **These are scenarios, not measurements.** Cost/1k = $10 ÷ req/mo × 1,000. AA/₹1k = AA × 1,000 ÷ (₹/1k).

| Model | Go req/mo | Pool req/mo | Marketing req/mo | Go ₹/1k | Pool ₹/1k | Marketing ₹/1k | Go AA/₹1k | Pool AA/₹1k | Marketing AA/₹1k |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DeepSeek V4.1 Flash | 45,382 | 90,744 | 1,361,162 | ₹19.4 | ₹9.7 | ₹0.65 | 1,650 | 3,300 | 49,500 |
| GLM-5.3 Flash | 8,253 | 27,507 | 412,643 | ₹107 | ₹32 | ₹2.13 | 263 | 875 | 13,150 |
| MiniMax M3.1 Flash | 4,801 | 48,001 | 72,010 | ₹183 | ₹18 | ₹12 | 158 | 1,600 | 2,373 |
| GPT 6 Luna | 4,594 | 61,256 | 61,256 | ₹192 | ₹14 | ₹14 | 146 | 1,900 | 1,949 |
| GPT 5.6 Luna | 2,103 | 28,047 | 24,540 | ₹418 | ₹31 | ₹36 | 57 | 765 | 669 |
| Gemini 4 Argon | 209 | 2,782 | 1,669 | ₹4,217 | ₹316 | ₹527 | 12 | 161 | 97 |
| GLM-5.3 | 3,155 | 3,155 | 3,155 | ₹279 | ₹279 | ₹279 | 115 | 115 | 115 |
| Kimi K3.1 Pro | 739 | 2,463 | 2,463 | ₹1,191 | ₹357 | ₹357 | 39 | 132 | 132 |
| Claude Haiku 5.5 | 861 | 11,481 | 2,009 | ₹1,022 | ₹77 | ₹438 | 36 | 483 | 84 |

**What this says:**
- On the **theoretical pool**, Lucentra is **2× Go on DeepSeek, 3.3× on GLM-5.3 Flash and K3.1 Pro, 10× on M3.1, 13.3× on Argon/Haiku/Luna**, and a tie on GLM-5.3. This is better raw capacity, but nowhere near the marketing 30×–50×.
- On the **marketing claim**, hosted DeepSeek/GLM-Flash are **30×/50×**; K3.1 is only **3.3×** (Go's cap rose to $60); Argon is **8×**; Haiku is **2.3×**; GLM-5.3 is a tie.
- On the **live platform card**, GLM-5.3 Flash is **~$40 vs Go's $60 = 0.67× (Go wins)**, GLM-5.3 is **0.2×**, and DeepSeek is **“Varies”**. The platform case makes Lucentra worse or opaque on the exact models the marketing case promotes.
- **Marketing is sometimes below the pool** (Argon $120, Haiku $35, GPT 5.6 Luna $175). For those models the $3,000 headline is irrelevant; the pool is an upper bound, not a floor.

### Your measured month (38,541 requests)

| Model | Go coverage | Pool coverage | Marketing coverage |
|---|---:|---:|---:|
| DeepSeek V4.1 Flash | **1.18×** | 2.35× | 35.3× |
| GLM-5.3 Flash | 0.21× | 0.71× | 10.7× |
| MiniMax M3.1 Flash | 0.12× | 1.25× | 1.87× |
| Gemini 4 Argon | 0.005× | 0.072× | 0.043× |
| Kimi K3.1 Pro | 0.019× | 0.064× | 0.064× |

**The practical read:** your DeepSeek-heavy month is already covered by Go at **1.18×** (45,382 vs 38,541) with ~15% headroom. The pool doubles that; the marketing claim multiplies it by ~35×. On GLM-5.3 Flash, Go is short, the pool is still short, and only the marketing claim covers. So a switch buys **headroom and frontier access**, not a fix for a current wall.

## 5. Only on LucentraCode — the frontier upside

No Go equivalent at any price. Marketing and platform disagree here too; the table shows both.

| Model | AA | Marketing | Platform US | Platform IN | Face value | AA per $100 |
|---|---:|---:|---:|---:|---:|---:|
| Claude Opus 5.5 | 59 | ~$35 | ~$10 | ~$7/wk | 3.5× | 169 |
| GPT 6 Astra | 57 | $300 | ~$40 | ~$60/wk | 30× | 19 |
| GPT 6.1 SOL | 55 | $300 | “Varies” | ~$60/wk | 30× | 18 |
| GPT-6.1 Terra | 51 | $200 | $200 | ~$50/wk | 20× | 26 |
| GPT 6 SOL | 44 | ~$200 | ~$35 | ~$40/wk | 20× | 22 |
| Claude Opus 5 | n/m | ~$200 | ~$10 | ~$40/wk | 20× | — |
| Claude Opus 4.6 | n/m | ~$200 | ~$40 | ~$40/wk | 20× | — |
| GPT 5.4 | n/m | ~$117 | ~$33 | ~$23/wk | 11.7× | — |
| Gemini 3.8 Flash | n/m | ~$200 | “Varies” | ~$40/wk | 20× | — |
| GPT 5.6 Sol | n/m | “Varies” | ~$25 | “Varies” | — | — |
| DeepSeek V4 Flash | n/m | ~$200 | ~$40 | ~$40/wk | 20× | — |

**Opus 5.5 is the headline:** AA 59, the highest in the roster, but the smallest allowance (3.5× face value; platform says $10, not $35). You are buying the ceiling, not volume. Astra/SOL give 30× face value but a lower AA per dollar.

## 6. Only on OpenCode Go — what you would lose

| Model | AA | Go cap | Req/mo | ₹/1k | AA/₹1k |
|---|---:|---:|---:|---:|---:|
| MiniMax M4 | 47 | $15 | 951 | ₹925 | 51 |
| Qwen4 Max | 43 | $15 | 443 | ₹1,986 | 22 |
| GLM-5.4 | 42 | $15 | 237 | ₹3,713 | 11 |
| Step 5 | 40 | $15 | 562 | ₹1,566 | 26 |
| Muse Spark 1.3 | 37 | $60 | 65,562 | ₹13 | 2,757 (trains) |
| Grok 4.7 | 35 | $15 | 128 | ₹6,875 | 5 |
| Hy4 (GA) | 35 | $60 | 4,383 | ₹201 | 174 |
| Qwen3.8 Max | 34 | $15 | 232 | ₹3,793 | 9 |
| MiMo-V2.6-Pro | 30 | $15 | 5,167 | ₹170 | 176 |
| Qwen3.8 Flash | 28 | $30 | 5,690 | ₹155 | 181 |
| MiMo-V2.6-Flash | 27 | $60 | 46,830 | ₹19 | 1,437 |
| Hy4 flash | 24 | $100 | 91,285 | ₹10 | 2,490 |
| DeepSeek V4 Pro | 23 | $15 | 1,776 | ₹495 | 46 |
| MiniMax M3 | 19 | $60 | 4,081 | ₹216 | 88 |
| Hy3 | n/m | $60 | 7,173 | ₹123 | — |
| Hy4 preview | n/m | $30 | 2,191 | ₹402 | — |
| LongCat-2.5 | n/m | $60 | 18,547 | ₹47 | — |
| Qwen3.7 Plus | n/m | $60 | 4,409 | ₹200 | — |
| Muse Spark 1.2 | n/m | $60 | 65,562 | ₹13 | — (trains) |

The biggest loss is **MiniMax M4** (AA 47, 951 req/mo, 1M ctx, 150 tok/s, ZDR). Qwen4 Max (43), GLM-5.4 (42), Step 5 (40), Grok 4.7, Qwen3.8, MiMo, Hy4 and the free floor are also Go-only. Lucentra has **no free models**.

## 7. Limits and terms

| Term | LucentraCode | OpenCode Go |
|---|---|---|
| Allowance | 20× credit pool; per-model figures marketing, not additive; no token formula | One shared allowance; explicit per-model caps $15–$200 |
| 5-hour | Not published | 20% of monthly, rolling |
| Weekly | Not published (India Observer bills weekly) | 50%, Mon 00:00 UTC |
| Monthly | Pool resets each period; no rollover stated | 100% of shared allowance |
| Overage | No metered overage; upgrade | Extra Usage opt-in → Zen PAYG |
| Concurrency | 1 / 3 / 6 parallel | Not published as a number |
| Models | 21 (10 common + 11 frontier/legacy) | 32, incl. M4, Qwen4, GLM-5.4, Step 5, Grok, MiMo, Hy4, free |
| Ceiling | AA 59 (Opus 5.5) | AA 51 (Argon) |
| Privacy | **May train; no ZDR**; no retention window; no SOC 2/ISO | ZDR lanes + free twins; Argon 55-day |
| Client | Own OpenCode fork; no BYOK/public API | Native OpenCode |
| India | Razorpay; UPI not documented; weekly Observer; +18% GST | UPI; $10 |
| Refunds | Non-refundable; auto-renew | Standard plan terms |
| “Unlimited” | Obsessed DS/GLM-Flash; contradicted; no fair-use | No claim |
| Maturity | Jan 2026; ~353 npm downloads/month; 0 HN/Reddit/PH reviews; no benchmarks/SLA | Established plan, public docs, measured capacity |

## 8. Independent evidence and credibility

- **Zero independent reviews/benchmarks** found as of Dec 7: 0 HN items, 0 Reddit threads, 0 Product Hunt reviews, 0 G2/Trustpilot/Capterra, 0 independent dev.to/Medium posts.
- **Product Hunt:** 9 points, 21 followers. **npm:** ~353 downloads/30d, 2,353 total since Sep 11. **X:** 2 followers. **LinkedIn:** 53 followers.
- **Company (registry aggregators):** Lucentra Labs Pvt Ltd, incorporated **8 Jan 2026**, 3 directors, **₹10,000 paid-up capital**, residential Delhi address. MCA status may conflict across aggregators; verify on the official portal. The logo wall (AWS, Google, Deloitte, Infosys, Rolls-Royce, Sandia…) has no case studies or named customers.
- **“Open source” claim:** npm README says MIT fork of OpenCode; no public source repo (linked repo 404). The fork reports upstream **1.18.29** vs current OpenCode **1.19.6**.
- **Model substitution:** Smart Auto routes server-side; the client trusts `X-Lucen-Routed-Model`; no provider-side attestation. Silent substitution is architecturally and contractually possible.
- **API docs:** `api.lucentracode.com` is NXDOMAIN; `@lucentracode/sdk` is not on npm. No BYOK.
- **Founder “usage” anecdotes** (0.001% of a $20 plan for a website build; 3.1% of a $400 pool for a four-hour session) are implausible and unaudited.

## 9. Verdict

**Do not switch now.** The conservative pool case is **2×–13.3× Go** on the common models at $10 — real, but not the 30×–50× the marketing hosted-model table implies, and not verified. The live platform card contradicts the marketing table by up to **75×** and makes Lucentra worse than Go on GLM-5.3 Flash and opaque on DeepSeek. Add no independent users, a ₹10,000 paid-up company, no ZDR, no source repo, no 5h/weekly limits, no refunds, and server-side routing: the risk is not the $10 ticket, it is moving your workflow.

**Keep OpenCode Go $10.** Your measured month is 38,541 requests; Go's DeepSeek cap covers 45,382 (~1.18×), so you are covered today with ~15% headroom. If you want a disposable test, buy **one India Observer week** (₹189 + GST ≈ ₹223), **cancel auto-renew immediately**, pin a model with `--model`, and measure `lucentracode usage` plus the routed-model header on **non-sensitive** code. Switch only if the meter and the served model reconcile, and you no longer need M4, Qwen, the free floor, ZDR or native OpenCode.

**What would change the verdict:** a published credit→token formula reconciling marketing and platform; a written no-training/ZDR option; a public source repo and status/SLA; independent burn-rate reports; and a trial on your actual workload showing the pool spend matches the model-equivalent figure.

**MiMo:** not a switch candidate. On the measured profile, Go is **6.3× cheaper per Flash request** and **1.5× cheaper per Pro request** than MiMo Lite; only MiMo Max annual + Beijing night beats Go on Pro (~11%), and it still loses ~3.7× on Flash. MiMo's real edges are no 5h/weekly caps and direct 1M-context omni models; its costs are poor latency, cache-blowup risk, no ZDR, and no India region/UPI. Details: `analysis/13`, `analysis/15`.

## 10. Sources and open questions

**Sources:** Lucentra `/pricing`, `/models`, `/privacy` §8, `/terms` §8–12, `/refund-policy`, `/usage-policy`, `/security`, `/getting-started`, `/cli-commands`, `/integrations`, `/configuration`, `/supported-models`, `/api-reference`, `/community`; `platform.lucentracode.com/plans` (US and IN); npm `lucentracode@0.2.10`; JS bundle `index-C-Zkbawl.js`; Product Hunt; HN Algolia; PullPush/Reddit; GitHub; MCA aggregators (CIN U58201DL2026PTC461322). Go: `analysis/01`, `analysis/04`, `README.md` (Dec 6). Retrieved Dec 7, 2026.

**Open questions (require an account/purchase):**
1. Does any plan offer a written no-training/ZDR commitment? None published.
2. Is “Unlimited” actually uncapped, or throttled by a hidden fair-use policy? No threshold published.
3. Do credits roll over? No.
4. Is there a 5h/weekly burst limit in checkout? Not published.
5. Does the pool spend 1:1 at list, or does the platform card’s ~$40 reflect the real conversion? The marketing vs platform gap is the central unknown.
6. Is the served model attested, or can Smart Auto substitute silently? The client trusts a header.
7. What is the retention window and subprocessor list? Not published.
8. Is the MCA status active? Aggregators conflict; check the official portal before paying.
