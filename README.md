# AI Tools Benchmark for OpenCode — Go Plan Deep Dive

> **Full refresh: October 1, 2026 · roster refreshes through December 6, 2026.** API-32 / docs-32 · 32 Go models · 18 task categories · every major benchmark source · **calibrated to real OpenCode Go usage across all machines, with the local box reported separately**.
> 🌐 **Live site (GitHub Pages): https://alikhan37544.github.io/AI-Tools-Benchmark-for-Opencode/**
> Interactive report: **[opencode-go-analysis.html](./opencode-go-analysis.html)** — searchable, sortable, with charts.
>
> **🆕 Dec 6 (latest roster refresh):** **usage re-pulled: 38,541 req / $81.34 / 30d** (DS $0.002204/req at **35.2% peak** → **45,382 req/mo**; fleet triple **3,272 / 816 / 212,380**; period Nov 24→Dec 24, meter **13.0%** $7.81/$60, MTD **5,041/$12.71**; single account) · **roster 32: +MiniMax M4 (AA 47, $15 cap, ~951 req/mo — the new best premium value), +GLM-5.4 (AA 42, ~237/mo), +SubQ Savant 1.4 Free (4M ctx; no training but retained/reviewed), +Beam Contributor (now trains); Hy4 flash free→paid; −Kimi K2.7 Code (Dec 1), −HungerG Free (page-silent)** · **Kimi K3.1 Pro cap $15→$60 — console + API now agree (~739 req/mo)** · **Argon 50%-off ended: list $4/$20 at a $15 cap (~209 req/mo); still AA 51** · **Step 5 re-released Nov 30 and re-scored AA 40** · **Vals Dec 3: Fable 5.2 70.06% #1; Argon 67.37% #6 (still #1 Go); Qwen4 Max 61.66%; MiniMax M4 61.65%; K3.1 Pro 60.88%** · tooling **OpenCode v2.4.5 (machine v2.4.5; v1 1.19.6), OmO 5.1.99, dual-host still PAUSED**.
>
> **🆕 Dec 7 (new comparison): LucentraCode vs OpenCode Go.** Lucentra's marketing table, live platform checkout, and live dashboard disagree by up to **200×** on the same Observer plan (GLM-5.3 Flash: **$3,000 vs ~$40**; DeepSeek: **$3,000 vs “Varies”**). The advertised **20× pool** ($200 at $10) is not the meter: the live dashboard confirms **$1.00** (173→231 requests, 2.88%→4.14%, $0.02878→$0.04137). On the pool basis Lucentra is **2×–13.3× Go** (DS 2×, GLM-Flash 3.3×, K3.1 3.3×, Argon 8×), not 30×–50×. No ZDR; training permitted; 0 independent reviews; ~353 npm downloads/month; ₹10,000 paid-up company; server-side model routing. **Verdict: do not switch; keep Go, at most one ₹223 week-long Observer test.** → [Full dossier](./analysis/17-lucentra-vs-opencode.md) · [Interactive tab](./opencode-go-analysis.html#lucentra)
>
> **🆕 Nov 27 (history — superseded Dec 6):** **usage re-pulled: 38,901 req / $78.31 / 30d** (DS $0.002144/req pinned at 33.2% peak → **46,642 req/mo**; fleet triple 3,250/800/207,357; new period Nov 24→Dec 24, meter **3.62%** $2.17/$60, MTD 1,096/$3.54; single account; meter-bug #43032 CLOSED not-planned) · **AA v5.0.2** (Argon 51, K3.1 Pro 47, Haiku 37, DS 32, Q3.8 Flash 28; Neon 62 frontier) · roster **−LongCat-2.0 (Nov 22), −GLM-5.2 (Nov 19), −LongCat 2.5 Free; +LongCat-2.5 paid, +HungerG Free** · K3.1 Pro $15-held · DS ZDR → Dec 31 · tooling **OpenCode v2.4.2 (machine v2.4.1), OmO 5.1.84**.

>
> **🆕 Nov 18 (history — superseded Nov 27):** **usage re-pulled: 35,013 req / $73.41 / 30d** (DS $0.00210/req at 28.7% peak → **47,619 req/mo**; Nov 17 = new #1 day 9,320/$18.70; meter **84.0%** $50.38/$60, resets Nov 24; frisky access ended Oct 31) · **GLM-5.3 caps $200/$400/$205 (20×, 3,331 req/mo — bulk AA-32 lane)** · **Argon retention corrected to 55-day** (was 0-day; K3.1 Pro is the privacy-safe escalation) · **M3.1 Flash Free deprecated Nov 17** (free twins = DS + GLM only) · frontier **GPT-6.2 Astra 62** (new #2) · Vals leader **Fable 5.2 71.31%** (verifiable, incl. Qwen4 Max 63.20%, DS 61.26%, GLM-5.3 59.85%) · tooling **OpenCode v2.3.2 / v1.19.6** (this machine still v2.3.0 — upgrade pending) · OmO 5.1.75, dual-host PR #9391 still open.
> **🆕 Nov 17 (history, incl. evening source re-verification):** **OpenCode v2.3.0** (background subagents, `/goal`, image gen, worktree runs, Claude Code provider; v1 = 1.19.5) · **OmO 5.1.75** (accounts + remote sessions live) · roster **29 → 34 → 32 models** (MiMo-V2.5/-Pro dropped Nov 17): +**Qwen4 Max** (AA 43, new board), +**Hy4** GA, +**Iceman Contributor Free** (trains), +**LongCat 2.5 Free** (back), +**Hy4 flash Free** · **DeepSeek V4.1 Flash cap $80 → $100** (was 52,632 measured req/mo on the Nov 17 blend, 10× multiplier; catalog SKU is literally “DeepSeek V4.1 Flash 1017” — the 1017 checkpoint is the served product) · **limit mechanics corrected: the paid models share one allowance** (per-model limits = solo-usage coverage; mixing shares proportionally — see [01 §2](./analysis/01-go-roster-and-limits.md)) · request estimates now Console-published (Argon 566/5h) · third zero-retention free twin on Zen: **MiniMax M3.1 Flash Free** (deprecated Nov 17 — history) · Argon 50% discount **ends Nov 30** · AA re-baselined to **v5.0.1** (Fable 5.1 scored: 50 xhigh/49 max; Fable 5.2 leads at 65) — repo re-based in the **Nov 17 late refresh** below (old v4.3.2 scores kept as labeled history).
> **Oct 25:** +**Kimi K3.1 Pro** (AA 55.1 (v4.3.2) — the highest intelligence ever on Go) · +**MiniMax M3.1 Flash** (AA 43 (v4.3.2) at $0.22/AA task — the new paid value anchor) · **Gemini 4 Argon is now ZDR/not trained** (the old Contributor warning is withdrawn) · **Step 5 back to a $15 cap** (4× promo ended) · **Space Bunny / LongCat 2.5 Preview Free removed** · OpenCode v2.1.4 / OmO 5.1.48. **Analyses: [India availability](./analysis/14-india-availability.md) · [Go vs direct](./analysis/12-opencode-vs-direct.md) · [best-value plans](./analysis/13-best-value-coding-plans.md).**
> **Oct 16:** +Gemini 4 Argon (AA 53 (v4.3.2)) · Step 5 free→paid · +Beam Free · Zen free twins (DeepSeek/GLM) · Grok 4.6 / Kimi K2.6 / MiniMax M2.7 removed · v2.0.31 migration.
> **Oct 13:** +Claude Haiku 5.5 · +Step 5 Preview Free · DeepSeek cap $60→$80 · Space Bunny free→paid.

This repo answers eight questions with evidence, not vibes:

1. Which models are on OpenCode Go?
2. How good is each one — across benchmarks, independent labs, HuggingFace, and real user feedback?
3. Which model is best for each specific task (backend, frontend, DB, integrations, agentic deploy, git, visual QA, image analysis, planning, hardware/ROM/general intelligence)?
4. How long can you program continuously before limits bite?
5. What is the best intelligence-per-dollar overall and per task?
6. What are the "pay a little more → huge intelligence jump" tiers?
7. **Is Go worth it versus paying each provider directly?**
8. **Which plans actually work from India — signup, phone, payment and model access?**

---

## TL;DR — the answers

### 1. The roster (API-32 / docs-32, Dec 6, 2026 — +MiniMax M4, +GLM-5.4, +SubQ Savant 1.4 Free, +Beam Contributor; Hy4 flash paid; −Kimi K2.7 Code, −HungerG Free)
**Qwen4 Max** · **MiniMax M4 (NEW Dec 3)** · Kimi K3.1 Pro ($60) · Gemini 4 Argon ($15 cap, list) · **GLM-5.4 (NEW Dec 3)** · Grok 4.7 · GLM-5.3/5.3-Flash · GPT 6 Luna, GPT 5.6 Luna · Claude Haiku 5.5 · Kimi K3 · DeepSeek V4.1 Flash/V4 Pro · MiMo-V2.6-Pro/Flash · MiniMax M3.1 Flash, MiniMax M3 · Qwen3.8 Max/Flash, Qwen3.7 Plus · LongCat-2.5 paid · Hy4 (GA), Hy4 preview, **Hy4 flash (paid Nov 30)**, Hy3 · Muse Spark 1.3/1.2 Contributor · Step 5 (re-released Nov 30) · **free:** **SubQ Savant 1.4 Free (NEW Dec 6)**, Beam Contributor (trains), Hy4 Flash Free (Zen), Iceman Contributor Free (trains). **Removed:** Kimi K2.7 Code (Dec 1), HungerG Free (page-silent), LongCat-2.0, GLM-5.2, LongCat 2.5 Free, GLM-5.3-Flash Free. History: Space Bunny, Grok 4.6, Kimi K2.6, MiniMax M2.7, DS V4 Flash, MiMo-V2.5/-Pro, M3.1 Flash Free.
Plans: **Go $10/mo**, **Go Plus $40/mo**, **Go Teams $20/member/mo** (2-member minimum — $40/mo; +$5 per model cap). **One shared allowance across the paid models**, normalized per model (each limit = solo-usage coverage); 5h = 20% of monthly, weekly = 50%, monthly = 100% of the shared allowance. → [Full details](./analysis/01-go-roster-and-limits.md)

### 2. Best models overall
| | Winner | Why |
|---|---|---|
| **Highest intelligence on Go** | **Gemini 4 Argon** (AA 51) | The **v5.0.2 ceiling** — K3.1 Pro and MiniMax M4 (47) are #2, Qwen4 Max (43) #3; 1M ctx, vision, **~209 measured req/mo**, **55-day retention** |
| **Best independent agentic coder** | **Gemini 4 Argon** (AA 51) | Vals Dec 3: **67.37% (#6 overall, #1 Go)**, 45 min/test; ~209 req/mo, **55-day retention (not ZDR)** |
| **Best privacy-safe intelligence** | **Kimi K3.1 Pro** / **MiniMax M4** (both AA 47, 0-day, not trained) | K3.1 Pro: $60 cap, ~739 req/mo, 1M ctx, max effort. M4: $15 cap, ~951 req/mo, 1M ctx, 150 tok/s — the value pick. MiMo-Pro (30) is the cheap ZDR reasoning tier |
| **Best marathon / 1M-context** | **Kimi K3.1 Pro** (AA 47) / **MiniMax M4** | K3 lineage: SWE-Marathon 42.0, FrontierSWE 81.2, OSWorld 84.8; 3.1 adds 1M ctx + vision. M4 is the higher-capacity 1M alternative |
| **Best visual/OS agent** | **Qwen3.8 Max** (AA 34, 0902 snapshot) | **#1 model in the world on OSWorld 86.1**; LMArena Vision **#9** (corrected Oct 25) |
| **Best daily driver at volume** | **DeepSeek V4.1 Flash** (AA 32 — the catalog SKU is literally “DeepSeek V4.1 Flash 1017”) | 177.3 tok/s, native vision, **45,382 measured req/mo** ($100 cap; **$0.002204/req pinned** Dec 6 pull), **10× multiplier** — free twin on Zen |
| **Best paid value workhorse** | **MiniMax M4** (AA 47) | **~951 measured req/mo**, 150 tok/s, $1.74/AA task, **2,981 pts/$**, Vals 61.65% — the premium capacity anchor. M3.1 Flash remains the cheap-volume pick (AA 29, 4,801 req/mo, 6,961 pts/$) |
| **Best free coder** | **DeepSeek V4.1 Flash Free / Hy4 Flash Free** (zero-retention), **SubQ Savant 1.4 Free** (no training, but retained) | $0/req free floor. Beam Contributor now trains; GLM-5.3-Flash Free and HungerG Free are gone |
| **Best free agentic bulk** | **SubQ Savant 1.4 Free** | 4M-token context, free with a daily request limit; no training but retained/reviewed. Beam Contributor (AA 18) is the faster free lane but now trains |
| **Best subagent / quick-task** | **Claude Haiku 5.5** (AA 37) | Fastest Claude, 1M ctx; the strongest cheap-lab model on v5.0.2 |

→ [Full benchmark dossier](./analysis/02-benchmarks.md)

### 3. Best model per task (Go roster)
| Task | Best on Go | Value pick |
|---|---|---|
| Backend / API / refactors | **Kimi K3.1 Pro** (hard/marathon) / DeepSeek V4.1 Flash (daily) | MiniMax M4 / M3.1 Flash |
| Frontend / UI | Muse Spark 1.3 | GLM-5.3-Flash |
| Database / SQL | GLM-5.3 (GLM-5.2 lineage won Spider 2.0-Lite) | MiniMax M4 / M3.1 Flash |
| Integrations / auth / webhooks | Kimi K3.1 Pro / Hy4 preview (Toolathlon 74.1) | DeepSeek V4.1 Flash |
| Agentic terminal / DevOps / git / deploy | **Gemini 4 Argon** (Vals #1 Go) / Kimi K3.1 Pro / MiniMax M4 | DeepSeek V4.1 Flash |
| Long-horizon autonomy | Kimi K3.1 Pro / MiniMax M4 | Step 5 (AA 40) / DeepSeek V4.1 Flash |
| Visual QA / Playwright | **Qwen3.8 Max (OSWorld #1 worldwide)** | Qwen3.8 Flash |
| Image / OCR / Arabic docs | Qwen3.8 Max | Qwen3.8 Flash / DeepSeek V4.1 Flash |
| Planning / architecture | **Kimi K3.1 Pro (47)** / Gemini 4 Argon (51, 55-day) | MiniMax M4 / M3.1 Flash |
| Debugging / RCA | Kimi K3.1 Pro / Grok 4.7 (edge cases) | DeepSeek V4.1 Flash Free / GLM-5.3-Flash |
| Long context (huge repos/logs) | Kimi K3.1 Pro (1M) / DeepSeek V4.1 Flash (cheapest cache) | DeepSeek V4.1 Flash Free |
| Bulk edits / tests / explore | MiniMax M3.1 Flash / Claude Haiku 5.5 | DeepSeek V4.1 Flash Free (AA 32 at $0) |
| General intelligence / research | Gemini 4 Argon (51) / Kimi K3.1 Pro (47) | MiniMax M4 / M3.1 Flash |
| Data / ML notebooks | Kimi K3.1 Pro / MiniMax M4 | DeepSeek V4.1 Flash |
| **Systems: overclock / ROM / drivers / homelab** | Kimi K3.1 Pro / Grok 4.7 | DeepSeek V4.1 Flash + frontier for brick-risk steps |
| Voicebot / realtime telephony | DeepSeek V4.1 Flash (integration/debug loops) | MiMo-V2.6-Flash |

→ [Full task playbook + routing for this machine](./analysis/03-task-playbook.md)

### 4. How long can you program continuously?
Measured from **your actual history** (12,973 requests on DeepSeek V4.1 Flash @ max, Sep 15–Oct 1). The fresh v2 DB (Oct 25: 8.2k in / 1.25k out / 153k cache per request) is within ~5% of the frozen profile:

| Window | Your peak | Cap | Used |
|---|---|---|---|
| 5-hour rolling | $5.99 | $20 | **30%** ← why it "feels unlimited" |
| 7-day rolling | $24.77 | $50 | **50%** |
| Monthly pace | ~$45–73/mo | $100 | **under cap except crunch months** |

At the **measured fleet profile** (3,272 input + 212,380 cache + 816 output per request; provider-side logs, Go account + all machines, **38,541 requests/30d — Dec 6 pull**; the frozen heavy mix 7.8k/146k/1.1k remains the conservative secondary, labeled history), DeepSeek V4.1 Flash gives **~45,382 requests/month** (32,607 at the heavy mix; **$0.002204/req pinned at 35.2% peak**), not the ~216,500 the Console estimate implies (43,300/5h; your requests are several× heavier). Premium models at the measured profile: **Kimi K3.1 Pro ~739/mo** (the $60 cap), **MiniMax M4 ~951/mo**, Kimi K3 ~149, Grok 4.7 ~128, Qwen3.8 Max ~232, Qwen4 Max ~443, GLM-5.4 ~237, Step 5 ~562, **GLM-5.3 ~3,155 (20× — bulk lane since the $200 cap)**, **Gemini 4 Argon ~209 (55-day retention)**, **MiniMax M3.1 Flash ~4,801**.
**Cheat code:** DeepSeek is 50% off off-peak (after ~15:30 IST + weekends) → doubles your effective cap. **Free cheat code 2.0:** **DeepSeek V4.1 Flash Free** and **Hy4 Flash Free** are zero-retention/no-training and cost nothing — an unlimited floor after caps bind. **SubQ Savant 1.4 Free** is a 4M-context no-training lane but is retained/reviewed, not ZDR. (Beam Contributor now trains; HungerG Free and GLM-5.3-Flash Free are gone.)
→ [Full limits & burn-rate analysis](./analysis/04-limits-and-burn-rate.md)

### 5. Intelligence per dollar
| Metric | Winner |
|---|---|
| AA points per limit-$ | **Muse Spark 1.3 Contributor — 40,430** (privacy caveat: trains) |
| Best free (zero-retention/no-training) | **DeepSeek V4.1 Flash Free + Hy4 Flash Free at $0/req**; **SubQ Savant 1.4 Free** is no-training but retained |
| Best sustainable paid | **DeepSeek V4.1 Flash — 14,522 pts/$** (AA 32 — the served 1017 checkpoint), **45,382 measured req/mo** |
| Best paid quality/value | **MiniMax M4 — 2,981 pts/$**, AA 47, **~951 measured req/mo**; M3.1 Flash is the cheap-volume pick (6,961 pts/$, AA 29, 4,801/mo) |
| Best premium capacity | **MiniMax M4 — ~951 req/mo**, AA 47, $15 cap; K3.1 Pro ~739/mo at the $60 cap |
| Highest intelligence on Go | **Gemini 4 Argon — AA 51** (709 pts/$, **~209 req/mo**, 55-day retention); K3.1 Pro / M4 #2 at 47 |
| Worst value on Go | Grok 4.7 (298 pts/$), Kimi K3 (169) — ~128–149 req/mo |

*(All AA = v5.0.2; pts/$ = AA ÷ measured-profile $/req. The old v4.3.2/v5.0.1 figures are kept as labeled history in [05](./analysis/05-intelligence-per-dollar.md).)*

**The cheap tier changed shape:** **Step 5 was re-released on Nov 30 and re-scored 40** — it left the cheap tier. MiniMax M3.1 Flash = 29; Qwen3.8 Flash / GLM-5.3-Flash / GPT 6 Luna = 28; MiMo-Flash = 27 — within ±3 pts = measurement noise. Pick on capacity/price/speed/privacy, not AA. Above that, the jump from DeepSeek (32) to the 35–47 tier costs **≈1.3–53× per request**. The big exceptions: **MiniMax M4** (+15 AA, ~951 req/mo, $15 cap), **Argon** (+19 AA, ~209 req/mo, 55-day retention), **K3.1 Pro** (+15 AA, ~739 req/mo, 0-day), and the **free floor** (DS + Hy4 Flash Free at $0; SubQ no-training but retained). Beyond Go, Claude Fable 5.2 leads at **65** (Vals Dec 3 70.06% #1) with **Gemini 4 Neon 62** and **GPT-6.2 Astra 62**; Claude Opus 5.5 is **AA 59** — must-not-fail only.
→ [Full value & tier analysis](./analysis/05-intelligence-per-dollar.md)

### 6. Tier structure ("pay more for a jump")
| Tier | Models | Verdict |
|---|---|---|
| **T0 Free** | **DeepSeek V4.1 Flash Free, Hy4 Flash Free (both zero-retention), SubQ Savant 1.4 Free (no training, retained)**, Beam Contributor (trains), Iceman (trains), Flint 40B (may train), MiMo-Flash Free, Nemotron free, Big Pickle | Unlimited-ish while windows last; only the zero-retention lanes can carry real work |
| **T1 Workhorses** | DeepSeek V4.1 Flash, **MiniMax M4**, MiMo-V2.6-Flash, **MiniMax M3.1 Flash**, **GLM-5.3 ($200 cap, 20× — bulk AA-32 lane)**, GLM-5.3-Flash, Muse Spark*, LongCat-2.5 paid, Hy3, Qwen3.8 Flash, Claude Haiku 5.5, Step 5 (AA 40), Hy4 GA, Hy4 flash | Drive 90% of work here. *Muse trains on data |
| **T2 Premium** | MiMo-V2.6-Pro, **Gemini 4 Argon ($15 cap, 55-day, ~209/mo)**, **Kimi K3.1 Pro ($60 cap, ~739/mo)**, **GLM-5.4**, Qwen4 Max, GPT 6 Luna, GPT 5.6 Luna, Hy4 preview | Best quality/call: planning (non-client), hard debug, OCR verify |
| **T3 Rations** | Kimi K3, Qwen3.8 Max, Grok 4.7, GLM-5.3 (bulk) | The hard 5% where a specific strength matters |
| **T4 Beyond Go** | Claude Fable 5.2 (65, board leader, Vals Dec 3 70.06% #1) + Neon 62 frontier entry, **GPT-6.2 Astra (62, new #2)**, Opus 5.5 (59), GPT-6 Astra (57, earlier), Muse Wonder Full (50) | Copilot/Zen; must-not-fail only |

**Go Plus ($40):** 2×–8× limits. Great for the $15 rations (4×: Argon $15→$60, M4 $15→$60, GLM-5.4 $15→$60, Step 5 $15→$60), K3.1 Pro ($60→$120, 2×), M3.1 Flash ($20→$80, 4×); decent for DeepSeek V4.1 Flash (2×, $100→$200); poor for MiMo-Flash/Muse Spark (2×). **Go Teams ($20/member, 2-member minimum — $40/mo; the second seat covers the next member at no extra charge)** adds $5 per model cap per member (Extra Usage on by default). For a DeepSeek-heavy workflow, **Go + $30 Zen overflow beats Go Plus**.

### 7. Go vs going direct
Go's per-token prices are essentially the **same as direct** for almost every model. What $10 buys is **one shared allowance with per-model normalization** — each model's $15–$200 limit is **solo-usage coverage** (a 1.5×–20× multiplier vs the $10 price: 20× = solo GLM-5.3 coverage, 10× = solo DeepSeek coverage), and mixing models draws from the same pool proportionally — the pools are **not** additive. **Go wins** when your usage concentrates on a high-multiplier lane (GLM-5.3 20×, DeepSeek 10×, MiMo-Flash/GLM-Flash/Hy4 GA 6×); **direct or a specialist plan wins** below the single-model break-even or when you need provider features. Break-even at the Dec 6 measured profile: **K3.1 Pro 123 req/mo · Argon 139 · MiniMax M4 634 · Qwen4 Max 295 · GLM-5.4 158 · GLM-5.3 158 · Step 5 374 · Grok 85 · M3.1 Flash 2,400 · DeepSeek 4,538** (be = 10/$/req). → [Full per-model break-even](./analysis/12-opencode-vs-direct.md)

### 8. India availability — and the best-value plans
**OpenCode Go is the only plan with documented UPI** (pay with credit supported), no phone gate, and API-32 / docs-32 models behind one key — the clear India-first buy. **StepFun Step Plan** is the raw-value wildcard (verify credits), **Z.ai Lite** the GLM second-pool play (Go's $200/20× cap leads), **Xiaomi Lite** the cheap MiMo entry, **Kimi Code** the K3.1 Pro subscription, **MiniMax M Plan** the opaque one. **Alibaba Token Plan (Singapore-only) and Meta Muse Code (US-first) are blocked from India.** → [India matrix](./analysis/14-india-availability.md) · [Best-value plan ranking](./analysis/13-best-value-coding-plans.md)

| # | Plan | Price | Req/mo, measured profile (verified model) | India |
|---|---|---|---|---|
| 1 | **OpenCode Go** | **$10** | 739 K3.1 Pro · 209 Argon · 951 MiniMax M4 · 443 Qwen4 Max · 237 GLM-5.4 · 3,155 GLM-5.3 · **45,382** DeepSeek | 🟢 **UPI** |
| 2 | StepFun Step Plan Pro | $29 | ~45,000 Step 5 *if credit math holds* | 🟢 Stripe |
| 3 | Z.ai GLM Coding Plan Lite | $18 | 1,319 GLM-5.3 peak / 2,639 off-peak | 🟢 Card/PayPal |
| 4 | Xiaomi MiMo Token Plan Lite | $6 | 3,173 Flash / 1,218 Pro | 🟢 Overseas email + Waffo |
| 5 | Kimi Code Plus | $19 | Opaque (K3.1 Pro included) | 🟢/🟡 Card |
| 6 | MiniMax M Plan Go | $22 | Opaque (1×/3×/7.5×) | 🟡 Stripe |
| — | Alibaba Token Plan | $6/20k·$10/45k·$18/80k·Pro $43/200k | — | 🔴 Blocked |
| — | Meta Muse Code | $5–200 | — | 🔴 Blocked |

*Go figures are measured-profile capacity (provider-side logs); competitor plan figures are heavy-mix credit-math estimates from [13](./analysis/13-best-value-coding-plans.md) — compare across rows only as an approximation.*

---

## The recommended setup

```jsonc
// OpenCode v2.4.5 (this machine runs v2.4.5; OmO 5.1.99; dual-host PAUSED). The same model IDs work on v1.19.6.
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode-go/deepseek-v4.1-flash",
  "small_model": "opencode-go/mimo-v2.6-flash",
  "agent": {
    "plan":    { "model": "opencode-go/gemini-4-argon" },    // 55-day retention, ~209 req/mo — non-client only; or kimi-k3.1-pro (AA 47, ~739/mo, 0-day)
    "explore": { "model": "opencode-go/claude-haiku-5-5" },  // free lane alt: opencode/hy4-flash-free
    "build":   { "model": "opencode-go/deepseek-v4.1-flash" },
    "value":   { "model": "opencode-go/minimax-m4" }
  }
}
```

**India settings:** pay Go/Plus with **UPI** (card/Link/Alipay/WeChat also listed; top-ups add 4.6% + $0.31). In Go's model settings set **DeepSeek → Regions = Global** (the default allowed regions are Europe & US). Enable **"Allow paid endpoints that train on request data"** only for Muse Spark on non-client work — leave it off everywhere else.

Free-tier routing note: `opencode/deepseek-v4.1-flash-free` and `opencode/hy4-flash-free` are zero-retention/no-training free models that keep working after Go limits — use them as the bulk/free floor. `opencode/subq-savant-1.4-free` adds a 4M-token context but is retained/reviewed, not ZDR. (Beam Contributor now trains; HungerG Free and GLM-5.3-Flash Free are gone.)

Escalate per task: `MiniMax M4` (premium value, AA 47) · `Kimi K3.1 Pro` (hardest 5%, privacy-safe, 1M ctx) · `Qwen3.8 Max` (visual QA) · `Gemini 4 Argon` (planning/agentic non-client work, 55-day retention, ~209/mo) · `GLM-5.3` (bulk AA-32 lane, 20×) · `Muse Spark 1.3` (design/general, non-client) · `MiMo-V2.6-Pro` (hard reasoning, cheap) · Copilot `Opus 5.5` / `GPT-6.2 Astra` (must-not-fail).
→ [Full configs + workflow](./analysis/07-recommended-config.md)

---

## Files

| File | Contents |
|---|---|
| **[opencode-go-analysis.html](./opencode-go-analysis.html)** | Interactive single-page report: searchable/sortable tables, charts, all tiers (start here) |
| [analysis/01-go-roster-and-limits.md](./analysis/01-go-roster-and-limits.md) | Roster, plans, exact pricing/limit mechanics, free models, roster history |
| [analysis/02-benchmarks.md](./analysis/02-benchmarks.md) | Every model's benchmarks (AA v5.0.2, SWE-bench, Terminal-Bench, OSWorld, LMArena, MMLU/MLE…) with sources and confidence ratings |
| [analysis/03-task-playbook.md](./analysis/03-task-playbook.md) | Best model per task + personalized routing for this machine's projects, privacy and contract constraints |
| [analysis/04-limits-and-burn-rate.md](./analysis/04-limits-and-burn-rate.md) | Your measured usage, per-model capacity at your token profile, continuous-hours math, off-peak strategy, Go Plus math |
| [analysis/05-intelligence-per-dollar.md](./analysis/05-intelligence-per-dollar.md) | Value tables, AA points/$, cognitive throughput, tier structure, jump economics, Go vs BYOK |
| [analysis/06-free-models-and-privacy.md](./analysis/06-free-models-and-privacy.md) | Data policies (training/retention) per route, free models, local LLM options |
| [analysis/07-recommended-config.md](./analysis/07-recommended-config.md) | Copy-paste configs (v2-first, v1 notes), role matrix, workflow patterns |
| [analysis/08-oh-my-opencode.md](./analysis/08-oh-my-opencode.md) | Oh My OpenCode guide: agents, categories, hooks, loops + **Go model map for very heavy work** |
| [analysis/09-opencode-v1-vs-v2.md](./analysis/09-opencode-v1-vs-v2.md) | v1 vs v2 differences, pros/cons, migration checklist, OMO compatibility **(archived)** |
| [analysis/10-plugins-and-stacks.md](./analysis/10-plugins-and-stacks.md) | Best plugins, ranked MCPs, skills/rules, 3 copy-paste stacks, anti-recommendations |
| [analysis/11-amazing-additions.md](./analysis/11-amazing-additions.md) | Personalized power-ups: Azure autonomy, browser/RPA, memory, safety, scheduler, voicebot, OCR |
| **[analysis/12-opencode-vs-direct.md](./analysis/12-opencode-vs-direct.md)** | **NEW — per-model Go vs direct break-even, multipliers, privacy/features** |
| **[analysis/13-best-value-coding-plans.md](./analysis/13-best-value-coding-plans.md)** | **NEW — best-value coding plans ranked, plan math, decision table** |
| **[analysis/14-india-availability.md](./analysis/14-india-availability.md)** | **NEW — India matrix: signup, phone, payment, model access + pre-payment checklist** |
| **[analysis/15-all-token-plans.md](./analysis/15-all-token-plans.md)** | **NEW — every token plan compared (Copilot, Claude, ChatGPT, Gemini, Cursor, Windsurf, Kiro, Chinese + aggregators), best deals ranked** |
| **[analysis/16-cursor-windsurf-ide-plans.md](./analysis/16-cursor-windsurf-ide-plans.md)** | **NEW — Cursor/Windsurf/Kiro/IDE tools deep-dive: pricing, India availability, OpenCode compatibility** |
| [RESEARCH-GUIDE.md](./RESEARCH-GUIDE.md) | How this was researched and how to update it |
| [METHODOLOGY.md](./METHODOLOGY.md) | The rigor pipeline: research waves, source hierarchy, calibration, QA gates, deployment |

---

## New: Dec 7 — LucentraCode vs OpenCode Go (switch decision)

- **The headline is a contradiction.** Lucentra's marketing `/pricing` says $10 Observer includes **$3,000 of DeepSeek V4.1 Flash / GLM-5.3 Flash**; the live platform Observer card says **~$40 GLM-5.3 Flash** and **“Varies” DeepSeek**. Same plan, same day: **75× gap**. Kimi K3 goes $3,000 → ~$400 on upgrade. Some Observer cells exceed the $200 pool.
- **The only verified number is the 20× pool:** $10→$200, $20→$400, $40→$800 (India Observer: **₹189/7d + 18% GST with a $40/week pool**). No token conversion is published; the CLI reports a percentage.
- **Common-model math on the pool 1:1:** Lucentra is **2× Go on DeepSeek, 3.3× on GLM-5.3 Flash and K3.1 Pro, 10× on M3.1, 13.3× on Argon/Haiku/Luna**, tie on GLM-5.3 — not the marketing 30×–50×. On the live platform card, GLM-5.3 Flash is **0.67× Go** and DeepSeek is opaque.
- **Capacity vs your measured month (38,541 req):** Go DeepSeek covers **1.18×** (45,382 req/mo); pool 1:1 covers **2.35×**; marketing covers **35.3×**. Go GLM-5.3 Flash covers 0.21×; pool 0.71×; marketing 10.7×. Switch buys headroom/frontier, not a current fix.
- **Privacy/ops:** no ZDR; training permitted by policy; own OpenCode fork, but its gateway is **OpenAI-compatible and usable from upstream OpenCode 2.4.1** (measured, §11); no BYOK/public API docs; server-side Smart Auto routing with no attestation; no 5h/weekly sub-limits; non-refundable; 0 HN/Reddit/PH reviews, ~353 npm downloads/month, ₹10,000 paid-up company, no public source repo.
- **Hands-on (Dec 7):** the gateway works from upstream OpenCode via `@opencode/ai/providers/openai-compatible`. Measured limits: **32,768 output tokens/request**, concrete `<prefix>/<model>` IDs only (aliases fail `503 pricing_unavailable`), and **1/3/6 parallel requests** on Observer/Operator/Obsessed. Observer’s single slot collides with OpenCode’s hidden `title`/`summary`/`compaction` requests; route those agents to another provider or use Operator/Obsessed. Observed stale reservations (`inflight_requests=1`) can block Observer until the gateway’s TTL clears; a **fresh API key does not reset** usage/concurrency (account-wide). The gateway’s `/v1/me/usage` enforces a **$1.00 internal cost meter** (2.88% used after 173 requests), not the advertised $200 pool — a **200× gap**. End-to-end `opencode run --model lucentracode/cb-deepseek-v4.1-flash` returned **OK** with no leaked reservation. Integration notes → **[analysis/17 §11](./analysis/17-lucentra-vs-opencode.md#11-hands-on-addendum-dec-7-2026--upstream-opencode--the-lucentracode-gateway)**.
- **Advertised vs enforced (dashboard confirmed):** **173 requests / 2.88% / $0.02878** before the sweep → **231 / 4.14% / $0.04137 / 0 in flight** after. At the confirmed `$0.000179/request` real-session average, **$1 covers ~5,600 requests**; the advertised **$200 would cover ~1.1M**. The dashboard calls the $1 an “internal model-cost allowance, not an invoice.” That is a **200× gap** on the only user-facing meter. Details → **[analysis/17 §11.6](./analysis/17-lucentra-vs-opencode.md#116-advertised-vs-enforced-the-200-pool-vs-the-100-meter)**.
- **Internal vs official list vs Go:** the $1 internal meter is **not** $1 of official API cost. The same 231 requests cost **$0.04137 internal**, **$0.568–$1.288 at official list** (13.7–31.1×), and **$0.028–$0.064 at wholesale `min_ask`** (~1×). Direct DeepSeek $10 buys ~**1,800–4,000** requests at this profile; the $1 meter buys **5,583**. Go’s measured DeepSeek cap covers **~45,382/month** — **~8.1×** the $1 meter. Details → **[analysis/17 §11.7](./analysis/17-lucentra-vs-opencode.md#117-is-the-1-internal-meter-equal-to-1-of-api-list-cost)**.
- **Value lab (measured medians):** highest multiplier **Kimi K3 58.8× / GLM 5.3 52.5×**; max usage **DeepSeek / GLM 5.3 / Smart Auto / MiniMax / GLM Flash ~100k req/$1**; best balance **GPT 6.1 Terra** (AA 51, 9,124 req/$1, 3.47s) or **Claude Sonnet 5.5** for speed (AA 55, 1.52s, 2,982 req/$1); max quality **Opus 5.5** (AA 59); max usage **DeepSeek V4.1 Flash** (use Go for bulk). Details → **[analysis/17 §11.8](./analysis/17-lucentra-vs-opencode.md#118-value-lab--highest-multiplier-maximum-usage-best-balance)** · **[value table](./analysis/benchmarks/lucentracode-2026-12-07-value.md)**.
- **Recommended benchmark (17 models, 3 passes, Observer, Dec 7):** medians — Claude Haiku 5.5 **1.15s total / 87.8 tok/s**; Sonnet 5.5 1.52s; Opus 5.5 1.53s; DeepSeek V4.1 Flash 1.90s / 67.3; MiniMax M3.1 Flash 2.03s; Smart Auto 2.20s (routes to `cb/minimax-m3.1-flash`); GPT 6.1 Terra 3.47s; GPT 6 Astra 4.41s (range **3.92–17.91s**); GPT 6 Luna 9.90s (range **9.33–20.50s**). All 17 returned 200 in every pass. The 3 passes added **53 requests / $0.011298 / 1.13 pp**. Table → **[analysis/benchmarks/lucentracode-2026-12-07-recommended-median.md](./analysis/benchmarks/lucentracode-2026-12-07-recommended-median.md)**.
- **Verdict: do not switch.** Keep Go $10. At most buy **one India Observer week (₹189 + GST ≈ ₹223)**, cancel auto-renew immediately, pin a model, and measure `lucentracode usage` + the routed-model header on non-sensitive code. Details → **[analysis/17-lucentra-vs-opencode.md](./analysis/17-lucentra-vs-opencode.md)** · **[site tab](./opencode-go-analysis.html#lucentra)**.

## New: Dec 6 refresh — MiniMax M4, K3.1 Pro $60, Argon $15, Step 5 40, usage re-pull

- **Usage re-pulled (Dec 6, window Nov 6–Dec 6): 38,541 requests / $81.34 list / 30d** (DeepSeek 35,884 / $79.07; Muse Spark 2,596 / $2.26; GPT-6 Luna 61). **DS $0.002204/req pinned at 35.2% peak → 45,382 req/mo**; fleet triple **3,272 input / 816 output+reasoning / 212,380 cache-read**. **Period Nov 24→Dec 24: meter 13.0% ($7.81/$60), weekly 12.6% ($3.78/$30), 5h 0.2% ($0.02/$12); MTD 5,041/$12.71.** Single account. Local supplement (this box only, not mixed in): 849 Go DeepSeek + 69 free DeepSeek requests.
- **MiniMax M4 joined Go (Dec 3): AA 47, $0.80/$3.10/$0.05, $15 cap → ~951 measured req/mo, 2,981 pts/$, Vals 61.65%.** 2.7T/66B active, 1M ctx, 150 tok/s, 63.3s TFAAT. It ties K3.1 Pro on AA and gives ~4.5× Argon’s capacity — the new premium value anchor.
- **GLM-5.4 joined Go (Dec 3): AA 42, $1.40/$4.40/$0.26, $15 cap → ~237 req/mo.** 1M ctx, text/image/video; capacity-poor next to Qwen4 Max (AA 43, ~443/mo), so it is a niche pick, not a driver.
- **Kimi K3.1 Pro cap $15 → $60** — the console and API now agree; the old contradiction is resolved. At $0.08119/req (frozen 12,004 cache-write) → **~739 req/mo**, 579 pts/$, break-even 123.
- **Argon’s 50%-off promo ended Nov 30:** list $4/$20/$0.20 at a **$15 cap** → **~209 req/mo** (was 851 at $2/$10 and $30). It remains the AA 51 ceiling and Vals #1 on Go (67.37%, #6 overall), but it is now a low-capacity luxury lane.
- **Step 5 re-released Nov 30 and re-scored AA 40** (was 29): 1M ctx + vision, 117 tok/s, $1.48/AA task, $15 cap → ~562 req/mo. The API now marks the SKU proprietary — re-verify the old open-weights claim.
- **Roster 32:** +SubQ Savant 1.4 Free (Dec 6 beta; 4M ctx; no training but retained), +Beam Contributor (Dec 1; replaces Beam Free and **now trains**), Hy4 flash free→paid ($100 cap, AA 24, 91k req/mo); **−Kimi K2.7 Code (Dec 1), −HungerG Free (page-silent)**.
- **Vals Dec 3:** Fable 5.2 **70.06% #1**; Neon 69.23%; GPT-6.2 Astra 66.36%; Wonder Full 64.67%; Qwen4 Max **61.66%**; MiniMax M4 **61.65%**; K3.1 Pro **60.88%**; DS 59.66%; GLM-5.3 58.40%; Hy4 57.87%; Step 5 53.06%; Beam 41.60%. Argon 67.37% (#6 of 45).
- **Telemetry (week to Dec 6):** DeepSeek **187T** (+2%), Hy4 flash **19T** (−74% after going paid), seaglass-alpha 5.8T (+291%), Muse Spark 4.1T (−10%), GLM-5.3-Flash 3.6T (−9%), MiMo-Flash 3.1T (+12%), Beam 2.5T (−51%), iceman 2.4T (+32%), GLM-5.3 2T (−30%), **SubQ 1.4T (new)**.
- **Tooling:** OpenCode **v2.4.5** (Dec 4; machine now v2.4.5), OmO **5.1.99** (Dec 5, senpi 2026.12.5), v1 **1.19.6**; dual-host PR #9391 still open (updated Nov 19) — paused.

## Nov 27 refresh (history — superseded Dec 6) — AA v5.0.2, 38,901-req re-pull, roster deltas, new period

- **Usage re-pulled (Nov 27, window Oct 28–Nov 27): 38,901 requests / $78.31 list / 30d** (DS $0.002144/req pinned at 33.2% peak → **46,642 req/mo**; fleet triple 3,250/800/207,357; write 5k/req except Kimi K3.1 Pro frozen 12,004 + GPT 6 Luna frozen 3,248). **Nov 26 peak-heavy watch** (keep daily blends separate). **New period Nov 24→Dec 24: meter 3.62% ($2.17/$60, resets Dec 24), MTD 1,096/$3.54, single account.** Meter-bug **anomalyco/opencode#43032 CLOSED not-planned** — old "flagged" wording is closed-unresolved history.
- **AA v5.0.1→v5.0.2** (Nov 24 re-baseline): Argon 50→**51**, K3.1 Pro 46→**47**, Haiku 36→**37**, DS 33→**32** (catalog SKU still DeepSeek V4.1 Flash 1017), Q3.8 Flash 29→**28**; **Neon 62** frontier entry. Vals **Nov-21 repriced full set (Fable 5.2 70.06% #1)**. TB v4.1: **DS 38.5%, Hy4 37.9%, GLM-Flash 37.0%**.
- **Roster deltas:** **−LongCat-2.0 (Nov 22), −GLM-5.2 (Nov 19), −LongCat 2.5 Free; +LongCat-2.5 paid ($60/11,400-5h/China-hosted), +HungerG Free (Nov 24, no training)**; counts **API-31/docs-30/console-32-stale**. **K3.1 Pro $15-held** ($60-API-contradiction footnote, do not publish $60). New decision/embedding SKU section in [01](./analysis/01-go-roster-and-limits.md); pay-with-credit + OpenClaw/jcode notes. **DS ZDR → Dec 31.**
- **Value tables recomputed** on the new triple (req/mo, pts/$, be = 10/new-$/req for every row): K3.1 Pro **188**/588/125, Argon **851**/1,447/284, DS **46,642**/14,925/4,664, GLM-5.3 **3,227**/516/161. Cheap tier re-derived (Q3.8 Flash drops to 28-tier; DS 32; Haiku 37 best cheap lab).
- **Free floor:** DS + Hy4-flash (+HungerG) — GLM-5.3-Flash Free page-silent removed; LongCat free→paid; Tidepool/Seaglass/Iceman-Free training warnings. **Argon Nov-30 discount-expiry use-or-lose (Dec-1 time-bomb).**
- **Tooling: OpenCode v2.4.2 latest (machine v2.4.1), OmO 5.1.84, dual-host PAUSED** (#9391 correct repo: code-yeongyu/oh-my-openagent).

## New: Nov 18 refresh (history — superseded Nov 27) — usage re-pull, GLM-5.3 caps, Argon 55-day, M3.1 Flash Free deprecated

- **Usage re-pulled (Nov 18): 35,013 requests / $73.41 list / 30d** (both Go accounts; DS $0.00210/req at 28.7% peak → **47,619 req/mo measured**; fleet triple 3,457/799/198,806). **Nov 17 = new #1 day: 9,320 req / $18.70** (beats Nov 9's 6,819/$10.33); Nov 18 partial (2,700/$10.73) is peak-heavy — kept as a separate blend. MTD 31,752/$65.93. **frisky.business.now access ended Oct 31** (cancelAtPeriodEnd/payment_failed) — single active account; billing $25.00 unchanged.
- **Meters (Nov 18): 5h 53.9% ($6.47/$12) · week 62.7% ($18.82/$30) · month 84.0% ($50.38/$60)**, resets Nov 24. Limit still $60 vs docs' $100 — discrepancy persists (meter/MTD-list ratio now 76%; bug anomalyco/opencode#43032).
- **GLM-5.3 caps raised ~13×: Go $200 / Plus $400 / Teams $205** — 3,331 req/mo measured (3,720 heavy), **20× multiplier** (break-even 167, 533 pts/$); console est 198→2,640/5h. Rewritten from "ration / worst value" to bulk AA-32 lane in [05](./analysis/05-intelligence-per-dollar.md) and [12](./analysis/12-opencode-vs-direct.md) (Z.ai Lite demoted to second-pool play).
- **Argon retention corrected to 55-day** (docs/go privacy table + Google-terms footnote; discount unchanged 50% off through Nov 30) — worst retention on the roster; "Argon ZDR" claims corrected everywhere; privacy-safe escalation is **K3.1 Pro (0-day, not trained)**.
- **MiniMax M3.1 Flash Free deprecated Nov 17, 2026** (PAYG deprecated-models table) — free twins are two again (DS + GLM-5.3-Flash); past-tensed everywhere. **/docs/zen/ → 301 → /docs/console/models/** — links replaced.
- **Frontier: GPT-6.2 Astra 62 (max/xhigh) is the new #2 / OpenAI ref** (Astra-57 demoted to history); GPT-6.2 Sol 57; Muse Ember 36 max / 34 xhigh noted as cheapest 36-pt context. **Vals renders server-side — "(earlier pass)" lifted**: Fable 5.2 **71.31% #1** (new leader), Carbon 70.45%, GPT-6.2 Astra 67.66% #7, Qwen4 Max 63.20% #11, DS 1017 61.26%, GLM-5.3 59.85%, Hy4 59.35%, Grok 58.62%, MiMo-Pro 57.81%, Step 5 54.76%, Haiku 54.31% #16, M3.1 Flash 53.78%, Beam 43.42%, K3.1 Pro 62.52% confirmed.
- **Tooling: OpenCode v2.3.2** (Nov 18: GPT-6.2 prompt caching on Responses routes + webfetch structured-output fix; v2.3.1: timed-out shell → background, background compaction summary, GPT-6.2 models in ChatGPT picker, plugin updates from Settings, comment-on-selection, read/glob/grep/Code-Mode shapes) · **v1.19.6** (Nov 17: v1 offers upgrade to v2.0, sessions/projects kept, v1 plugins need update). This machine still runs v2.3.0 (upgrade pending). OmO still 5.1.75; PR #9391 still open.

## New: Nov 17 late refresh — AA v5.0.1 re-baseline

- **Full AA re-baseline to v5.0.1** (v5.0 went live Oct 27, v5.0.1 Nov 3): the Go ceiling **reversed** — **Gemini 4 Argon 50** is now #1, **Kimi K3.1 Pro 46** #2, **Qwen4 Max 43** #3 — and the cheap tier compressed to **27–29** (Step 5 / M3.1 Flash / Qwen3.8 Flash 29, GLM-5.3-Flash / GPT 6 Luna 28, MiMo-Flash 27 = measurement noise). Old v4.3.2 scores are **kept as labeled history** (retired scale, never mixed in one comparison).
- **Value/capacity math re-based to the measured profile** from provider-side logs (**both Go accounts, all machines; history: 24,160 requests/30d in the Nov 17 pull — superseded Nov 18: 35,013 requests, 3,457 in / 799 out+reasoning / 198,806 cache read per request**). Headline: **DeepSeek V4.1 Flash = 47,619 measured req/mo at the 10× multiplier** (32,258 at the frozen heavy mix — kept as the conservative secondary).
- **Hy4 GA vs Hy4 preview split:** they are **separate SKUs** at identical token prices ($0.834/$2.501/$0.042) — GA carries the $60 cap (~5,088 measured req/mo on the Nov 17 basis; **4,535 on the Nov 18 basis**), preview $30 (~2,544 then; **2,268 now**).
- **Go Teams documented:** **$20/member/mo, 2-member minimum ($40/month)** — the second seat covers the next member at no extra charge; per-member limits, **+$5 on every model cap**, **Extra Usage on by default**.
- **Meter discrepancy flagged, not resolved:** the console meter shows a **$60** monthly limit while the docs list DeepSeek's cap at **$100** (known meter bug anomalyco/opencode#43032). Plan on the docs' $100; treat the meter as approximate.
- **analysis/09 (v1 vs v2) is archived** — the migration is complete fleet-wide (all machines on v2.3.0+); OmO Ultimate dual-host (PR #9391) was still unmerged as of OmO 5.1.75.
- **Site rebuilt** (`opencode-go-analysis.html`) with the re-based figures.

*Refresh-log entries below this line are dated history: the AA scores they quote are on the scale current at the time (v4.3.2 unless noted) — retired scale, kept for reference, not comparable with the v5.0.1 figures above.*

## New: Nov 17 refresh — OpenCode 2.3.0, roster 29→34 (settled at 32), DeepSeek cap $100, OmO 5.1.75

*(Correction, Nov 17 evening: the roster settled at **32** — `mimo-v2.5` and `mimo-v2.5-pro` were dropped from the live catalog the same day. Dated "34" figures below are as-published history.)*

- **This machine runs OpenCode v2.3.0** (v1 is **1.19.5**): the 2.2.x line landed ten releases in three weeks — **2.2.0** desktop plugins + per-provider cache TTLs, **2.2.1–2.2.2** `/goal` objective loops, `experimental.image_generate`, scheduled prompts, **2.2.3 Claude Code as a provider**, **2.2.4** persistent terminals + `experimental.artifacts` + **Go DeepSeek limits raised (#60625)**, **2.2.5** percentage compaction buffer (`"compaction": {"buffer": "20%"}`), **2.2.6** shared MCP connections + `opencode run -w` worktrees + `--archived`, **2.2.7** GitHub Copilot Auto + `read` negative offset, **2.3.0 background subagents by default** + quieter transcripts + MCP events + `session.fork` hook.
- **Go roster 29 → 34** (settled at **32** the same day — MiMo-V2.5/-Pro dropped Nov 17): +**Qwen4 Max** ($1.50/$4.50/$0.075, $15 cap, ~543 heavy req/mo; **AA 43 on the new v5-era board** — not comparable with our v4.3.2 column), +**Hy4** GA (same price as preview, $60 cap → ~3,900 req/mo), +**Iceman Contributor Free** (**trains on prompts/completions — never on real work**), +**LongCat 2.5 Free** (returned; ZDR/no training, China-hosted, needs Regions=Global), +**Hy4 flash Free** (ZDR/no training). **Step 5 is now listed as “Step 5 Preview”** (same $15 cap).
- **DeepSeek V4.1 Flash cap $80 → $100** (Go Plus $200): **~52,632 measured req/mo** (~32,258 heavy; was 25,484), 5h $16→$20, weekly $40→$50 — now a **10× face-value multiplier**, the biggest on Go. Off-peak doubling implies well past 50k req/mo.
- **Zen free floor upgraded:** +**MiniMax M3.1 Flash Free** — the third **zero-retention, no-training** free twin (AA 43 paid sibling, v4.3.2-era scores below), alongside DeepSeek V4.1 Flash Free (AA 39) and GLM-5.3-Flash Free (AA 42). LongCat 2.5 Free and Hy4 flash Free are ZDR too. New training/retention exceptions: Iceman Free, Inkling 2 Small Free. Crouton/Pulse Alpha Free deprecated.
- **Gemini 4 Argon 50% discount ends Nov 30** (then $4/$20/$0.20 at a $60 cap — same ~728 req/mo, 6× multiplier instead of 3×).
- **DeepSeek ZDR renewed through Nov 30, 2026** (renewed monthly — re-verify).
- **AA re-baselined to v5.0.1** (Claude Fable 5.2 leads at 65). All AA figures in this repo remain **v4.3.2-generation** and are internally comparable; cross-generation scores (Qwen4 Max 43) are flagged and excluded from pts/$. *(Superseded by the Nov 17 late refresh above — the repo is now re-based to v5.0.1, with v4.3.2 kept as labeled history.)*
- **OmO 5.1.75 (Nov 16):** accounts are open — `omo login` signs in and enables **remote sessions/devices** (thread gateway can wake a session on another device), memory sync across devices, computer-use v3 scaffolding (not user-visible yet). **OpenCode v2 dual-host is still not shipped**: PR #9391 remains open (tools/hooks + agents slices now on the branch, parity 13 live / 13 todo); OmO Ultimate stays on v1.19.5, OmO Native 5.1.75 is the v2 path.

## New: Oct 25 refresh — K3.1 Pro + M3.1 Flash, Argon privacy correction, India + plan rankings

- **Kimi K3.1 Pro joined Go (AA 55.1):** the highest intelligence ever listed on Go — 1M context, vision, Vals v2.2 **62.52%**, **$2.11 per AA task**, **$2/$10/$0.20** (cache write $2) and a **$15 cap** → **~269 heavy req/mo** (5h 54, week 134). It is a scalpel, not a driver. Upstream OmO 5.1.47 added K3.1 Pro-specific Sisyphus/Atlas prompts.
- **MiniMax M3.1 Flash joined Go (AA 43):** 112.8 tok/s, 1.35s TTFT, **$0.22/AA task**, 180M verbosity, **$0.15/$0.60/$0.015** with a **$20 cap** → **~4,975 req/mo** and **10,697 pts/$**. It dominates GLM-5.3-Flash on both price and quality at the paid tier.
- **Gemini 4 Argon correction:** the SKU is now plain **`gemini-4-argon`** (not Contributor) at **$2/$10/$0.10**, **$30 cap (50% off through Nov 30)**, ~728 req/mo. Go's privacy table documents **Not used / 0 days** — the Oct 16 "trains on your data" warning is **withdrawn**. Vals v2.2: **69.24%, #3 overall and #1 among Go models** (Sonnet 5.5 70.85 and Opus 5.5 70.18 lead).
- **Step 5 promo ended:** back to a **$15 cap** (~591 req/mo), still AA 44 and open-weight.
- **Roster removals:** **Space Bunny** and **LongCat 2.5 Preview Free** left Go. Go stayed at **29 models** that cycle (it became 34 on Nov 17, settling at 32 the same day).
- **DeepSeek 1017 checkpoint:** AA now measures **45** (169.1 tok/s, TTFT 1.18s, $0.26/task, 210M verbosity) versus 39 for the original — same Go ID and price. Keep **39 as the conservative baseline**, treat 45 as upside until routing is consistent.
- **Privacy refresh:** only **Muse Spark 1.3/1.2 Contributor** still trains. Grok/GPT/Haiku/Beam are 30-day retention, no training. DeepSeek ZDR is valid **through Oct 31, 2026**. Free-list churn: Space Bunny, LongCat 2.5, LL Alpha, Muse free and Exo are gone; **Flint 40B Free** is new (30-day + may train).
- **Benchmark corrections:** **Vals v2.2** puts Argon 69.24% (#3 overall), K3.1 Pro 62.52%, DeepSeek 1017 61.26%, GLM-5.3 59.73%, M3.1 Flash 53.78%. **LMArena Vision: Qwen3.8 is #9, not #2.**
- **This machine runs OpenCode v2.1.4** (v1 **1.19.4**): 2.1.0 Windows PTYs/todo/5-min hang fix, 2.1.2 `OPENCODE_DISABLE_FREE_MODELS=1`, 2.1.3 Bun 1.4.4 security + voice models, 2.1.4 MCP input forms, `experimental.background_compaction`, `opencode debug heap-dump`, TUI tools.
- **OmO 5.1.48 (Oct 25):** `senpi 2026.10.25-2`; **748-skill startup 83s → 1.4s**; nested task session trees. **OpenCode v2 dual-host is still not shipped** — PR #9391 is open with `mergeable_state: dirty`, last updated Oct 15.
- **Telemetry (week to Oct 25):** DeepSeek V4.1 Flash **119T** (#1, +39%), MiniMax M3.1 Flash **37T** (#2, +92%), GLM-5.3-Flash 8.9T (+69%), Muse Spark 7.6T (−76%), MiMo-Flash 7.2T (−35%), Beam 5.3T (+86%), DeepSeek 1017 1.3T new, iceman 661B new.
- **New analyses:** **[12 — Go vs direct](./analysis/12-opencode-vs-direct.md)**, **[13 — best-value plans](./analysis/13-best-value-coding-plans.md)**, **[14 — India availability](./analysis/14-india-availability.md)**, **[15 — all token plans](./analysis/15-all-token-plans.md)**. Alibaba Token Plan and Meta Muse Code are **excluded from the rankings** because they are not practically available in India. Analysis 15 extends the comparison to every subscription, credit bundle and PAYG option found across Copilot, Claude, ChatGPT, Gemini, Cursor, Windsurf, Kiro, StepFun, Z.ai, Xiaomi, Kimi, MiniMax, plus DeepSeek, Alibaba, Tencent, Zhipu, Mistral, DeepInfra, Together, Fireworks, Groq, Cerebras, AWS, Azure and Vertex.

## New: Oct 16 refresh — Argon on Go, Step 5 paid + open weights, free-model explosion, v2 migration

- **Gemini 4 Argon Contributor joined Go (Oct 13):** the AA 53 frontier model arrived at $4/$20/$0.20 with a **$60/mo cap (2× promo)**, ~728 req/mo at your profile. Highest intelligence ever on Go at the time, Vals #1 of 41 (68.9%), AutomationBench #1 (51.3%). ⚠️ The Oct 16 Contributor/training terms were **superseded on Oct 25** — the current SKU is ZDR/not trained.
- **Step 5 Preview free → paid:** now $1.00/$2.70/$0.10 with a **$60/mo 4× promo**; its free window ended Oct ~15 and **open weights shipped Oct 15** (BF16 + FP8). On Oct 25 the promo ended and the cap returned to **$15**.
- **Beam Free (Oct 12, limited time/regions):** Reflection AI's 501B/23B MoE, text-only, Apache-2.0 weights, AA 30 — 30-day retention, **no training**. Regional exclusions do **not** include India.
- **Zen free-model explosion:** **DeepSeek V4.1 Flash Free** (AA 39) and **GLM-5.3-Flash Free** (AA 42) — both **zero-retention, no training** (v4.3.2-era scores) — plus stealth models. The free floor became stronger than the paid workhorse tier was in September.
- **Roster removals:** Grok 4.6, Kimi K2.6, MiniMax M2.7 removed from Go; DeepSeek V4 Flash retired. Go was 29 models then and is 32 now (29 → 34 → 32; MiMo-V2.5/-Pro dropped Nov 17) with different composition.
- **Privacy changes:** Go docs list **Grok 4.7 at 30-day retention** (no training); Muse Spark Contributors train; Beam/LL Alpha 30-day; DeepSeek ZDR renewed **through Oct 31**.
- **v2 migration:** this machine moved to v2.0.31 (now v2.1.4). v1 is 1.19.x with explicit 1.x pinning and **session sharing discontinued**.
- **OmO 5.1.34 (Oct 16):** Gemini 4 Argon (high) inserted into `oracle` / `momus` / `plan-reviewer` chains; `omo login/logout/whoami` disabled until accounts open; senpi defaults Opus 5.5 / MiMo V2.6 Pro.

## New: Oct 13 roster refresh (Haiku 5.5, Step 5, cap changes, legacy cleanup)

- **Claude Haiku 5.5 (Oct 7, on Go at $15/mo):** Anthropic's fastest model, 1M ctx, adjustable effort, TB4.0 39.2% at max (later corrected to 35.35% max), OSWorld 2.1 72.4%. The default for explore/subagent/quick slots. 30-day retention.
- **Step 5 Preview Free (Oct 8, on Go free):** StepFun 600B/27B-active MoE, AA 44, DeepSWE 67.7, TB4.0 33.3, open weights Oct 15. The best free coder on Go while the preview lasted.
- **DeepSeek V4.1 Flash $60→$80/mo:** ~25.5k req/mo at your profile; weekly binding eased 83%→62%; monthly cap binds only in crunch months. ZDR renewed through Oct 31 ✅.
- **Space Bunny free→paid** ($0.15/$0.60, $30/mo); removed from Go on Oct 25.
- **Legacy demotion:** DeepSeek V4 Pro / V4 Flash / Vision Exp, GLM-5.2, MiMo-V2.5/Pro, Kimi K2.6 moved out of recommendations into Legacy notes.

## New: Oh My OpenCode, v1 vs v2, plugins, power-ups (Oct 1, 2026 — second wave)

- **Oh My OpenCode is now `oh-my-openagent` (OmO)**: Ultimate (OpenCode plugin), Light (Codex), Native (standalone). Sisyphus orchestrator + background agents + Ralph loops **multiply request volume 3–5×**. On Oct 25 the Go map is: **Kimi K3.1 Pro (max) as primary** (K3.1-specific prompts since 5.1.47), **MiMo-V2.6-Pro** on reasoning slots, Flash tiers on explore/librarian/quick, Grok 4.7 for consults. Three configs in `08`.
- **v1 vs v2**: v2 is a rewrite (shared server, multi-tab, synced clients) but **breaks all v1 plugins, kills LSP runtime, share removed, history migrator gaps**. OmO has no shipped v2 support — **stay on v1.19.4 for OmO Ultimate**; OmO Native 5.1.48 is the safe v2-era path. Full comparison + migration checklist in `09`.
- **Plugins**: sweet spot is 3–6 MCPs (Context7, Playwright scoped, one search MCP, grep.app, ADO, read-only DB). Standouts: OMO, dynamic-context-pruning, notify, wakatime, vibeguard, worktree/multiplexer, morph-fast-apply. Full catalog + stacks in `10`.
- **Your power-ups**: ADO MCP on `azcli` + skill → nightly build-health → browser-ops skill → failure auto-triage → PHI-safe permissions → AGENTS.md sweep → ARI/Kafka/Redis/DI skills → OMO. Full recipes in `11`.

---

## Method (short)

- **Three waves of parallel web-research agents** (roster/benchmarks/value; OmO/v1-v2/plugins/power-ups; then India availability, Go-vs-direct, and plan value) plus vendor docs, billing pages and leaderboards fetched directly. Benchmark data is the **Oct 25** pass plus **Dec 3 Vals / AA v5.0.2** updates (value math re-run on provider-side usage logs, window Nov 6–Dec 6); live docs (roster, caps, prices, privacy, restricted-model settings, tooling versions) were re-verified **Dec 6**.
- **Local calibration:** aggregate token/cost stats were computed from the local OpenCode session database (no session content, no client data). This is what makes the limit math real rather than hand-wavy.
- **Cross-checks:** every crucial number has a source URL; vendor claims are marked vs independent runs; benchmark version/harness caveats are explicit. 🟢 official · 🟡 proxy/partial · 🔴 vendor-only.
- **Privacy:** no client names, no PHI, no session content in this repo. Only aggregate usage numbers.

## Caveats

- Everything is a **snapshot** (Dec 6, 2026; AA v5.0.2; Vals Dec 3). Model rosters, prices and limits changed ~weekly in Sep–Dec 2026.
- The **local calibration data is still the Sep 15 – Oct 1 history** (primary machine's v1 DB); the Oct 25 v2 DB is a consistency check. Capacity math uses the **provider-side Dec 6 triple (3,272/816/212,380)** as primary; the frozen heavy mix is labeled history. The local machine is only ~2.4% of the account’s Go requests, so provider-side totals are the basis; local non-Go usage is reported separately.
- AA Intelligence Index is **v5.0.2** in this repo's headlines (re-based Nov 24, 2026); legacy **v4.3.2** figures are labeled "(retired scale)" and v5.0.1 kept as labeled history. Vals is **v2.2 (Dec 3 board: Fable 5.2 70.06% #1)**. Scores from different generations are not comparable.
- Vendor benchmarks are self-reported; independent coverage gaps remain (METR/Epoch have almost no Go-model data; K3.1 Pro has no Design Arena/OSWorld entry yet).
- Limits math uses **your** token profile; a lighter user gets several× more requests per cap.
- Data policies change; re-verify before sending client/PHI data. **Dec 6:** Argon is 55-day retained (worst on roster); Muse Spark Contributor, **Beam Contributor**, and Iceman Contributor Free (+Tidepool/Seaglass) train; **SubQ is no-training but retained/reviewed**; Grok 4.7 is 30-day retention; DeepSeek ZDR is renewed monthly (**through Dec 31, 2026**). Free floor: DS Free + Hy4 Flash Free (ZDR); LongCat is paid.
- India verdicts mix official docs (🟢) and community/third-party evidence (🟡). Payment methods and regional availability can change at checkout — use the 2-minute checklist in `14` before paying.
