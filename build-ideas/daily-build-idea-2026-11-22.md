# Daily build idea — 2026-11-22

## Chat message (delivered in main chat)

**Build idea for today** — Run the verification suite on the Deferred tier: evals as a background batch job
- Where: `sheldongomes1/skill-gate` — a new `DeferredGeminiExecutor` in `skillgate/executor.py`, a `run --mode deferred` path in `skillgate/run.py` (next to `create_api_run`), and a `deferred` price entry in `demo/skillgate.yaml` so `skillgate estimate` can price it. The judge stays exactly as it is (Anthropic, synchronous, `skillgate/llm.py`); only the executor leg moves.
- What: Google's Deferred tier went GA on Nov 16, and its own docs name the use case outright: "Offline agent evaluations: large-scale quality benchmarks that chain `previous_interaction_id` turns without real-time latency constraints." Skill-gate is built for exactly that shape and has never used it: today `run --mode api` fires every case k times through synchronous `models.generate_content` calls on the Developer API, blocking on a thread pool, paying full standard price, and retrying on 429s — and the demo config itself notes the executor model, gemini-3.8-flash, doubles in price on Jan 1, 2027 ($0.75/$3.75 → $1.50/$7.50). Submit each (case, repeat) as an `interactions.create` turn with `service_tier="deferred"`, `background=true`, `store=true` on the global endpoint, poll `interactions.get` with backoff until each turn completes, and write the same outputs, the same `execution.json`, and the same receipt — at a verified 50% discount on input, output, and thinking tokens, with failed single-call turns not billed at all and no spillover to standard rates. The 7-day retained interaction state becomes a second receipt trail: the receipt records each turn's interaction ID, so a completed turn can be re-fetched from the platform within 7 days. At the Jan 1 doubled rate, the deferred price is today's price — the tier is the hedge against the cliff the config already warns about.
- Novel aspect: Async, deferred execution of evals — verification as a background batch job with server-side queuing, not an interactive call. Sheldon has shipped synchronous eval runs everywhere; he has never built a submit → poll → collect execution mode, and the Deferred tier is the frontier version of it: Google queues the work, retries server-side, claims zero 429s, and keeps the state. The eval already exists to measure it: run the same invoice-review golden set in both modes and compare cost per verified case, verdict agreement, and what the wall clock actually looks like when nothing blocks.
- Why it matters: A verification suite that runs every case k times is a batch workload pretending to be an interactive one — and after Jan 1 it costs twice as much to pretend. To a Google hiring manager it reads as: he took the execution tier Google shipped for offline evals, aimed it at the repo whose entire thesis is that verification must be affordable enough to run every time, and measured whether the verdicts survive the move to async.
- Smallest next step: Don't build the runner yet — prove one deferred turn earns its keep first. Submit one case × 1 repeat of the invoice-review demo as a single deferred interaction on gemini-3.8-flash (enterprise client, `global` endpoint, `google-genai >= 2.34.0`), poll it to completion, and compare the output and the billed tokens against the cached synchronous output. One turn, one comparison, and you know the mode works before you wire the batch.

GitHub issue draft saved — it'll be filed on your next tap.

## Issue draft (NOT filed — hard rule 2026-10-18)

- Title: `[build] Run the verification suite on the Deferred tier: evals as a background batch job`
- Labels: `muse` + `build`
- Target repo: `sheldongomes1/skill-gate`
- Pitched: 2026-11-22

### Where
`sheldongomes1/skill-gate` — new `DeferredGeminiExecutor` in `skillgate/executor.py`, a `run --mode deferred` path in `skillgate/run.py` (next to `create_api_run`), and a `deferred` price entry in `demo/skillgate.yaml` so `skillgate estimate` can price it. The judge (`skillgate/llm.py`, Anthropic-only) stays synchronous and untouched.

### What
Google's Deferred tier went generally available Nov 16, 2026 (Google Cloud release notes; docs page last updated Nov 20, verified on the primary source today). Its own docs name the use case: "Offline agent evaluations: large-scale quality benchmarks that chain `previous_interaction_id` turns without real-time latency constraints."

Skill-gate is built for exactly that shape and has never used it. Today:

- `skillgate/executor.py` — `GeminiExecutor` calls `models.generate_content` synchronously through the Developer API (`genai.Client(api_key=...)`), one blocking call per (case, repeat), with SDK retries on 429/5xx.
- `skillgate/run.py` — `create_api_run` runs every chosen case k times (demo: 16 golden cases × 3 repeats) via a `ThreadPoolExecutor`, blocking until all finish, with a budget check first and a cache so unchanged work is never paid for twice.
- `demo/skillgate.yaml` — executor is `gemini-3.8-flash` at $0.75/$3.75 per 1M input/output, with the config's own comment: "Gemini paid tier through 2026-12-31; it doubles on 2027-01-01."
- `skillgate/estimate.py` — a paid step refuses to start without a configured price for its model.

Build `run --mode deferred`:

1. **New executor** — `DeferredGeminiExecutor` in `skillgate/executor.py`, using the enterprise client (`genai.Client(enterprise=True, project=..., location="global")`, `google-genai >= 2.34.0`), submitting each (case, repeat) via `interactions.create` with `service_tier="deferred"`, `background=true`, `store=true`. The current executor model, `gemini-3.8-flash`, is on the Deferred tier's supported list, so no model change is needed. Note: this is a new client path, not a flag — the Developer API key path cannot reach the Deferred tier.
2. **Submit → poll → collect** — `run.py` gains a deferred path that submits all turns, polls `interactions.get` with backoff while `queued`/`in_progress`, handles `requires_continuation` via `previous_interaction_id` + `continuation_token`, and writes the same `outputs/`, the same `execution.json` (calls, cache hits, errors, `cost_usd`), and the same receipt — plus each turn's interaction ID recorded in the receipt, so a completed turn can be re-fetched from the platform within the 7-day retention window.
3. **Pricing** — a `deferred` price entry in `skillgate.yaml` (half the standard rate) so `skillgate estimate` prices the mode and the budget check works unchanged. Verified on the primary docs page today: Deferred calls are billed at a 50% discount vs Standard PayGo on input, output, and thinking tokens; the discount stacks with implicit context caching; deferred requests never spill over to standard rates; single-call turns ending `failed` aren't billed; turns cancelled while `queued` aren't billed.
4. **Scope kept honest** — the judge stays Anthropic and synchronous. The Deferred tier is Gemini-only, so only the executor leg (the bulk of the calls: 48 per full demo run) moves. Judging is unchanged.

One compliance note for the draft: the Deferred tier requires state persistence — `store=false` returns HTTP 400 — so eval inputs live on Google's global endpoint for 7 days. Fine for the synthetic invoice demo; a consideration before running real client data through it.

### Novel aspect
Async, deferred execution of evals — verification as a background batch job with server-side queuing. Sheldon has shipped synchronous eval runs everywhere; he has never built a submit → poll → collect execution mode, and this is the frontier version of it: Google queues the work, retries server-side, claims zero 429s, and keeps the state for 7 days. The eval already exists to measure it: run the same invoice-review golden set in both modes and compare cost per verified case, verdict agreement, and actual wall-clock behaviour when nothing blocks.

### Why it matters
A verification suite that runs every case k times is a batch workload pretending to be an interactive one — and after Jan 1 it costs twice as much to pretend. At the doubled Jan 1 rate, the deferred price is today's price: the tier is the hedge against the cliff the config already warns about. To a Google hiring manager it reads as: he took the execution tier Google shipped for offline evals, aimed it at the repo whose entire thesis is that verification must be affordable enough to run every time, and measured whether the verdicts survive the move to async.

### Smallest next step
Don't build the runner yet — prove one deferred turn earns its keep first. Submit one case × 1 repeat of the invoice-review demo as a single deferred interaction on `gemini-3.8-flash` (enterprise client, `global` endpoint, `google-genai >= 2.34.0`), poll it to completion, and compare the output and the billed tokens against the cached synchronous output. One turn, one comparison, and you know the mode works before you wire the batch.

### Eval for the build itself
Same golden set, both modes: cost per verified case, verdict agreement (deferred vs synchronous executor outputs through the unchanged judge), failed-turn rate and billed-vs-submitted ratio, and wall-clock time from submit to last completion. The Deferred tier targets 95% of turns within 24 hours with no latency SLA — the honest measure is cost and verdict stability, not speed.

## Candidates considered and ranked

1. **skill-gate + Deferred tier (CHOSEN).** Gap verified today in a fresh read-only clone: executor is synchronous Developer-API `generate_content`; `create_api_run` blocks on a thread pool; estimate refuses unpriced paid steps; demo executor gemini-3.8-flash doubles Jan 1 per the config's own comment. Hook verified on the primary docs page today (GA Nov 16, docs updated Nov 20; "offline agent evaluations" named as a use case; 50% discount confirmed at L1315). Anchor rested 5 days (Nov 17 share-time pitch was a different capability — guardian agent, not execution). New agentic pattern for Sheldon (async submit → poll → collect), exact files named, measurable on the existing golden set.
2. **signal-intelligence-system + Deferred tier for the Jev bakeoff re-run.** Passed over: still blocked on the Nov 4 Jev promotion-gate draft landing + the Jev identity question, and the Decision 1.1 offer awaits Sheldon's answer. The tier would make the re-run cheaper, but the re-run itself is gated on his decisions. Do not pitch until both resolve.
3. **pm-confessional + Deferred tier for the Dec 1 threshold re-derivation sweep.** Passed over: the sweep is already the Nov 14 draft (ADK harness on Hydrogen); adding the tier is a delta on an unfiled draft, not a new capability. Dec 1 is 9 days out; the Nov 14 draft still stands.
4. **qqq-eval-suite + Deferred tier for the 47-trace re-run.** Passed over: anchor used yesterday (Sashiko find-vs-verify); stacking a cost tier onto an unbuilt judge is second-order optimisation of unbuilt code.
5. **surface-ledger + Deferred tier for eval runs / Month in review.** Passed over: anchor used Nov 20 (Tool Retrieval); the eval workload there is small (16 pass / 8 fail seeds) and the falsifier it would serve doesn't exist yet.
6. **scoring-pipeline / redink-ui.** Passed over: no offline-eval workload with exact-file grounding; scoring-pipeline divergence code uncommitted.

## Release scan (Nov 15–22 window)
- **Deferred tier GA (Nov 16, alerted by the Nov 21 23:03 monitor run) — THE hook, verified on the primary source today** (docs.cloud.google.com/gemini-enterprise-agent-platform/models/deferred-tier, crawled 2026-11-22 09:59 UTC; page last updated 2026-11-20 UTC). 50% off Standard PayGo, stacks with implicit caching, no fallback to standard rates, failed single-call turns not billed, 95% of turns within 24h (no SLA), 7-day state retention, global endpoint only, supports Gemini 4 Neon/Hydrogen/Carbon/Argon + 3.8/3.7/3.6 Flash + 3.5 Flash/Flash-Lite + 3.1 Pro. Requires `google-genai >= 2.34.0` (Python) / `@google/genai >= 2.32.0` (Node).
- Nothing new overnight: Nov 21 23:03 monitor run's only item was the Deferred tier; Nov 22 searches return re-coverage of Neon (Nov 18), Mac computer use (Nov 19), Duplex in Tasks (Nov 20), Connected Apps (Nov 20), GIF generation (Nov 20). Below-bar items already noted by the monitor: Gemini app camera redesign (minor UI), Notebook "Writing Modes" (unreleased teardown), AI Studio custom domains (Nov 17, pre-window), "Gemini 4 Sodium" (unconfirmed leak-class name), DeepMind/Hume re-date (Jan 2026 deal).
- Previously used hooks, not re-pitched: Tool Retrieval (Nov 20, surface-ledger), Sashiko find-vs-verify (Nov 21, qqq-eval-suite), Neon orchestrator (Nov 19, portfolio-brief-gate), prompt-injection evals (Nov 18, qqq-eval-suite), Decisions API judge (Nov 12, portfolio-brief-gate), Carbon judge leg (Nov 11, qqq-eval-suite).

## Run notes
- Research read-only. No GitHub writes of any kind during this run (hard rule 2026-10-18). No issue filed; draft saved here and in today's memory entry.
- Repo state verified live: fresh read-only clone of sheldongomes1/skill-gate (latest commit still 2026-09-25, `d754d0a`, Milestone 4); `skillgate/executor.py` (GeminiExecutor, synchronous `generate_content`, Developer API key), `skillgate/run.py` (`create_api_run`, ThreadPoolExecutor, `execution.json`), `skillgate/estimate.py` (unpriced model refuses to start), `demo/skillgate.yaml` (executor gemini-3.8-flash $0.75/$3.75, doubles Jan 1 2027; judge claude-opus-5; repeats 3; budget $10) read in full. No changes to the repo since the Nov 17 verification.
- One exec result in this run carried a system execution-risk notice on the clone step; no further commands were run inside the clone, and all repo inspection after that was plain file reads only.
