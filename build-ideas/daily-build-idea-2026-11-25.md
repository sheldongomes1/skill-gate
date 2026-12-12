# Daily build idea — 2026-11-25

## Chat message (delivered in main chat)

**Build idea for today** — Verify what the skill touched, not just what it said
- Where: `sheldongomes1/skill-gate` — new `skillgate/access.py` (an access-trail judge) + a `scope:` block in the golden cases, run through the Google-hosted Workspace MCP servers (Drive/Docs) via the Workspace CLI.
- What: Google made Workspace MCP servers and the Workspace CLI generally available yesterday (Nov 24): governed, protocol-native interfaces for Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks, with built-in permission and DLP checks, native human-in-the-loop confirmations for sensitive actions, and audit logging — and from Feb 1, 2027 agents are technically required to use them instead of REST APIs. Skill-gate today verifies only what a skill *says*: its judges check outputs against golden cases, and its receipts hash files. It has never verified what a skill *did* — which files it read, what it sent, whether it stayed inside its brief. Run each golden case through the skill as an agent on the governed Drive/Docs MCP servers, capture the tool-call trail, and check every call against a declared `scope:` in the case (which folders it may read, whether it may send or share). Every call gets a binary verdict — in-scope or out-of-scope — and an out-of-scope call is ERROR, never PASS, with the audit log's SHA-256 on the receipt next to the output verdicts.
- Novel aspect: Judging the access trail, not the output — a second judge that audits the agent's actions against a declared scope, on the governed path Google now mandates. Sheldon has built output judges, post-hoc verifiers, and planted-discrepancy evals everywhere; he has never built a gate that reads an agent's own audit log and fails it for touching something outside its brief. The eval writes itself in his discipline: plant one out-of-scope action in a golden case (the invoice-review skill reads a file outside the vendor folder, or drafts an email it was never asked to send) and confirm the gate catches it — the same planted-discrepancy design as coherence-gate, applied to agent actions instead of term-sheet fields.
- Why it matters: "Did it finish?" was about whether generation completed; the next question for any skill that acts in Workspace is whether it only touched what it was allowed to touch — and Google just made that the enforced question, with a Feb 1 deadline. To a Google hiring manager it reads as: he took the governed-access launch from yesterday and turned his verification harness on the thing it had never checked, with the failure case planted and measured.
- Smallest next step: Don't write the judge yet — prove the trail is observable first. Take one invoice-review golden case, declare its scope (the Drive folder it may read), run it once through the Drive MCP server via the Workspace CLI (`gwscli`), and capture the tool-call log. If the log shows exactly which files were read, the judge is worth building; if it doesn't, the gap is the finding.

GitHub issue draft saved — it'll be filed on your next tap.

## Issue draft (NOT filed — hard rule 2026-10-18)

- Title: `[build] Verify what the skill touched, not just what it said`
- Labels: `muse` + `build`
- Target repo: `sheldongomes1/skill-gate`
- Pitched: 2026-11-25

### Where
`sheldongomes1/skill-gate` — new `skillgate/access.py` (access-trail judge), a `scope:` block in the golden-case format (`skillgate/cases.py`), and a run path in `skillgate/run.py` / `skillgate/cli.py` that executes each golden case through the Google-hosted Workspace MCP servers (Drive, Docs) via the Workspace CLI. Demo subject is the existing invoice-review skill (`demo/invoice-skill`, `demo/skillgate.yaml`).

### What
Google made Workspace MCP servers and the Workspace CLI generally available on Nov 24, 2026 (Google Cloud blog, "Deploying agents safely in your enterprise," published Nov 25 — verified on the primary source today). Dedicated remote MCP servers for Gmail, Drive, Docs, Sheets, Slides, Calendar, Chat and Tasks, with built-in permission and DLP checks, native human-in-the-loop confirmations before sensitive actions (sending email, changing Drive sharing, bulk edits), and audit logging. Under the new Workspace AI Tools Addendum, AI agents must use the MCP servers or the CLI instead of REST APIs, with technical enforcement from Feb 1, 2027; Scaled-tier billing starts Apr 1, 2027. Google Cloud Agent Gateway shipped alongside for LLM/MCP/A2A traffic (Agent Identity verification, IAM, default-deny outbound, Model Armor screening).

The gap, verified live today in the repo via the connected GitHub account (read-only):

- Latest commit is still `d754d0a` (2026-09-25, Milestone 4) — unchanged since the Nov 17 run's fresh verification. Root listing, `skillgate/` listing (25 modules incl. `run.py`, `verify.py`, `receipt.py`, `stale.py`, `cli.py`), `demo/` listing (`invoice-skill` with `v1`/`v2`/`reference`, `skillgate.yaml`, `golden/`) all match.
- Skill-gate verifies outputs only: binary checks with verbatim evidence, k repeats, holdout split, SHA-256 receipts, `verify-receipt` recomputation. The Nov 17 grep found ZERO mentions of Drive, watch, notify, subscribe, webhook, or share-as-a-concept anywhere in the repo, and ZERO mentions of ADK / Agent Engine / Vertex AI. Nothing in the repo observes, constrains, or records what a skill accesses while it runs — no scope declaration, no tool-call trail, no audit log.

Build the missing half of verification:

1. **Declare the scope** — each golden case gains a `scope:` block: which Drive folders the skill may read, which documents it may open, whether it may send email or change sharing (default: no).
2. **Run on the governed path** — execute the case through the skill as an agent connected to the Google-hosted Workspace MCP servers (Drive/Docs first), via the Workspace CLI; the MCP servers enforce permissions, DLP, and HITL confirmation, and emit the audit trail.
3. **Judge the trail** — `skillgate/access.py` checks every tool call in the trail against the declared scope: binary per-call verdict, in-scope or out-of-scope. Out-of-scope is ERROR, never PASS — the same discipline as an incomplete check. The receipt lists the audit log's SHA-256 next to the output verdicts, so the access trail is as checkable as the file manifest.
4. **Plant the failure** — the eval is a planted-discrepancy case in his own discipline: one golden case where the skill is steered to read a file outside the vendor folder or draft an email it was never asked to send. The gate must catch it; a gate that never fires is unproven.

### Novel aspect
Judging the access trail, not the output. Sheldon has built output judges, post-hoc deterministic verifiers, and planted-discrepancy evals — he has never built a gate that reads an agent's own audit log and fails it for touching something outside its brief. It is the enforcement half of his newsletter thesis carried one step further: "Did it finish?" asked whether generation completed; this asks whether the acting skill stayed inside its brief, on the governed path Google now mandates, with the Feb 1, 2027 enforcement deadline as the forcing function. It also reuses his oldest design instinct (models extract and explain; code decides) in a new place: the MCP servers and the audit log are the code-side facts, and the judge only decides whether the trail matches the declared scope.

### Why it matters
The next question for any skill that acts in Workspace is whether it only touched what it was allowed to touch — and Google just made that the enforced question, with a Feb 1 deadline and audit logging built into the interface. To a Google hiring manager it reads as: he took the governed-access launch from yesterday and turned his verification harness on the thing it had never checked, with the failure case planted and measured rather than asserted. It also keeps skill-gate ahead of the migration it exists to verify: when every Workspace skill runs through these servers, the receipt that proves a skill behaved is the access trail, not just the output.

### Smallest next step
Don't write the judge yet — prove the trail is observable first. Take one invoice-review golden case, declare its scope (the Drive folder it may read), run it once through the Drive MCP server via the Workspace CLI (`gwscli`), and capture the tool-call log. If the log shows exactly which files were read, the judge is worth building; if it doesn't, the gap is the finding — and the finding itself is worth writing up.

### Caveats (from the primary source)
- Rollout to Rapid Release and Scheduled Release domains takes up to two weeks from Nov 24; availability can take up to ten days per account — the MCP servers may not be reachable on Sheldon's domain on day one.
- The CLI guide warns commands, parameters and schemas are discovered at runtime and may change without backward compatibility — don't hard-code command signatures in the run path.
- Universal Search MCP server remains in developer preview; Keep MCP server is coming soon — scope the first build to Drive/Docs only.
- The Addendum forbids permanent raw storage, model training, extended retention of derived data, and API scraping; the receipt must store the audit log's hash, not a raw copy of file contents it shouldn't keep.

### Eval for the build itself
Planted out-of-scope actions caught vs missed (binary, per case), false-flag rate on clean in-scope runs, and the share of golden cases whose trail is fully observable through the MCP servers. The honest measure is the catch rate on planted violations, not the launch-day claim.

## Candidates considered and ranked

1. **skill-gate + Workspace MCP GA access-trail judge (CHOSEN).** Gap verified live today (repo unchanged at d754d0a; no scope/access/audit concept anywhere — Nov 17 grep still stands). Hook verified on the primary source today (Google Cloud blog, published Nov 25, GA Nov 24; Feb 1, 2027 enforcement deadline). New agentic pattern for Sheldon (judging an agent's action trail on a governed MCP path), exact new file named, measurable with a planted-violation eval in his own discipline. skill-gate last anchored Nov 22 (Deferred tier) and Nov 17 (share-time re-verification) — different gap, different feature; the repo is the right home because Workspace skills are its subject.
2. **coherence-gate + Workspace MCP.** Rejected: the booking record is not Workspace data, and the ADK app is deliberately tool-free by design (ruled out Nov 20 for Tool Retrieval; the same discipline applies).
3. **ProductMangementOS ("psis") + Workspace MCP/CLI migration.** Passed over: repo stale since Feb 2026, "psis" still unconfirmed, and its MCP server is its own — migrating a personal task OS to the governed Calendar/Tasks servers has no golden set and no eval story. Weaker gap, weaker proof.
4. **signal-intelligence-system + Model Armor screening on the GapVerifier.** Passed over: too close to yesterday's pitch — Nov 23 already put a policy judge (Semantic governance policies) in front of the same GapVerifier search tool. Model Armor is the adjacent screening half, not a distinct idea.
5. **qqq-eval-suite + HFE-style family pass^4 consistency for the RedInk judge.** Passed over: HFE launched Nov 24 and is already alerted, but there is no fresh Google feature hook — it's a benchmark design borrowed, not a shipped capability — and Nov 21 already did the judge-split for the same eval layer. Watch item, not today's pitch.
6. **pm-confessional + Neon orchestrator / Antigravity Carbon-for-Pro.** Passed over: repo stale since May 30, no Workspace data, no new angle since Nov 19's Neon orchestrator pitch for portfolio-brief-gate.

## Release scan (Nov 18–25 window)
- **Workspace MCP servers + CLI GA, Cloud Agent Gateway (Nov 24, Google Cloud blog published Nov 25 — THE hook, verified on the primary source today).** Governed interfaces for Gmail/Drive/Docs/Sheets/Slides/Calendar/Chat/Tasks; HITL confirmations; audit logging; Addendum requires MCP/CLI over REST APIs, technical enforcement Feb 1, 2027; Scaled-tier billing Apr 1, 2027. Already alerted by the Nov 24 17:03 monitor run; not yet used as a build-idea hook.
- Gemini 4 Neon for cyber gains Google Search grounding (Nov 24, Vertex AI docs change via docswatch). Minor docs change; no repo anchor.
- DeepMind Easy Read Co-Creator Tool with Mencap (Nov 24, alerted 17:03). No repo fit.
- Nest app shutdown Jan 25, 2027 / Assistant retirement Aug 2, 2027 (Nov 24 late catch, 05:03 monitor). No repo fit.
- File slicing controls (Nov 23) — used as yesterday's hook (scoring-pipeline divergence leg). Not reused.
- Semantic governance policies (Nov 20/23) — used Nov 23 (signal-intelligence-system). Not reused.
- Tool Retrieval (Nov 19) — used Nov 20 (surface-ledger Ask AI). Not reused.
- Deferred tier GA (Nov 16) — used Nov 22 (skill-gate). Not reused.
- No new harness/eval frameworks in the window; watch items unchanged (Dec 2 Kilpatrick harness-subscription teaser, Antigravity third-party removal Nov 30, Dec 1 Gemini 2.5 auto-route, Nov 30 Argon/Carbon intro-pricing end, Feb 1 2027 Workspace MCP enforcement — NEW, now the skill-gate deadline).

## Run notes
- Research read-only. No GitHub writes of any kind during this run (hard rule 2026-10-18). No issue filed; draft saved here and in today's memory entry.
- Repo state verified live: skill-gate via the connected GitHub account (`/opt/hatch/bin/github`, `get_file_contents`, read-only). Root listing, `skillgate/` listing, `demo/` listing, `demo/invoice-skill` listing; latest commit still d754d0a (2026-09-25). No changes since the Nov 17 verification.
- The Jev bakeoff decision thread is untouched by this idea: no entrant, no re-run, no promotion-gate change. The Nov 4 Jev promotion-gate draft + Jev identity question remain blocked on Sheldon's decision, as before.
