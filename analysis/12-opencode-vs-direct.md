# 12 — OpenCode Go vs Going Direct: Per-Model Break-Even

> **Snapshot: October 25, 2026; re-based November 17–18, 2026 (AA v5.0.1 era) and November 27, 2026 (AA v5.0.2 era).** Every number now uses the **measured fleet profile** from provider-side logs (Go account + all machines, window Oct 28–Nov 27 — Nov 27 pull): **3,250 input / 800 output+reasoning / 207,357 cache read per request** (Nov 18 pull: 35,013 req, 3,457/799/198,806 — history). DeepSeek measured **$0.002144/req pinned** (33.2% peak share). **GLM-5.3 caps $200/$400/$205 (Go/Plus/Teams)** — break-even 161, req/mo **3,227**, multiplier **20×**. Write 5k/req except Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248 (labeled frozen). The old **frozen heavy profile** (7.8k in / 1.1k out / 146k cache) is kept as the secondary, conservative **"heavy mix"** where cross-plan comparisons need it (specialist-plan credit math in [13](./13-best-value-coding-plans.md) is heavy-mix based). Go list prices and direct list prices are compared like-for-like; the only structural difference is Go’s **monthly allowance**.
>
> **The one-sentence answer:** Go’s per-token prices are essentially the **same as going direct** for almost every model. What you are buying with $10 is **one shared allowance with per-model normalization** — each model’s $15–$100 limit is the plan’s coverage **if you use only that model** (a 1.5×–10× **solo-usage** multiplier vs the $10 price), and mixing models draws from the same pool proportionally (the pools are **not** additive). Go wins when your usage concentrates on a **high-multiplier lane**; direct or a specialist subscription wins when you need **one model at low volume**, provider features, or a model Go does not carry.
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

**Example — Kimi K3.1 Pro:** $0.07998/request at the Nov 27 measured profile → break-even **125 requests/mo**. Go gives **188** requests for $10 (a $15 allowance, 1.5× face value). Direct at 188 requests costs **$15.04**. Go roughly breaks even — real, but not transformative. If you only use 100 K3.1 Pro requests/month, direct costs **$8.00** and Go is overpaying unless you use the other models.

---

## 2. The per-model table

“Go req/mo” is the calibrated capacity at the **measured fleet profile** (Nov 27 triple; heavy-mix capacity — the conservative secondary, labeled history — is in [04](./04-limits-and-burn-rate.md)). “Direct $/req” is the direct list price at the same token profile (equal to Go’s list price unless noted). **Bold** = Go’s multiplier is ≥3× (a genuinely good deal). Break-even = $10 ÷ $/req. Rows marked *unmeasured AA* have no v5.0.2 score (capacity math is pure price arithmetic).

| Model | Go $/req | Go cap | Go req/mo (measured) | Direct $/req | Break-even vs $10 | Go multiplier | Best direct / subscription alternative | India | Verdict |
|---|---|---|---|---|---|---|---|---|---|
| **Kimi K3.1 Pro** | $0.07998 | $15 | **188** | ~$0.07998 🟡 | 125 | 1.5× | **Kimi Code Plus $19** (includes K3.1 Pro, official OpenCode guide; quota opaque) | 🟢 | Go is the cheapest *verified* K3.1 Pro route; Kimi Plus may beat it at high volume |
| Kimi K3 | $0.09896 | $15 | 152 | ~$0.09896 🟡 | 101 | 1.5× | Kimi Code Plus/Pro | 🟢 | Go wins past 115; Kimi Code for K3-heavy |
| **Gemini 4 Argon** | $0.03524 | $30 | **851** | $0.03524 (50% off thru Nov 30 use-or-lose) | 284 | **3.0×** | Gemini API direct (India listed); $4/$20 after Nov 30 | 🟢 | Best hard-task capacity on Go (AA 51 = the Go ceiling); direct is the fallback if you need no cap |
| **Step 5 Preview** | $0.02615 | $15 | **574** | $0.02615 | 382 | 1.5× | **StepFun Step Plan Pro $29** (~45k heavy req/mo *if* credit math holds) | 🟢 | Go is safe; StepFun is the value outlier to verify |
| **GLM-5.3** | $0.06198 | $200 | **3,227** | $0.06198 | 161 | **20.0×** | **Go $10** (Plus $400, Teams $205) | 🟢 | **Go wins for GLM-only**; GLM-5.4 note (Z.ai tiers Nov 23, ~2/3 credits — second-pool math flagged for recompute, do not re-rank) |
| Qwen3.8 Max | $0.07564 | $15 | 198 | ~$0.07564 | 132 | 1.5× | Alibaba direct is **blocked in India**; OpenRouter | 🟢 (Go) | Go is the practical India route |
| Qwen4 Max | $0.03340 | $15 | 449 | ~$0.03340 | 299 | 1.5× | Alibaba direct blocked in India; OpenRouter | 🟢 (Go) | AA 43 (v5.0.2) at a $15 ration; Go is the India route |
| Grok 4.7 | $0.11498 | $15 | 130 | $0.11498 | 87 | 1.5× | xAI direct (global, card) | 🟢 | Go wins past 106; direct for higher volume or provider features |
| **DeepSeek V4.1 Flash** | $0.002144 | $100 | **46,642** | $0.002144 (pinned 33.2% peak blend) | 4,664 | **10.0×** | DeepSeek direct (card; same prices; PAYG promo: DS Flash 60% off — verify live) | 🟢 | **Go is the best DeepSeek deal on the planet** |
| MiMo-V2.6-Pro | $0.00286 | $15 | 5,242 | ~$0.00286 | 3,495 | 1.5× | Xiaomi Token Plan Lite $6 (~1,218 heavy req/mo) | 🟢 (overseas path) | Go wins above ~1.2k req/mo; Xiaomi Lite below |
| **MiMo-V2.6-Flash** | $0.00126 | $60 | **47,634** | ~$0.00126 | 7,939 | **6.0×** | Xiaomi Token Plan Lite $6 (~3,173 heavy req/mo) | 🟢 | Go wins above ~3.2k req/mo; Xiaomi Lite below |
| **MiniMax M3.1 Flash** | $0.00408 | $20 | **4,905** | $0.00408 | 2,452 | **2.0×** | MiniMax M Plan Go $22 (opaque quota) | 🟡 | Go is the transparent value; MiniMax plan only if it gives >2× capacity |
| **GLM-5.3-Flash** | $0.00711 | $60 | **8,441** | $0.00711 (PAYG promo: GLM 5.3 60% off Nov 24–Dec 24 — verify live) | 1,407 | **6.0×** | Z.ai Lite (second-pool math flagged for recompute — do not re-rank) | 🟢 | Go wins at high volume; Z.ai for GLM-only |
| Claude Haiku 5.5 (>100K) | $0.01712 | $15 | 876 | ~$0.01712 | 584 | 1.5× | Anthropic direct | 🟢 | Go for convenience; direct for rate limits/features |
| Claude Haiku 5.5 (≤100K) | $0.00342 | $15 | 4,381 | ~$0.00342 | 2,921 | 1.5× | Anthropic direct | 🟢 | The subagent-context option — but the measured mix (170k prompt) always bills >100K |
| GPT 6 Luna | $0.00320 | $15 | 4,681 | ~$0.00320 | 3,121 | 1.5× | OpenAI direct | 🟢 | Go, unless your contract bans OpenAI (then moot) |
| GPT 5.6 Luna | $0.00701 | $15 | 2,141 | ~$0.00701 | 1,427 | 1.5× | OpenAI direct | 🟢 | Go for convenience |
| **Qwen3.8 Flash** | $0.00518 | $30 | 5,790 | ~$0.00518 | 1,930 | **3.0×** | Alibaba direct blocked; OpenRouter | 🟢 (Go) | Go is the India route |
| **Hy4 (GA)** | $0.01342 | $60 | **4,471** | ~$0.01342 | 745 | **6.0×** | Tencent direct | 🟡 | Go is the practical route; AA 35 on v5.0.2 |
| **Hy4 preview** (separate SKU) | $0.01342 | $30 | **2,235** | ~$0.01342 | 745 | **3.0×** | Tencent direct | 🟡 | Same price as GA but half the cap; unmeasured on AA |
| **Hy3** *(unmeasured AA)* | $0.00818 | $60 | 7,338 | ~$0.00818 | 1,223 | **6.0×** | Tencent direct (China-centric) | 🟡 | Go is the practical route |
| **LongCat-2.0** *(removed Nov 22; unmeasured AA)* | $0.00318 | $60 | 18,873 | ~$0.00318 | 3,143 | **6.0×** | Replaced by LongCat-2.5 paid ($60/11,400-5h/China-hosted) | 🟡 | Removed; use LongCat-2.5 paid |
| **MiniMax M3** | $0.01438 | $60 | 4,174 | ~$0.01438 | 696 | **6.0×** | MiniMax direct | 🟢 | Go; but M3.1 Flash is better value (M3 prices double >512K) |
| Kimi K2.7 Code *(unmeasured AA)* | $0.04569 | $60 | 1,313 | ~$0.04569 | 219 | **6.0×** | Kimi direct | 🟢 | Go; legacy model |
| DeepSeek V4 Pro (legacy) | $0.00829 (off-peak; peak = 2×) | $15 | 1,809 | ~$0.00829 | 1,206 | 1.5× | DeepSeek direct | 🟢 | Legacy; V4.1 Flash dominates it on value (flat repricing noted Nov 27 — verify live) |
| **Muse Spark Contributor** | $0.00090 | $60 | **66,688** | $0.00090 (Contributor) / ~$0.0363 (Standard, heavy mix) | 11,115 | **6.0×** | Meta Standard (no training) at ~28× the Contributor price (per heavy request) | 🔴 (Muse Code) | Go is the only practical route; **trains on data** |

*Off-table (unmeasured AA, Nov 27 triple): Qwen3.7 Plus $0.01337/req → 4,486 req/mo (break-even 748) · Muse Spark 1.2 Contributor = Muse 1.3 prices (66,688) · LongCat-2.5 paid $0.00318 → 18,873 ($60/11,400-5h, China-hosted). Removed: GLM-5.2 (Nov 19; was 968/mo).*

### Reading the multiplier

- **1.5×** (most $15-cap models) — Go is a **modest 50% discount**. Fine for convenience, but not a reason to consolidate everything.
- **2×–3×** (M3.1 Flash 2×; Argon, Qwen3.8 Flash, Hy4 preview 3×) — a real discount; worth using Go even if you mostly want that model.
- **6×–10×** (DeepSeek **10×** at $100/$10; MiMo-Flash / GLM-Flash / Hy4 GA / Hy3 / LongCat / M3 / K2.7 / Muse 6×) — **Go is the deal**. These are the models that make the $10 plan feel absurdly cheap.
- **20×** (**GLM-5.3** at $200/$10 — the biggest multiplier on Go since the Nov 18 cap raise; break-even 161 on the Nov 27 triple).
- **The multiplier is a solo-usage ratio, not a stack of pools.** The paid models **share one allowance** with per-model normalization: a $15 K3.1 Pro limit and a $100 DeepSeek limit each show what the plan covers **at that model alone**, and usage on either draws from the same pool in proportion to that model's limit. So the capacity figures below are **solo-usage coverage** (the docs-endorsed reading) — don't add the per-model pools together. **Go Teams ($20/member/mo, 2-member minimum — $40/mo) adds +$5 to every model cap** (DeepSeek $100 → $105, $15 rations → $20), a small uniform bump to every multiplier.

---

## 3. When direct (or a specialist plan) wins

| Situation | Better choice | Why |
|---|---|---|
| You use **one model, below its break-even** | Direct API | You pay only for what you use; Go’s $10 is a floor. |
| You want **GLM-5.3 only** | **Go $10** | Go's 3,227 measured (3,720 heavy) leads; Z.ai Lite is a second pool — GLM-5.4 (Z.ai tiers Nov 23, ~2/3 credits) second-pool math flagged for recompute, do not re-rank. |
| You want **Step 5 only** | **StepFun Step Plan Pro $29** (after verifying credits) | Published conversion implies ~45k heavy req/mo; Go gives 574 measured (591 heavy). |
| You want **K3.1 Pro only** | **Kimi Code Plus $19** | Flat plan includes K3.1 Pro; Go's solo-usage coverage is only 188 measured req/mo (269 heavy). Quota opaque. |
| You want **MiMo only, low volume** | **Xiaomi Token Plan Lite $6** | ~3,173 Flash / ~1,218 Pro heavy req/mo; cheaper than Go at <3k req/mo. |
| You want **MiniMax only** | MiniMax M Plan Go $22 | Only if it gives >2× Go's M3.1 Flash capacity (4,905 measured; opaque — test). |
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
| **Data policy** | One table per model. Most: **0-day retention, not trained**. Grok/GPT/Haiku/Beam: **30-day, not trained**. Muse Spark 1.3/1.2 Contributor: **trained**. DeepSeek ZDR valid **through Dec 31, 2026** (renewed monthly — re-verify). Argon: **not trained BUT 55-day retention** (corrected Nov 18 — worst on the roster; was 0-day). | Provider-specific. Google Argon **Standard** does not train; **Contributor** does. Meta Standard does not train; Contributor does. Z.ai/DeepSeek/MiniMax/Kimi each have their own terms. Anthropic/OpenAI standard 30-day. |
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
      └─ Argon/Grok/GPT → Go $10 (Argon 3× but 55-day retained; Grok/GPT 1.5×)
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
