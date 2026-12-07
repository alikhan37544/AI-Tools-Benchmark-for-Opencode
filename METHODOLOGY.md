# Methodology — How This Repo Is Researched, Verified & Deployed

> The rigor behind the numbers: every refresh of this repo follows the pipeline below. No benchmark is quoted without a version, no price without a source URL, no capacity figure without a measured token profile, and nothing ships until two independent QA gates pass.

---

## 1. Research waves (parallel, read-only)

Each refresh starts with 4–5 parallel research agents, each read-only (they never edit files) and each required to cite a source URL per claim, distinguish "page says X" from "page silent on X", and report unreachable pages explicitly:

| Wave | What it re-verifies | Canonical sources |
|---|---|---|
| **Go ground truth** | Roster adds/removals, per-model caps, token prices, privacy table, Teams/Plus terms, Console estimate tables, URL changes | `opencode.ai/docs/go/`, `opencode.ai/docs/console/models/`, `opencode.ai/inference/go/v1/models` (model-list JSON), `opencode.ai/console/go`, `julien.cloud/opencode-go-models/` tracker |
| **Benchmarks** | AA Intelligence Index version + every roster score, frontier anchors, Vals AI figures, other independent boards | `artificialanalysis.ai/leaderboards/models` + `/changelog` + per-model pages, `vals.ai` (server-rendered, verifiable), `tbench.ai`, `swebench.com`, LMArena mirrors (JS-gated first party → flagged 🟡) |
| **Tooling** | OpenCode v2/v1 releases, OmO releases, dual-host PR status, meter-bug status | `opencode.ai/changelog`, `github.com/anomalyco/opencode/releases`, `github.com/code-yeongyu/oh-my-openagent/releases` + PRs |
| **Usage re-pull** | Fresh 30-day provider-side totals, fleet token triple, DeepSeek peak blend, meter readings, MTD, account scope | Console API (`/console/api/go/status`, `/console/api/usage/models?range=30d`, `/console/api/activity/go?range=mtd`, `/zen/go/v1/usage`) authenticated with the Go API key from `~/.local/share/opencode/auth.json` — undocumented, may change without notice |
| **Plans / promos / India** | Competitor plan changes, expiring promos, India availability deltas | Vendor billing/FAQ pages (never marketing pages alone), dated third-party trackers (≥2 sources for any change) |

Contradictions between agents are treated as findings, not noise (e.g. Nov 27: API JSON said Kimi K3.1 Pro $60 while the Console page said $15 — published as an unresolved contradiction; **Dec 6: both now say $60, resolved**).

## 2. Source hierarchy

1. **Vendor docs, model cards, API JSON** — facts about pricing, context, modalities.
2. **Artificial Analysis Intelligence Index, always with version** (v5.0.1 Nov 3 → v5.0.2 Nov 24, 2026; still current Dec 6) — the cross-vendor scale. Scores from different generations are never mixed; old figures stay as labeled history.
3. **Independent harnesses** — Vals AI, LMArena, Terminal-Bench, SWE-bench, OpenHands, ARC, OSWorld.
4. **Vendor benchmark tables** — useful but self-selected; labeled 🟡/🔴.
5. **Community** — r/opencode, Hacker News, X, blogs. Good for burn rates and reliability, bad for precise scores.
6. **Aggregators** — OpenRouter rankings, opencode.ai/data, theopenweights.com.

## 3. Local calibration (the secret sauce)

Limit math is grounded in measured token profiles, not vendor estimates:

- **Provider-side (cross-machine, primary):** aggregate req/token/cost stats from the Console API across all Go accounts and machines. This yields the **fleet triple** (input / output+reasoning / cache-read per request — e.g. 3,272 / 816 / 212,380 on Dec 6) plus per-lane write rates. Partial peak-heavy days are kept as separate blends, never mixed into the 30-day basis.
- **Machine-local (sanity check):** aggregate per-model stats from the local OpenCode SQLite DB (read-only; schema `session_message`, `type='assistant'`). Only aggregates leave the machine — no session content, titles, or client data, ever.
- **DeepSeek exception:** DeepSeek V4.1 Flash $/req is *directly measured* (peak/off-peak blend derived from list-cost vs pure-peak/pure-off-peak cost), never triple-implied — because its peak/off-peak price split dominates the math.

Derived quantities: `$/req = (in·pi + out·po + cacheRead·pcr + write·pcw)/10⁶` at Go list prices → `req/mo = cap/$/req` (solo-usage coverage; the allowance is shared, pools are NOT additive) → `pts/$ = AA/$/req` → `break-even = $10/$/req`.

## 4. Rules that are never broken

- **Never quote an AA score without its index version.** v4.3.2 is retired scale, kept only as labeled history.
- **Never invent numbers.** Unmeasured models are marked unmeasured; silent page removals are stated as exactly that (e.g. "GLM-5.3-Flash Free is in neither the free list nor the deprecated table — the page is silent").
- **Never carry a data-policy claim forward.** Retention/training terms are re-read every cycle (Argon went Contributor → ZDR → 55-day across three refreshes).
- **Never mix scales or scopes.** Heavy-mix columns stay labeled heavy; second-account rows aged out of the window are dropped with scope notes, not silently merged.
- **Vendor estimates are labeled, never promoted to measurements.** The LucentraCode comparison shows the 20× pool as verified, but its per-model “model-equivalent” figures as scenarios (pool 1:1 / marketing / live platform). When the vendor’s own pages disagree by up to 75×, the contradiction is the finding — not a capacity number.
- **Stale is labeled, not deleted.** Dated refresh sections stay in place so any figure can be traced to its basis.

## 5. Verification gates (must pass before any commit)

**Gate 1 — numeric audit (independent recompute):**
- Spot-recompute ≥10 value-table rows from list prices × the canonical triple (5-decimal $/req, rounded req/mo + pts/$ + break-even) — must match the site exactly.
- Site ↔ docs ↔ source-of-truth cross-check on the headline set (usage totals, meter, caps, AA moves, frontier, Vals, tooling versions).
- Stale-sweep: grep every superseded literal (old totals, old triple, old $/req, old versions, removed models as current) — every hit must be updated or in explicitly labeled history/heavy context.
- Integrity: HTML tag balance, `node --check` on the extracted script, no duplicate element IDs, all tab targets resolve.

**Gate 2 — visual QA (headless Chrome, CDP):**
- 1440px full-tab review (all tabs), 1024px spot-check, true-375px mobile (all tabs): no page-level horizontal overflow, no clipped card text, tables scroll with affordance, charts legible.
- Motion pass: no content stuck at `opacity: 0`, charts gated correctly, hero count-up lands on exact values, reduced-motion path renders everything instantly with animations off.
- Fresh data confirmed in the DOM; zero console errors/warnings on every tab.
- Verdict is SHIP or a defect list (location · issue · severity · fix). Privacy-safety defects (wrong retention/training claims) block shipment unconditionally.

## 6. Deployment

- Working tree must be clean before starting; refresh lands as **one commit** (`git add -A`, dated message summarizing usage pull, docs changes, frontier/tooling, verification results) followed by `git push origin main`.
- **GitHub Pages serves the repo as-is** (`index.html` redirects to the report; `.nojekyll` protects the `{{ }}` JS from Jekyll processing) — push = deploy, no build step. Post-push, the live URL is spot-checked.
- Fast follow-ups (e.g. a minor visual defect found after ship) go out as separate small commits, never mixed into the refresh commit.
- Time-bombs (expiring promos, pending renewals, unresolved contradictions) are recorded in the refresh notes with explicit re-check dates.

## 7. Refresh cadence & triggers

| Trigger | Action |
|---|---|
| Any roster/cap/price/privacy change on Go docs or Console | Full refresh (all 5 waves) |
| New AA index version | Re-baseline all scores + value math (old scale → labeled history) |
| Billing-period reset (24th monthly) | Usage re-pull + meter window update at next refresh |
| New model launch / cap reset | Re-score AA/Vals, recompute value/capacity, update roster + HTML + README |
| Expiring promos / ZDR renewals (tracked with dates) | Re-verify on or just after expiry |
| New OpenCode minor / OmO release | Tooling wave + config updates |
| Otherwise | Lightweight check every ~1–2 weeks; full refresh monthly at minimum |

---

*Process history: three parallel research waves (Oct 1) → India/Go-vs-direct/plan-value add-ons (Oct 25) → AA v5.0.1 re-baseline + measured-profile value math + site rebuild (Nov 17) → motion/scaling pass + dual QA gates formalized (Nov 18) → v5.0.2 re-baseline + roster churn (Nov 27) → **Dec 6: MiniMax M4 + GLM-5.4 + SubQ, K3.1 Pro $60 / Argon $15 cap reset, Step 5 AA 40, usage re-pull 38,541 req / $81.34**. → **Dec 7: LucentraCode vs OpenCode Go stress test — 20× pool verified, per-model marketing vs platform gap up to 75×, no-switch verdict.** → **Dec 7 hands-on addendum: upstream OpenCode 2.4.1 via the LucentraCode OpenAI-compatible gateway; measured 32,768 output cap, alias-ID rejection, 1/3/6 parallel plans, stale-reservation behavior, quick benchmark.** See [RESEARCH-GUIDE.md](./RESEARCH-GUIDE.md) for the per-cycle log and agent prompts.*
