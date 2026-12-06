# 12 — OpenCode Go vs Going Direct: Per-Model Break-Even

> **Snapshot: October 25, 2026; re-based through December 6, 2026 (AA v5.0.2).** Every number now uses the **measured fleet profile** from provider-side logs (Go account + all machines, window Nov 6–Dec 6 — Dec 6 pull): **3,272 input / 816 output+reasoning / 212,380 cache read per request**. DeepSeek measured **$0.002204/req pinned** (35.2% peak share). **GLM-5.3 caps $200/$400/$205 (Go/Plus/Teams)** — break-even 158, req/mo **3,155**, multiplier **20×**. **Kimi K3.1 Pro is $60** (break-even 123, 739/mo, 6×); **Argon is $15 at list** (break-even 139, 209/mo); **MiniMax M4** is the new premium value (break-even 634, 951/mo). Write 5k/req except Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 (labeled frozen). The old **frozen heavy profile** (7.8k in / 1.1k out / 146k cache) is kept as the secondary, conservative **"heavy mix"** where cross-plan comparisons need it (specialist-plan credit math in [13](./13-best-value-coding-plans.md) is heavy-mix based). Go list prices and direct list prices are compared like-for-like; the only structural difference is Go’s **monthly allowance**.
>
> **The one-sentence answer:** Go’s per-token prices are essentially the **same as going direct** for almost every model. What you are buying with $10 is **one shared allowance with per-model normalization** — each model’s $15–$200 limit is the plan’s coverage **if you use only that model** (a 1.5×–20× **solo-usage** multiplier vs the $10 price), and mixing models draws from the same pool proportionally (the pools are **not** additive). Go wins when your usage concentrates on a **high-multiplier lane**; direct or a specialist subscription wins when you need **one model at low volume**, provider features, or a model Go does not carry.
>
> 🟢 verified from official pricing/docs · 🟡 proxy or partly documented · 🔴 vendor-only.

---

## 1. The core math

For a single model, going direct costs:

```
direct $/month = requests × $/request
```

Go costs **$10/month** and gives you `cap ÷ $/request` requests. So the **single-model break-even** is:

```
break-even requests = $10 ÷ $/request
Go headroom        = cap ÷ $10        (the face-value multiplier)
```

If you would use **more than the break-even** of that one model, Go is cheaper. If you would use less, direct is cheaper. But because Go’s $10 also covers 31 other models (one shared allowance, normalized per model), the real comparison is usually “Go + maybe one specialist plan” vs “several direct accounts.”

**Example — Kimi K3.1 Pro:** $0.08119/request at the Dec 6 measured profile → break-even **123 requests/mo**. Go gives **739** requests for $10 (a **$60** allowance, 6× face value). Direct at 739 requests costs **$60.00**. If you only use 100 K3.1 Pro requests/month, direct costs **$8.12** and Go is overpaying unless you use the other models.

---

## 2. The per-model table

“Go req/mo” is the calibrated capacity at the **measured fleet profile** (Nov 27 triple; heavy-mix capacity — the conservative secondary, labeled history — is in [04](./04-limits-and-burn-rate.md)). “Direct $/req” is the direct list price at the same token profile (equal to Go’s list price unless noted). **Bold** = Go’s multiplier is ≥3× (a genuinely good deal). Break-even = $10 ÷ $/req. Rows marked *unmeasured AA* have no v5.0.2 score (capacity math is pure price arithmetic).

| Model | Go $/req | Go cap | Go req/mo (measured) | Direct $/req | Break-even vs $10 | Go multiplier | Best direct / subscription alternative | India | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **Kimi K3.1 Pro** | $0.08119 | $60 | **739** | ~$0.08119 🟡 | 123 | **6.0×** | **Kimi Code Plus $19** (includes K3.1 Pro, quota opaque) | 🟢 | Go is the cheapest *verified* K3.1 Pro route; Kimi Plus may beat it at high volume |
| **MiniMax M4** | $0.01577 | $15 | **951** | ~$0.01577 | 634 | 1.5× | MiniMax M Plan $22 (opaque) | 🟡 | **Premium value** — AA 47 at ~951/mo; 4.5× Argon's capacity |
| **GLM-5.4** | $0.06339 | $15 | **237** | ~$0.06339 | 158 | 1.5× | Z.ai GLM Coding Plan | 🟢 | AA 42; Qwen4 Max dominates it on capacity |
| Kimi K3 | $0.10077 | $15 | 149 | ~$0.10077 🟡 | 99 | 1.5× | Kimi Code Plus/Pro | 🟢 | Superseded by K3.1 Pro |
| **Gemini 4 Argon** | $0.07188 | $15 | **209** | $0.07188 (list; promo ended) | 139 | 1.5× | Gemini API direct (India listed) | 🟢 | AA 51 ceiling, but only ~209/mo at 55-day retention; direct is the no-cap fallback |
| **Step 5** | $0.02671 | $15 | **562** | $0.02671 | 374 | 1.5× | **StepFun Step Plan Pro $29** (~45k heavy req/mo *if* credit math holds) | 🟢 | Re-released AA 40; StepFun is the value outlier to verify |
| **GLM-5.3** | $0.06339 | $200 | **3,155** | $0.06339 | 158 | **20.0×** | **Go $10** (Plus $400, Teams $205) | 🟢 | **Go wins for GLM-only**; GLM-5.4 is AA 42 at a $15 cap (~237/mo) |
| Qwen3.8 Max | $0.06453 | $15 | 232 | ~$0.06453 | 155 | 1.5× | Alibaba direct is **blocked in India**; OpenRouter | 🟢 (Go) | Visual-QA ration; Go is the practical India route |
| Qwen4 Max | $0.03388 | $15 | 443 | ~$0.03388 | 295 | 1.5× | Alibaba direct blocked in India; OpenRouter | 🟢 (Go) | AA 43 at a $15 cap; top Go score after Argon |
| Grok 4.7 | $0.11763 | $15 | 128 | $0.11763 | 85 | 1.5× | xAI direct (global, card) | 🟢 | Go wins past 85; direct for higher volume or provider features |
| **DeepSeek V4.1 Flash** | $0.002204 | $100 | **45,382** | $0.002204 (pinned 35.2% peak blend) | 4,538 | **10.0×** | DeepSeek direct (card; same prices; PAYG promo: DS Flash 60% off — verify live) | 🟢 | **Go is the best DeepSeek deal on the planet** |
| MiMo-V2.6-Pro | $0.00290 | $15 | 5,167 | ~$0.00290 | 3,445 | 1.5× | Xiaomi Token Plan Lite $6 (~1,218 heavy req/mo) | 🟢 (overseas path) | Go wins above ~1.2k req/mo; Xiaomi Lite below |
| **MiMo-V2.6-Flash** | $0.00128 | $60 | **46,830** | ~$0.00128 | 7,805 | **6.0×** | Xiaomi Token Plan Lite $6 (~3,173 heavy req/mo) | 🟢 | Go wins above ~3.2k req/mo; Xiaomi Lite below |
| **MiniMax M3.1 Flash** | $0.00417 | $20 | **4,801** | $0.00417 | 2,400 | **2.0×** | MiniMax M Plan Go $22 (opaque quota) | 🟡 | Cheap paid volume; M4 is the premium pick |
| **GLM-5.3-Flash** | $0.00727 | $60 | **8,253** | $0.00727 (PAYG promo: GLM 5.3 60% off Nov 24–Dec 24 — verify live) | 1,375 | **6.0×** | Z.ai Lite (second-pool math flagged) | 🟢 | Go wins at high volume; Z.ai for GLM-only |
| Claude Haiku 5.5 (>100K) | $0.01742 | $15 | 861 | ~$0.01742 | 574 | 1.5× | Anthropic direct | 🟢 | Go for convenience; direct for rate limits/features |
| Claude Haiku 5.5 (≤100K) | $0.00348 | $15 | 4,305 | ~$0.00348 | 2,870 | 1.5× | Anthropic direct | 🟢 | The subagent-context option — the measured mix (170k prompt) bills >100K |
| GPT 6 Luna | $0.00327 | $15 | 4,594 | ~$0.00327 | 3,063 | 1.5× | OpenAI direct | 🟢 | Go, unless your contract bans OpenAI (then moot) |
| GPT 5.6 Luna | $0.00713 | $15 | 2,103 | ~$0.00713 | 1,402 | 1.5× | OpenAI direct | 🟢 | Go for convenience |
| **Qwen3.8 Flash** | $0.00527 | $30 | 5,690 | ~$0.00527 | 1,897 | **3.0×** | Alibaba direct blocked; OpenRouter | 🟢 (Go) | Go is the India route |
| **Hy4 (GA)** | $0.01369 | $60 | **4,383** | ~$0.01369 | 730 | **6.0×** | Tencent direct | 🟡 | Go is the practical route; AA 35 |
| **Hy4 preview** (separate SKU) | $0.01369 | $30 | **2,191** | ~$0.01369 | 730 | **3.0×** | Tencent direct | 🟡 | Same price as GA but half the cap; unmeasured on AA |
| **Hy3** *(unmeasured AA)* | $0.00836 | $60 | 7,173 | ~$0.00836 | 1,196 | **6.0×** | Tencent direct (China-centric) | 🟡 | Go is the practical route |
| **LongCat-2.0** *(removed Nov 22; unmeasured AA)* | $0.00318 | $60 | 18,873 | ~$0.00318 | 3,143 | **6.0×** | Replaced by LongCat-2.5 paid ($60/11,400-5h/China-hosted) | 🟡 | Removed; use LongCat-2.5 paid |
| **MiniMax M3** | $0.01470 | $60 | 4,081 | ~$0.01470 | 680 | **6.0×** | MiniMax direct | 🟢 | Go; M3.1 Flash / M4 are better value (M3 prices double >512K) |
| ~~Kimi K2.7 Code~~ | — | — | — | — | — | — | Removed Dec 1 | — | Superseded by K3.1 Pro |
| DeepSeek V4 Pro (legacy) | $0.00845 (off-peak; peak = 2×) | $15 | 1,776 | ~$0.00845 | 1,184 | 1.5× | DeepSeek direct | 🟢 | Legacy; V4.1 Flash dominates it on value |
| **Muse Spark Contributor** | $0.00092 | $60 | **65,562** | $0.00092 (Contributor) / ~$0.0363 (Standard, heavy mix) | 10,927 | **6.0×** | Meta Standard (no training) at ~28× the Contributor price | 🔴 (Muse Code) | Go is the only practical route; **trains on data** |

*Off-table (unmeasured AA, Dec 6 triple): Qwen3.7 Plus $0.01361/req → 4,409 req/mo (break-even 735) · Muse Spark 1.2 Contributor = Muse 1.3 prices (65,562) · LongCat-2.5 paid $0.00324 → 18,547 · Hy4 flash $0.00110 → 91,285 (10×) · SubQ Savant 1.4 Free (∞, 4M ctx). Removed: Kimi K2.7 Code (Dec 1; was 1,313) · HungerG Free · GLM-5.2.*

### Reading the multiplier

- **1.5×** (most $15-cap models) — Go is a **modest 50% discount**. Fine for convenience, but not a reason to consolidate everything.
- **2×–3×** (M3.1 Flash 2×; Qwen3.8 Flash, Hy4 preview 3×) — a real discount; worth using Go even if you mostly want that model.
- **6×–10×** (DeepSeek **10×** at $100/$10; MiMo-Flash / GLM-Flash / Hy4 GA / Hy3 / LongCat / M3 / K2.7 / Muse 6×) — **Go is the deal**. These are the models that make the $10 plan feel absurdly cheap.
- **20×** (**GLM-5.3** at $200/$10 — the biggest multiplier on Go since the Nov 18 cap raise; break-even 161 on the Nov 27 triple).
- **The multiplier is a solo-usage ratio, not a stack of pools.** The paid models **share one allowance** with per-model normalization: a $15 K3.1 Pro limit and a $100 DeepSeek limit each show what the plan covers **at that model alone**, and usage on either draws from the same pool in proportion to that model's limit. So the capacity figures below are **solo-usage coverage** (the docs-endorsed reading) — don't add the per-model pools together. **Go Teams ($20/member/mo, 2-member minimum — $40/mo) adds +$5 to every model cap** (DeepSeek $100 → $105, $15 rations → $20), a small uniform bump to every multiplier.

---

## 3. When direct (or a specialist plan) wins

| Situation | Better choice | Why |
|---|---|---|
| You use **one model, below its break-even** | Direct API | You pay only for what you use; Go’s $10 is a floor. |
| You want **GLM-5.3 only** | **Go $10** | Go's 3,155 measured (3,723 heavy) leads; Z.ai Lite is a second pool. GLM-5.4 is AA 42 at a $15 cap (~237/mo) — a niche, not a driver. |
| You want **Step 5 only** | **StepFun Step Plan Pro $29** (after verifying credits) | Published conversion implies ~45k heavy req/mo; Go gives 574 measured (591 heavy). |
| You want **K3.1 Pro only** | **Kimi Code Plus $19** | Flat plan includes K3.1 Pro; Go now gives ~739 measured req/mo (752 heavy) at the $60 cap, so Go is usually the better deal unless Kimi's flat quota is much larger. |
| You want **MiMo only, low volume** | **Xiaomi Token Plan Lite $6** | ~3,173 Flash / ~1,218 Pro heavy req/mo; cheaper than Go at <3k req/mo. |
| You want **MiniMax only** | MiniMax M Plan Go $22 | Only if it gives >2× Go's M3.1 Flash capacity (4,801 measured; opaque — test). MiniMax M4 is the better Go pick (951/mo, AA 47). |
| You need **provider features** | Direct | Batch API, fine-tuning, prompt-caching controls, dedicated rate limits, data residency, ZDR contracts, invoices, custom base URLs. |
| You need a **model Go doesn’t carry** | Direct / Copilot / Zen | Claude Opus 5.5, GPT-6.2 Astra, Fable 5.1, Muse Wonder. |
| You need **compliance isolation** | Direct | A direct contract with the provider may be easier to audit than a gateway’s sub-processor chain. |
| You are **India-only and want UPI** | **Go** | No direct provider in this list documents UPI. |

---

## 4. When Go wins

1. **Your usage lands on models above their break-even** — the $10 is one shared allowance (normalized per model limit; per-model figures are solo-usage coverage), so what matters is how much of your usage sits on lanes where the multiplier beats direct; even 1.5× models add up.
2. **You use a 6×–20× model** — GLM-5.3 (**20×**), DeepSeek V4.1 Flash (**10×**), MiMo-Flash / GLM-Flash / Hy4 GA / Hy3 / LongCat / M3 / K2.7 / Muse (6×). This is where Go is genuinely unbeatable.
3. **You want one key, one bill, one payment method.** UPI is the India-specific killer feature.
4. **You want a free floor.** The Zen free lane (`deepseek-v4.1-flash-free`, `hy4-flash-free`, plus the new no-training `hungerg-free`) keeps working after caps; direct APIs do not have an equivalent. (GLM-5.3-Flash Free was silently removed from the free list Nov 27 — the page states no replacement.)
5. **You do not want to manage 8 provider accounts, API keys and billing relationships.**
6. **You value the privacy table.** Go documents retention/training per model in one place; direct providers each have their own policy page and change them independently.

---

## 5. Privacy & features: Go gateway vs direct

| Dimension | OpenCode Go | Direct |
|---|---|---|
| **Data policy** | One table per model. Most: **0-day retention, not trained**. Grok/GPT/Haiku: **30-day, not trained**. Beam Contributor: **30-day and now trained**. SubQ: **no training but retained/reviewed**. Muse Spark 1.3/1.2 Contributor: **trained**. DeepSeek ZDR valid **through Dec 31, 2026** (renewed monthly — re-verify). Argon: **not trained BUT 55-day retention** (corrected Nov 18 — worst on the roster; was 0-day). | Provider-specific. Google Argon **Standard** does not train; **Contributor** does. Meta Standard does not train; Contributor does. Z.ai/DeepSeek/MiniMax/Kimi each have their own terms. Anthropic/OpenAI standard 30-day. |
| **Hosting** | OpenCode hosts in the **US**. | Provider regions; some offer EU/US/Asia endpoints (xAI US endpoint +10%). |
| **Rate limits** | Per-model monthly dollar caps; 5h/weekly/monthly sub-limits. | Provider RPM/TPM; usually much higher for paid tiers. |
| **Features** | Chat/completions through OpenCode; vision where the model supports it; tools; no batch/fine-tune. | Batch, fine-tuning, prompt caching controls, structured output, dedicated capacity, SDKs. |
| **Billing** | $10/$40 flat + optional Zen overflow; UPI/card/PayPal? (card, Link, Alipay, UPI, WeChat Pay). | Per-token, card; some accept PayPal. |
| **Failure mode** | Cap binds → switch model or Extra Usage. | Bill grows; rate limit → retry/upgrade tier. |
| **Model churn** | Roster changes weekly; a model can disappear. | Provider deprecations, usually with notice. |

**Do not assume Go’s privacy terms carry over to direct** (or vice versa). If you switch a PHI-adjacent workflow from `opencode-go/gemini-4-argon` to the Gemini API, you are now under Google’s Standard terms, not OpenCode’s table. Re-verify.

---

## 6. The decision in one page

```
Do you use more than one model, or any 6×–20× model?
 ├─ Yes → OpenCode Go $10. Add a specialist plan only if one model dominates.
 └─ No  → Which single model?
      ├─ GLM-5.3        → Go $10 (20× — biggest multiplier; Z.ai Lite only as a second pool)
      ├─ Step 5         → StepFun Step Plan Pro $29 (verify credits first)
      ├─ K3.1 Pro       → Kimi Code Plus $19 (or Go if you also want 31 others)
      ├─ MiMo (low vol) → Xiaomi Lite $6
      ├─ MiniMax        → Go $10 (transparent) or M Plan $22 (opaque)
      ├─ DeepSeek       → Go $10 (10× — direct cannot compete)
      └─ Argon/Grok/GPT → Go $10 (Argon 1.5× and 55-day retained; Grok/GPT 1.5×)
```

**Alibaba Token Plan refresh (Nov 27):** Lite $6/20k credits · Essential $10/45k · Standard $18/80k · Pro $43/200k — still 🔴 **Blocked in India** (Singapore-only, phone-country rule). **PAYG promos (verify live):** GLM 5.3 60% off (Nov 24–Dec 24) · DS Flash 60% off · DS V4 Pro flat repricing noted. **Claude Max/Ultra rename (Oct 30)** + Fable 5.2 API cut — see [15](./15-all-token-plans.md).

**The India overlay:** Go is the only option with **UPI**. Everything else needs an Indian card, PayPal or Waffo. If payment friction is the deciding factor, Go wins before the math starts.

---

## Sources

- Go roster, prices, caps, privacy: https://opencode.ai/docs/go/ · *(pricing/estimate tables moved to Console: console/go#pricing, console/go#limits — docs defer to Console as of Nov 17; values unchanged)*
- Go billing/payment methods: https://opencode.ai/v2/docs/console/billing
- Z.ai Coding Plan: https://docs.z.ai/devpack/overview · https://docs.z.ai/devpack/usage-policy
- StepFun Step Plan: https://platform.stepfun.ai/docs/en/step-plan/overview · pricing https://platform.stepfun.ai/docs/en/guides/pricing/details
- Xiaomi Token Plan: https://mimo.mi.com/docs/en-US/price/token-plan
- Kimi Code: https://www.kimi.com/code/docs/en/kimi-code/models.html · https://www.kimi.ai/membership/pricing
- MiniMax M Plan: https://www.minimax.io/m-plan
- DeepSeek pricing: https://api-docs.deepseek.com/quick_start/pricing
- Gemini API regions: https://ai.google.dev/gemini-api/docs/available-regions
- xAI regions: https://docs.x.ai/docs/advanced-api-usage/regions

**Confidence:** caps and list prices are 🟢 from the live docs (Nov 17 re-verify; per-token prices unchanged). Capacity/break-even figures are 🟢 arithmetic at the measured fleet profile (provider-side logs) with the heavy mix as the conservative secondary. Direct prices for Kimi K3.1 Pro/K3 are 🟡 (JS-rendered table; Go list used as proxy). MiniMax M Plan quotas are 🟡 (relative only). StepFun credit conversion is 🟢 documented but the implied capacity is **unverified in the console**.

---

**Next:** [13 — Best-Value Coding Plans](./13-best-value-coding-plans.md) · [14 — India Availability](./14-india-availability.md) · [README](../README.md)
