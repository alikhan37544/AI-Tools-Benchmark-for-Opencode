# 17 — LucentraCode vs OpenCode Go: the $10 switch, stress-tested

> **Snapshot: December 7, 2026.** Primary sources retrieved the same day: `lucentracode.com/{pricing,models,privacy,terms,usage-policy,refund-policy,security,getting-started,cli-commands,integrations,configuration,supported-models,api-reference,community}`, `platform.lucentracode.com/plans` in **US** and **IN** regions, npm registry (`lucentracode@0.2.10`), the public JS bundle, Product Hunt, HN Algolia, PullPush/Reddit, GitHub, and MCA aggregators. Go figures use the **Dec 6 measured profile**: 38,541 requests/30d; **3,272 input / 816 output+reasoning / 212,380 cache-read** per request; DeepSeek pinned at **$0.002204/req**. AA scores are v5.0.2 unless marked. ₹ at **₹88/$** (assumption for the rupee columns). **Hands-on addendum (§11, added later the same day):** upstream OpenCode 2.4.1 integration, gateway limits, plan concurrency, and a quick measured benchmark.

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
| Concurrency | 1 / 3 / 6 parallel (Observer / Operator / Obsessed; published plan table; the 429 body carries `max_parallel_requests`) | Not published as a number |
| Completion cap | **32,768 output tokens/request** (hard gateway limit; `/v1/models` advertises up to 393k) | Provider/model cap |
| Model IDs | Concrete `<prefix>/<model>` required; bare aliases return `503 pricing_unavailable` | n/a |
| Models | 21 (10 common + 11 frontier/legacy) | 32, incl. M4, Qwen4, GLM-5.4, Step 5, Grok, MiMo, Hy4, free |
| Ceiling | AA 59 (Opus 5.5) | AA 51 (Argon) |
| Privacy | **May train; no ZDR**; no retention window; no SOC 2/ISO | ZDR lanes + free twins; Argon 55-day |
| Client | Own OpenCode fork; **undocumented OpenAI-compatible gateway usable from upstream OpenCode 2.4.1 (measured)**; no BYOK/public API docs | Native OpenCode |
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

## 11. Hands-on addendum (Dec 7, 2026) — upstream OpenCode + the LucentraCode gateway

> Added after the vendor comparison. These are operational measurements from an active **Observer** account and the `lucentracode@0.2.10` binary; they do not re-litigate the marketing/platform gap above. The headline: the gateway is effectively an OpenAI-compatible endpoint, so it can be driven from **upstream OpenCode 2.4.1**, but Observer’s **one parallel request** is the integration constraint.

### 11.1 The gateway is a usable OpenAI-compatible provider

- **Base URL (0.2.10):** `https://lucencode-gateway.blacksmoke-eaef5c7c.centralindia.azurecontainerapps.io/v1`. The binary reads `LUCENTRACODE_API_BASE_URL` as an override.
- **Auth:** `Authorization: Bearer <key>`. The key the CLI writes to `~/.local/share/lucentracode/auth.json` works directly against `/v1/models`, `/v1/me`, `/v1/me/usage`, and `/v1/chat/completions`.
- **Catalog:** 578 IDs on Dec 7, but **255 are `owned_by: alias`**. Aliases (e.g. `deepseek-v4.1-flash`) return `503 pricing_unavailable`; only concrete `<prefix>/<model>` IDs (e.g. `cb/deepseek-v4.1-flash`, `cx/gpt-6.1-sol`) are billable. **310** concrete IDs are chat/text; **19** are recommended (18 concrete + `lucencode/smart-auto`).
- **Smart Auto:** `lucencode/smart-auto` routes server-side. A trivial prompt returned `model: cb/minimax-m3.1-flash`; the client only sees the routed model in the response.
- **OpenCode recipe:** use the native `@opencode/ai/providers/openai-compatible` runtime, `modelID` for the slash-bearing upstream ID, and a slash-free key for the OpenCode model ID:

```jsonc
{
  "providers": {
    "lucentracode": {
      "name": "LucentraCode",
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://lucencode-gateway.blacksmoke-eaef5c7c.centralindia.azurecontainerapps.io/v1",
        "apiKey": "{file:~/.secrets/lucentracode-key}",
        "chunkTimeout": 120000
      },
      "models": {
        "cb-deepseek-v4.1-flash": {
          "modelID": "cb/deepseek-v4.1-flash",
          "name": "DeepSeek V4.1 Flash",
          "limit": { "context": 1000000, "output": 32768 }
        }
      }
    }
  }
}
```

### 11.2 Measured gateway limits

| Limit | Measured behavior |
|---|---|
| Completion tokens | **32,768 per request.** `/v1/models` advertises up to **393,216** for `cb/deepseek-v4.1-flash`, but `max_tokens > 32768` returns `422 Requested completion-token limit exceeds the maximum this gateway allows (32768)`. Clamp every OpenCode model’s `limit.output` to 32,768 (or the model’s lower maximum). |
| Alias IDs | `503 pricing_unavailable`; use concrete `<prefix>/<model>` IDs. |
| Parallel requests | **Observer 1, Operator 3, Obsessed 6** (published plan table). The 429 body includes `"max_parallel_requests": 1` on Observer. |
| Context | Per model: 1 M for most recommended routes; 272 k–500 k for GPT routes. |
| Billing | Subscription/credit pool, not per-token USD; the gateway still returns `usage.cost` per response. |
| Enforced cost meter | `/v1/me/usage` on this Observer account reports **`cost_cap_usd: $1.00`**, `settled_cost_usd: $0.02878236`, **`percent_used: 2.88%`** after 173 requests. The CLI labels this an “internal model-cost allowance (not a bill)”; the advertised $200 pool is not visible in the endpoint. |

**The meter gap is 200×.** The live gateway exposes a **$1.00** internal cost cap for this Observer period, while the marketing page sells a **$200** pool. The CLI’s usage percentage is calculated against the $1.00, not the $200. Whether the $200 is a separate billing credit or the $1 is a routing guardrail is unpublished; until the vendor reconciles it, **treat the $1 meter as the only client-visible enforcement**. At the measured per-request costs in §11.5, $1 covers roughly **100k** DeepSeek/GLM-Flash requests but only **~900** GPT-6-Astra requests; the $200 pool would imply 200× those figures.

### 11.3 Why Observer + upstream OpenCode deadlocks (and the fix)

OpenCode fires hidden maintenance requests (`title`, `summary`, `compaction`) alongside the main session request. On Observer’s single slot, the title request can hold the slot; the main request gets a 429, OpenCode retries, and a failed/aborted call can leave a **stale reservation**:

- `GET /v1/me/usage` showed `inflight_requests: 1`, `reserved_cost_usd: 0.00079648`, unchanged across polls.
- The first occurrence cleared after roughly **25–30 minutes**; a second persisted for **over an hour** before testing stopped. No client-side release endpoint was found — `/v1/me/cache`, `/v1/me/usage`, and the OpenAI-compatible surface expose counts, not cancellation.
- On Observer that blocks **every** new request. On Operator/Obsessed it would consume one of 3/6 slots and leave headroom, but it is still a vendor-side leak.
- **A new API key does not help.** A freshly created key returned the same account-wide `request_count` and `settled_cost` as the old key, even though the `key_prefix` changed. Usage and concurrency are per account, not per key; rotating keys does not clear a stale reservation.
- **Verified after the slot cleared:** with the hidden agents moved off LucentraCode, `opencode run --model lucentracode/cb-deepseek-v4.1-flash` returned `OK`, and `inflight_requests` returned to 0. The integration itself works; the failure mode is concurrency, not the provider recipe.

**Fix for Observer:** keep the hidden agents off LucentraCode. Route them to another provider (shown here with OpenCode Go; any working provider will do):

```jsonc
{
  "agents": {
    "title":      { "model": "opencode-go/deepseek-v4.1-flash" },
    "summary":    { "model": "opencode-go/deepseek-v4.1-flash" },
    "compaction": { "model": "opencode-go/deepseek-v4.1-flash" }
  }
}
```

This leaves LucentraCode with only the main session request. It does not remove the 32,768 cap or the alias-ID rule.

### 11.4 Does Operator or Obsessed fix it?

| Plan | Parallel | Fixes Observer’s single-slot contention? | Price | Pool |
|---|---:|---|---:|---:|
| Observer | 1 | **No** — requires the agent override above | $10/mo | $200 |
| Operator | 3 | **Yes** — main + title + one subagent fit | $20/mo | $400 |
| Obsessed | 6 | **Yes** — heavier subagent/fan-out workloads | $40/mo | $800 |

Operator/Obsessed remove the *concurrency* failure mode, not the gateway-wide limits: **32,768 output tokens/request** and **concrete model IDs only** apply on every tier. A leaked reservation also still consumes a slot until the gateway releases it; with 3 or 6 slots it no longer blocks all work.

### 11.5 Recommended-model benchmark (Observer, 17 models, 3 passes)

Scoped to the vendor’s `lucencode_recommended` set + Smart Auto — **not** the 295-route catalog of duplicates/aliases. Each model was run **3 times**; the table shows medians. Prompt: “Write the numbers 1 through 50 separated by single spaces.” · `max_tokens=256` · streaming · sequential. **All 17 routes returned 200 in every pass.**

**Why scoped:** `/v1/models` is dynamic (560–578 IDs across minutes; 295–310 concrete text routes). A broader spot check hit provider `429` (“providers out of quota”), `502 upstream error`, and `503 pricing_unavailable` even on concrete IDs. The recommended flag is the stable subset; duplicates and deprecated routes are not a useful benchmark.

| Model | TTFT median | Total median | Total range | tok/s | Cost/req | Reply |
|---|---:|---:|---|---:|---:|---:|
| `cc/claude-haiku-5-5` | **0.93s** | **1.15s** | 1.11–1.23s | **87.8** | $0.000024 | 3/3 |
| `cc/claude-sonnet-5-5` | 1.16s | 1.52s | 1.33–3.62s | 66.3 | $0.000335 | 3/3 |
| `cc/claude-opus-5-5` | 0.91s | 1.53s | 1.46–1.62s | 66.0 | $0.000793 | 3/3 |
| `cb/deepseek-v4.1-flash` | 1.88s | 1.90s | 1.72–2.17s | 67.3 | $0.000010 | 3/3 |
| `cb/minimax-m3.1-flash` | 1.96s | 2.03s | 1.96–2.06s | 54.4 | $0.000010 | 3/3 |
| `lucencode/smart-auto` | 2.07s | 2.20s | 2.08–2.38s | 49.1 | $0.000010 | 3/3 |
| `cb/glm-5.3` | 2.28s | 2.47s | 2.15–2.77s | 52.4 | $0.000010 | 3/3 |
| `cb/gpt-5.6-luna` | 1.91s | 2.53s | 2.46–2.92s | 40.7 | $0.000061 | 3/3 |
| `zai/glm-5.3-flash` | 2.94s | 3.09s | 1.83–4.50s | 35.9 | $0.000010 | 3/3 |
| `cb/gpt-5.4` | 2.96s | 3.42s | 3.22–3.94s | 33.4 | $0.000876 | 3/3 |
| `cx/gpt-6.1-terra` | 1.85s | 3.47s | 3.46–4.39s | 29.7 | $0.000110 | 3/3 |
| `cx/gpt-5.6-terra` | 1.23s | 3.56s | 3.55–3.62s | 28.9 | $0.000260 | 3/3 |
| `cx/gpt-6-sol` | 2.04s | 3.75s | 3.47–4.42s | 27.5 | $0.000164 | 3/3 |
| `cx/gpt-6.1-sol` | 2.08s | 3.95s | 3.92–4.78s | 26.1 | $0.000164 | 3/3 |
| `cx/gpt-6-astra` | 2.54s | 4.41s | **3.92–17.91s** | 23.3 | $0.000822 | 3/3 |
| `cb/kimi-k3` | 4.64s | 5.20s | 4.88–6.06s | 42.2 | $0.000070 | 2/3 |
| `cx/gpt-6-luna` | 7.47s | 9.90s | **9.33–20.50s** | 11.5 | $0.000011 | 3/3 |

**What it says:**
- **Claude Haiku 5.5** is the median speed winner: 0.93s TTFT, 1.15s total, 87.8 tok/s. Sonnet 5.5 and Opus 5.5 are ~1.5s total; DeepSeek V4.1 Flash is the best cheap route at 1.90s / 67.3 tok/s / ~$0.00001.
- **MiniMax M3.1 Flash** (2.03s) and **Smart Auto** (2.20s) are the next cheap band. Smart Auto served `cb/minimax-m3.1-flash` in all three passes.
- **GPT routes are slower:** GPT 6.1 Terra 3.47s, GPT 6 Sol 3.75s, GPT 6.1 Sol 3.95s, GPT 6 Astra 4.41s median — but Astra ranged **3.92–17.91s**, and GPT 6 Luna ranged **9.33–20.50s**. Single-sample numbers are misleading; use the median.
- **Cost spread is ~85×:** cheap routes ~$0.00001; Opus 5.5 $0.000793, Astra $0.000822, GPT 5.4 $0.000876. At $1, cheap routes cover ~100k requests; the premium routes cover ~1.1k–1.3k.
- **Kimi K3** completed 2/3 passes; one hit the 256-token cap with 155 reasoning tokens (`finish=length`). The “Reply” column measures completion under the cap, not model quality.
- **Usage delta (3 passes):** **53 requests**, **$0.011298**, **1.13 pp** (3.01% → 4.14%), average **$0.000213/request**. Confirmed on the dashboard (8:26 PM): **231 requests / 4.1400% / $0.04137 / 0 in flight** (from the pre-sweep 173 / 2.88% / $0.02878).
- **Limitations:** 3 passes, not a controlled load test; short non-agentic prompt; TTFT includes reasoning time; the catalog is dynamic; structural limits (32,768 output cap, concrete IDs, 1/3/6 parallel) are unchanged.

Raw data: **[median table](./benchmarks/lucentracode-2026-12-07-recommended-median.md)** · **[pass 1](./benchmarks/lucentracode-2026-12-07-recommended.json)** · **[pass 2](./benchmarks/lucentracode-2026-12-07-recommended-r2.json)** · **[pass 3](./benchmarks/lucentracode-2026-12-07-recommended-r3.json)** · **[pass 1 summary](./benchmarks/lucentracode-2026-12-07-recommended.summary.md)**.

### 11.6 Advertised vs enforced: the $200 pool vs the $1.00 meter

The dashboard screenshots (Dec 7, 2026 — before and after the sweep) and `/v1/me/usage` agree exactly:

- **Before the sweep:** **173 requests**, **2.8800%** used, **$0.02878 settled of $1.00**, period **2026-12-07 → 2026-12-13**.
- **After the 3-pass recommended sweep (confirmed on the dashboard at 8:26 PM):** **231 requests**, **4.1400%** used, **$0.04137 settled**, **0 in flight**. The benchmark added **53 requests / $0.011298 / 1.13 pp**, average **$0.000213/request**.
- API fields after the sweep: `cost_cap_usd=1.00000000`, `settled_cost_usd=0.04136942`, `percent_used=4.14`, `request_count=231`, `input_tokens=26,716,323`, `output_tokens=261,848`, `cached_tokens=23,974,144`, `inflight_requests=0`.
- The dashboard labels the $1.00 an **“Internal model-cost allowance, not an invoice.”** The CLI uses the same wording. The **$200 marketing pool is not visible** in the dashboard or API.

| Source | Observer allowance | Requests covered at the confirmed real-session average |
|---|---:|---:|
| Marketing `/pricing` | **$200** | ~1.1M |
| Platform `/plans` (GLM-5.3 Flash) | ~$40/week | ~223k |
| **Dashboard / API** | **$1.00** | **~5,600** |

At the confirmed real-session average (`$0.04136942 ÷ 231 = $0.00017909/request`), the **$1.00** meter covers ~**5,600** requests; the advertised **$200** would cover ~**1.1M**. Your measured month (38,541 requests) would cost ~**$6.90** at this average — **6.9× the $1 cap**, while the $200 pool would cover ~**29 months**. At ~1,285 requests/day, the $1 meter lasts about **4.3 days**; the current period is **6 days**.

The benchmark’s short-prompt average was **$0.000213/request** (3 passes, 53 requests); at that mix, $1 covers ~**4,700** requests. The real-session average is the capacity-relevant number; the short-prompt average is the model-comparison number.

Model choice dominates the burn rate. At the benchmark’s short-prompt costs:

- $1 ≈ **100k** requests on DeepSeek V4.1 Flash / GLM-5.3 Flash (~$0.00001 each).
- $1 ≈ **900** requests on GPT 6 Astra (~$0.001096 each).

**Verdict:** on the only user-facing meter, the Observer allowance is **$1.00**, not **$200** — a **200× gap**. The vendor’s “internal … not an invoice” wording leaves room for a separate credit pool, but no such pool, ledger, or conversion is exposed. Until the vendor reconciles the marketing pool, the ~$40 platform card, and the **$1.00** dashboard meter, the enforceable limit is the $1.00. This is a **material misrepresentation on the available evidence**, not a settled fraud finding.

**Caveat:** the 231-request mix includes the 53 benchmark requests; a pure DeepSeek-heavy month may have a lower average. The dashboard’s own `settled_cost_usd` and `percent_used` are the authoritative meter for this period.

### 11.7 Is the $1 internal meter equal to $1 of API list cost?

**No.** The gateway’s `usage.cost` is a wholesale/internal cost, not the published official API price. For the confirmed 231-request session (26,716,323 input; 23,974,144 cached; 261,848 output):

| Basis | Cost for the 231 requests | vs internal | $1 of this basis buys |
|---|---:|---:|---:|
| Gateway internal `usage.cost` | **$0.04137** | 1× | **5,583 requests** |
| Wholesale `min_ask` (cache 0–20%) | $0.028–$0.064 | 0.7–1.6× | ~3,600–8,100 |
| **Official list (cache 0–20%)** | **$0.568–$1.288** | **13.7–31.1×** | ~180–400 |
| Direct API at official list | same as above | — | ~180–400 |
| Advertised $200 pool (internal) | $200 | 200× | ~1.1M |
| Marketing DeepSeek $3,000 | $3,000 | 3,000× | ~16.8M |

The 10%-cache mid-case: official list **$0.928** (22.4× internal); `min_ask` **$0.046** (1.12×). So **$1 internal ≈ $14–$31 of official-list DeepSeek usage**, or roughly **$1 of wholesale `min_ask` usage**.

Per-model, the internal-to-official ratio is not constant: ~**2×** for GPT 5.4, ~**3–7×** for Claude/GPT premium, ~**8×** for DeepSeek V4.1 Flash, ~**50–59×** for hosted GLM 5.3 / Kimi K3. The internal cost tracks the **`min_ask` wholesale array** (mostly 0.9–1.7×; hosted floors can be higher), not the official list.

**Direct API and Go:**

- **Direct DeepSeek API at official list:** ~**$0.57–$1.29** for the same 231 requests. **$10 buys ~1,800–4,000 requests** at this profile. The Lucentra **$1 internal** meter buys **5,583** — ~**1.4–3.1×** direct list, not 20×/200×.
- **OpenCode Go $10:** the measured DeepSeek cap covers **~45,382 requests/month** (repo Dec 6 profile; ~$100 cap at $0.002204/req). At the current Lucentra mix, the **$1 meter covers 5,583**; Go covers **~8.1×** more requests per $10. Lucentra’s internal per-request cost is ~12× cheaper, but the plan gives **$1 of allowance** vs Go’s ~**$100 DeepSeek cap** — the cap, not the unit cost, is the constraint.
- If the **$200 pool were the real allowance**, it would cover ~1.1M requests (~24.6× Go); the marketing $3,000 would cover ~16.8M (~370× Go). Neither is the dashboard meter.

**The 15× coincidence:** $3,000 marketing ÷ $200 pool = **15×**, in the same range as the official/internal multiplier for the DeepSeek mix (13.7–31.1×). That is consistent with the per-model “model-equivalent” dollars being the **official-list equivalent of the $200 internal pool**, not a separate $3,000 credit. If so, marketing and pool can be reconciled — but the dashboard still shows a **$1 internal meter**, not the $200 pool, and does not show the conversion. Until it does, the $1 meter is the enforceable limit.

**Bottom line:** the $1 internal meter is **not** $1 of advertised API costing. It is ~$1 of wholesale `min_ask`; at official list it is worth ~**$14–$31** for your DeepSeek-heavy profile. The $200 pool is **200×** the meter. On the cheapest $10 plan, Go’s measured cap covers ~**8×** more requests than the $1 meter; only the unverified $200 pool would make Lucentra the capacity winner.

### 11.8 Value lab — highest multiplier, maximum usage, best balance

Medians over the 3 recommended-model passes. Internal = gateway `usage.cost`; official = `official_in/out` on the same tokens (short prompt, no cache). Full table: **[`benchmarks/lucentracode-2026-12-07-value.md`](./benchmarks/lucentracode-2026-12-07-value.md)**.

**Highest official/internal multiplier**

| Model | × official | Internal $/req | Official $/req | AA | req/$1 |
|---|---:|---:|---:|---:|---:|
| `cb/kimi-k3` | **58.82×** | $0.000070 | $0.004104 | 17* | 14,333 |
| `cb/glm-5.3` | **52.52×** | $0.000010 | $0.000525 | 32 | 100,000 |
| `lucencode/smart-auto` | 10.06× | $0.000010 | $0.000101 | 29 | 100,000 |
| `cb/minimax-m3.1-flash` | 9.76× | $0.000010 | $0.000098 | 29 | 100,000 |
| `cb/deepseek-v4.1-flash` | 8.25× | $0.000010 | $0.000082 | 32 | 100,000 |
| `cx/gpt-6-astra` | 6.67× | $0.000822 | $0.005480 | 57 | 1,217 |
| `cx/gpt-6-sol` | 6.67× | $0.000164 | $0.001096 | 44 | 6,083 |
| `cx/gpt-6.1-sol` | 6.67× | $0.000164 | $0.001096 | 55 | 6,083 |

\* Kimi K3’s AA is the low variant; max is unscored, and 2/3 passes hit the 256-token cap. **Highest useful multiplier: GLM 5.3** — 52.5× with AA 32 and 100k req/$1.

**Maximum usage (requests per $1 internal, short prompt)**

| Model | req/$1 | Internal $/req | AA | Total |
|---|---:|---:|---:|---:|
| `lucencode/smart-auto` | **100,000** | $0.000010 | 29 | 2.20s |
| `cb/deepseek-v4.1-flash` | **100,000** | $0.000010 | 32 | 1.90s |
| `cb/glm-5.3` | **100,000** | $0.000010 | 32 | 2.47s |
| `cb/minimax-m3.1-flash` | **100,000** | $0.000010 | 29 | 2.03s |
| `zai/glm-5.3-flash` | **100,000** | $0.000010 | 28 | 3.09s |
| `cx/gpt-6-luna` | 91,885 | $0.000011 | 28 | 9.90s |
| `cc/claude-haiku-5-5` | 42,291 | $0.000024 | 37 | 1.15s |
| `cx/gpt-6.1-terra` | 9,124 | $0.000110 | 51 | 3.47s |

**Best balance — AA vs internal cost (Pareto frontier)**

| Model | AA | Internal $/req | req/$1 | Total | × official |
|---|---:|---:|---:|---:|---:|
| `cb/deepseek-v4.1-flash` | 32 | $0.000010 | 100,000 | 1.90s | 8.25× |
| `cc/claude-haiku-5-5` | 37 | $0.000024 | 42,291 | 1.15s | 4.06× |
| `cx/gpt-6.1-terra` | 51 | $0.000110 | 9,124 | 3.47s | 5.00× |
| `cx/gpt-6.1-sol` | 55 | $0.000164 | 6,083 | 3.95s | 6.67× |
| `cc/claude-opus-5-5` | 59 | $0.000793 | 1,261 | 1.53s | 3.34× |

**Picks by objective:**

| Objective | Pick | Why |
|---|---|---|
| **Best balance (quality + usage)** | **GPT 6.1 Terra** | AA 51, 9,124 req/$1, 3.47s, 5.00× — the Pareto knee |
| **Best speed + quality** | **Claude Sonnet 5.5** | AA 55, 2,982 req/$1, **1.52s**, 5.72× |
| **Max quality** | **Claude Opus 5.5** | AA 59, 1.53s, 1,261 req/$1 |
| **Max usage** | **DeepSeek V4.1 Flash** | AA 32, 100,000 req/$1, 1.90s — use Go for bulk |
| **Highest usable multiplier** | **GLM 5.3** | 52.5×, AA 32, 100,000 req/$1 |

**Bottom line:** the highest *multiplier* is Kimi K3/GLM 5.3, but the highest *value* depends on the objective. **GPT 6.1 Terra** is the best quality/usage balance; **Sonnet 5.5** the best speed/quality; **Opus 5.5** the quality ceiling; **DeepSeek/GLM 5.3** the volume floor. The request/$1 figures are short-prompt indices; the measured real-session capacity is ~5,583 requests/$1.
