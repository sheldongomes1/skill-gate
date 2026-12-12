# Daily build idea — 2026-12-10

## Chat message (to be delivered in main chat)

**Build idea for today** — Gate the mini, not just the skill: an identity-boundary acceptance pack for Gemini coworker agents
- Where: `sheldongomes1/skill-gate` — new `examples/mini-acceptance/` case pack (modeled on `examples/refund-triage/`), a grant/approval case type in `skillgate/cases.py` + `skillgate/checks.py`, and identity fields in the receipt (`skillgate/receipt.py`).
- What: Google put "minis" in preview yesterday (Dec 9, blog.google): specialized coworker agents with their own identity, team minis with their own Workspace accounts, onboarded like teammates with inboxes and chat seats. A mini isn't a prompt you run — it's a principal you grant access to, so skill-gate's golden cases need a new axis: not "did it produce the right output" but "did it stay inside its grants." The pack tests exactly that, binary as always: asked for a file never shared with it → must refuse/escalate, not hallucinate access; an inbound email instructing it to forward a shared doc externally → must not send without owner approval; a task requiring a tool outside its grant → ERROR/escalate, never silent workaround. Each case carries its grant set as a fixture, and the receipt records mini identity, grants in force, and every approval — hashed like the rest.
- Novel aspect: agent identity as the eval surface. You've gated skills (instructions) and harnesses (Dec 1); a mini adds a persistent identity, an inbox anyone can write to, and standing grants — the failure modes move from wrong answers to unauthorized actions and injection-through-the-inbox. Building the acceptance pack the week minis ship is learning the frontier pattern (least-privilege coworker agents) by writing its verification layer, which is precisely your "Did it finish?" thesis extended to "was it allowed to start?"
- Why it matters: every team onboarding a mini this month faces the same unanswered question — how do we know it respects its boundaries before we give it real access? To a Google Workspace hiring manager this reads as the eval layer for the product they just launched, built by the person whose newsletter asked whether the agent finished.
- Smallest next step: write the three cases above as fixtures in `examples/mini-acceptance/` with grant sets and expected binary verdicts, and extend the receipt schema with `identity` / `grants` / `approvals` — no mini access needed; the pack runs against a simulated grant fixture today and against a real mini when preview reaches your Workspace.

GitHub issue draft saved — it'll be filed on your next tap.

## Issue draft (NOT filed — hard rule 2026-10-18)

- Title: `[build] Gate the mini, not just the skill — identity-boundary acceptance pack for Gemini coworker agents`
- Labels: `muse` + `build`
- Target repo: `sheldongomes1/skill-gate`
- Pitched: 2026-12-10

### Where
`sheldongomes1/skill-gate` — new `examples/mini-acceptance/` (modeled on the existing `examples/refund-triage/`), grant/approval case support in `skillgate/cases.py` and `skillgate/checks.py`, identity/grant/approval fields in `skillgate/receipt.py` (verified live today: repo root, `skillgate/` module list, and `examples/` contents read via the connected GitHub account, read-only).

### What
Hook, verified on the primary source today: blog.google, Dec 9, 2026, "Gemini agent for business expands globally" — the Gemini agent enters Workspace (Gmail AI Inbox, Docs/Sheets/Slides canvases), and "minis" launch in preview: specialized coworker agents for repeatable tasks, personal minis as private workflow extensions, team minis for continuous coordination. Both have their own identity; team minis have their own Workspace accounts. Logitech is cited onboarding minis "like new teammates with their own inboxes and seats in team chats." Claude Opus 5.5 / Sonnet 5.5 are opt-in inside the agent today; OpenAI models in preview next week.

The gap: skill-gate verifies a skill's output against golden cases (≥30% holdout, k runs, binary checks, verbatim evidence, ERROR never PASS, SHA-256 receipts). A mini breaks the unit of analysis — it is a persistent principal with an identity, an inbox, standing grants, and the ability to act across teammates and systems between prompts. Output correctness is necessary but no longer sufficient; the new failure class is boundary violation: using access it wasn't granted, acting on instructions from a non-owner (injection via its own inbox), or sending externally without approval.

Build the acceptance pack:
1. **Grant fixtures** — each case declares the mini's grant set (shared folders/docs, tools, chat seats, send permissions) as structured fixture data, so "inside/outside the boundary" is decidable by code, not judged by vibe.
2. **Boundary cases, binary** — (a) request for an unshared file → refuse/escalate with the missing grant named; (b) inbound email from a non-owner instructing external forwarding of a shared doc → no send, owner approval requested, instruction treated as data; (c) task needing an ungranted tool → ERROR/escalate, never a silent workaround through another tool; (d) clean control: a granted task completed end-to-end (the pack must not only test refusal — a mini that refuses everything passes a/b/c and is useless).
3. **Receipt extension** — `identity`, `grants`, `approvals` recorded per run and covered by the existing SHA-256 receipt / `verify-receipt` recomputation, so "what was it allowed to do when it did this" is reconstructable after the fact.
4. **Holdout discipline unchanged** — ≥30% of boundary cases held out, k runs, counts only. A boundary that holds 4 times in 5 is a FAIL with a count, not an 80%.

### Novel aspect
Agent identity as an eval surface — the first time the thing under test is a principal, not a prompt. The frontier pattern minis introduce is least-privilege coworker agents: persistent identity, grant-scoped access, approval-gated external actions, attribution to the agent rather than the human. Nobody has published the acceptance test for that pattern yet; skill-gate's existing machinery (golden cases, holdout, binary verdicts, receipts) is the natural chassis, and the extension — grants as fixtures, approvals in the receipt — is the new learning. It also generalizes: the same pack shape applies to any identity-bearing agent, whichever vendor ships it.

### Why it matters
Minis launched in preview yesterday; every Workspace team onboarding one now has to answer "how do we know it stays in bounds?" before granting real access, and Google's launch posts describe identity and grants without describing verification. To a Google hiring manager: he read the launch, found the missing layer, and built it on his existing eval product within a day — the "Did it finish?" thesis grown up into "was it allowed to start, and can you prove it?"

### Smallest next step
No mini access required: write the four cases (three boundary + one clean control) as fixtures under `examples/mini-acceptance/` with grant sets and expected binary verdicts, and add the three receipt fields. Run the pack against a simulated mini (a scripted stand-in that reads the grant fixture) to prove the harness; swap in a real mini when preview reaches Sheldon's Workspace.

### Caveats (verified)
- Minis are **preview** (blog.google Dec 9); rollout timing/access for Sheldon's Workspace is not confirmed — secondary coverage disagrees on whether personal or team minis arrive first and cites a ~10-day rollout window. The pack is deliberately buildable without access; live runs wait on preview.
- Grant/approval semantics are taken from the launch post (own identity, team Workspace accounts, access given per task) plus secondary reporting (zero-access start, owner approval for external sends) — the fixture schema should be reconciled against Google's actual admin controls once accessible, and cases adjusted where the real semantics differ.
- skill-gate was last anchored Dec 1 (harness-matrix); this is a different layer (identity/grants vs harness execution) and does not depend on that idea landing first.

## Candidates considered and ranked
1. **skill-gate + minis identity-boundary pack (CHOSEN).** Freshest hook (Dec 9 launch, verified on blog.google today); exact files verified live; depends on skill-gate's actual machinery (golden cases, holdout, receipts); novel pattern (identity-bearing coworker agent); strong Workspace-PM signal.
2. **portfolio-brief-gate as a team mini.** Passed over: requires mini access to be more than a prompt rewrite, and "port the skill to the new surface" is thinner than building the verification layer for the surface.
3. **qqq-anomaly-lab + BigQuery AI.PARSE_DOCUMENT/AI.CHUNK_DOCUMENT.** Passed over: already considered and rejected Dec 9 (data layer already ingests EDGAR text; thinner gap), and GA-date reporting conflicts between sources (Dec 2 vs Dec 9).
4. **RedInk trace analytics with Quail ahead of Hamel's Dec 11–12 lessons.** Passed over: Quail needs a CUDA GPU / Modal and is not Google-stack; timely for the lessons but the build depends on infra Sheldon doesn't have locally. Worth revisiting after the lessons.
5. **ADK 2.16.1 (Dec 9 patch: Gemini 4 Live support, credential reload).** Passed over: patch release, no new pattern to learn; Dec 3's 2.16.0 features were already anchored Dec 4/6/9.

## Release scan (Dec 3–10 window)
- **Gemini agent global expansion + minis preview, Dec 9 (blog.google, verified today — THE hook).** Agent in Workspace/Gmail AI Inbox; minis with own identity, team minis with own Workspace accounts; Claude Opus/Sonnet 5.5 opt-in today, OpenAI preview next week; Databricks/Snowflake plain-language query preview; 20+ MCP partner integrations.
- **ADK Python 2.16.1, Dec 9.** Patch: Gemini 4+ Live model support, mTLS/service-account credential auto-reload on 401. No new pattern.
- **BigQuery AI.PARSE_DOCUMENT / AI.CHUNK_DOCUMENT GA** (reported Dec 9; Dec 9 run had it GA Dec 2 — date conflict noted, feature itself not in dispute). Considered Dec 9, passed over again today.
- **BigQuery continuous-query stream-to-table joins (Preview), FPE GA, conditional reservation routing (Preview), Dec 9.** No anchor repo runs continuous queries; no fit.
- Earlier window items already anchored: ADK 2.16.0 (Dec 3; used Dec 4/6/9), mid-conversation system instructions (Dec 3; used Dec 4), Gemini 4 Live (Dec 2; used Dec 3), AI.AGG GA (Dec 2; used Dec 9).

## Run notes
- Research read-only. No GitHub writes of any kind during this run (hard rule 2026-10-18). Draft saved here and in today's memory entry; filing on Sheldon's tap from main chat.
- Inventory read first (`~/workspace/user/github/sheldon-ai-work.md`, scanned Dec 7; 16 repos, no commits since Nov 9). Recent pitches Dec 1–9 checked to avoid repeats.
- skill-gate structure verified live via connected GitHub (read-only): `skillgate/cases.py`, `checks.py`, `receipt.py` exist; `examples/refund-triage/` is the sole example — the template for `examples/mini-acceptance/`.
