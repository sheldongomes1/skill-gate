# daily-build-idea — 2026-11-17 (05:00 EST run)

## KB scan
- Read `~/workspace/user/github/sheldon-ai-work.md` (KB last scanned
  2026-11-16; no changes Nov 9–16 on any of the 16 repos; latest
  commit anywhere still surface-ledger f4f8ba2, Nov 9).
- Prior pitches Oct 2–Nov 16 reviewed; nothing repeated. Most recent
  anchors: Nov 11 qqq-eval-suite, Nov 12 portfolio-brief-gate,
  Nov 13 redink-ui, Nov 14 pm-confessional, Nov 15 surface-ledger,
  Nov 16 coherence-gate. **skill-gate rested 11 days** (last used
  Nov 6) — longest rest — and today is the day its subject matter
  moves: Nov 17 is Gems→Skills migration day.
- Repo facts (verified in a fresh read-only clone today, 2026-11-17):
  - `skillgate/stale.py` — `check-stale`: the latest receipt goes
    STALE when the skill file, a reference file, the executor/judge
    model or settings, a Skill Gate prompt, the ratified criteria,
    or the golden cases change. Exit 1, "so CI or a scheduled job
    can act on it." It compares the receipt against the local
    working copy only.
  - `skillgate/verify.py` — `verify-receipt` recomputes every
    SHA-256 in the manifest, re-aggregates judgments, recomputes
    the verdict. Docstring: "This detects edits; it is not a
    signature."
  - `skillgate/cli.py` — 11 subcommands (lint, interview, split,
    criteria, estimate, run, judge, calibrate, check-stale,
    receipt, verify-receipt). No `share`, no watch.
  - `skill/gemini-gem.md` (167 lines) — the Gem instructions for
    Skill Gate itself: "Paste everything below the line into a
    Gem's instructions. It is self-contained: Gems cannot read
    separate files, so the lists the Claude skill keeps in
    `reference/` are inlined here." This Gem auto-converts to a
    Skill today.
  - Grep confirms ZERO mentions of Drive, watch, notify,
    subscribe, webhook, or share-as-a-concept anywhere in
    `skillgate/`, `skill/`, README, SPEC, or docs — and ZERO
    mentions of ADK / Agent Engine / Vertex AI. No agent exists in
    the repo today.
  - Latest commit still 2026-09-25 (`d754d0a`, Milestone 4).

## 7-day release scan (Nov 10–17, memory + web search today)
- **Shareable Gemini skills (Nov 16)** — THE hook, still unused in
  any pitch. Per the Nov 16 17:03 monitor run (verified on
  blog.google / Workspace Updates): skills are now shareable with
  View/Edit permissions, and files from Drive, Gemini Notebook and
  Google Photos update in real time; rollout started Nov 12. A
  skill is now a living shared artifact, not a file you paste once.
- **Gems→Skills migration day is TODAY, Nov 17** — personal Gems go
  read-only today and are removed Dec 17. The auto-conversion
  rewrites the artifact the receipt was issued against: unless the
  conversion is byte-identical to `skill/gemini-gem.md`, every Gem
  receipt is arguably STALE on migration day. skill-gate's own Gem
  is the test case, and the Nov 17 verification check Sheldon still
  owes a yes to is exactly this question for his own Gems.
- Nothing else new overnight: Nov 16–17 news is Notebook
  interactive sites (same Nov 16 launch family, consumer-facing
  output format, no repo fit), 66 regional Gemini voices (consumer),
  Carbon reaching AI Pro in AI Mode (tier expansion, no repo fit),
  and a Gemini 4 Neon code-leak (unannounced, no price, no API ID —
  not usable). Hydrogen (Nov 12) used Nov 14; Decisions API
  (Nov 11) used Nov 12; A2UI 1.0 (Nov 11) used Nov 13; self-hosted
  Managed Agents envs (Nov 11) used Nov 16.

## Candidates (ranked)
1. CHOSEN — skill-gate: a share-time re-verification bundle plus a
   guardian agent that watches the shared skill and re-verifies on
   drift. Depends on actual repo facts: `check-stale` is local-only
   (receipt vs working copy), `verify-receipt` detects edits but is
   not a signature and travels nowhere, the receipt is a point-in-
   time record while the Nov 16 launch makes the shared skill a
   living artifact with Edit permission and real-time file updates,
   and skill-gate's own Gem converts to a Skill today. No other repo
   has a verification receipt whose subject just became shareable
   and editable by other people.
2. surface-ledger: Hydrogen bakeoff for the AI commit-note
   generator (Gemini 3 Flash via Vertex, 90% first-pass, 18/18
   verified; re-run the 18-note golden set across Hydrogen thinking
   levels). Passed over: fourth consecutive model-swap candidate
   (Nov 11 Carbon, Nov 12 Decisions, Nov 13 runner-up); a bakeoff
   re-measures a verified generator rather than building a new
   capability.
3. scoring-pipeline: Hydrogen for the narrative-divergence pillar.
   Passed over: used Nov 5 and Nov 8; divergence code uncommitted,
   so exact-file grounding is weaker.
4. signal-intelligence-system: Decision 1 as a third ADR-024
   bakeoff entrant. Still blocked on the Nov 4 Jev promotion-gate
   draft landing + the Jev identity question (TypeSafe Jev 1.14 vs
   Sheldon's Jev). Do not pitch until both resolve.
5. qqq-anomaly-lab: restatement-watch agent. Passed over: used
   Nov 9; the Nov 9 draft already puts that agent on Agent Engine.

## Chosen idea (ranked #1 of 5 candidates)
Title: [build] Make the receipt travel with the skill: share-time re-verification for shared Gemini skills

## Issue draft (saved, NOT filed — hard rule 2026-10-18)
- Title: `[build] Make the receipt travel with the skill: share-time re-verification for shared Gemini skills`
- Labels: muse + build
- Target repo: sheldongomes1/skill-gate (the idea's own repo)
- Body sections: Pitched (2026-11-17), Where, What, Novel aspect,
  Why it matters, Smallest next step — full text in the chat message below.

## Chat message delivered (via run result; filing NOT attempted)
**Build idea for today** — Make the receipt travel with the skill: share-time re-verification for shared Gemini skills.
- Where: skill-gate — a new `skillgate share` subcommand in `skillgate/cli.py` (the 12th subcommand, next to `check-stale` and `verify-receipt`), implemented in a new `skillgate/share.py`, plus a guardian agent (ADK on Agent Engine; no ADK exists in the repo today) with a Drive tool over the skill's files. The demo subject is the repo's own invoice-review skill (`demo/skillgate.yaml`, 16 golden cases) and its own Gem, `skill/gemini-gem.md`.
- What: Yesterday Google made Gemini skills shareable with View/Edit permissions, and files pulled in from Drive update in real time — so a skill is now a living artifact other people can change. But skill-gate's verification is point-in-time and single-copy: `check-stale` only compares the latest receipt against your local working copy, and `verify-receipt` detects edits but travels nowhere. The moment you share a verified skill, the receipt stays behind — and the first Edit-permission change, or a Drive file updating underneath it, silently un-verifies the skill everyone is now running, with no re-run and no signal. Build `skillgate share`: it bundles the receipt, the golden-set manifest, and a one-line "VERIFIED as of <hash>" stamp into a portable share bundle that travels with the skill, so any recipient can run `verify-receipt` against the copy they received. And the bundle is only the first half — the guardian agent owns the lifecycle after sharing: it holds the verified receipt in session state, watches the skill's Drive files for changes, and on any change re-runs `check-stale` plus the golden set, re-issuing a fresh receipt or marking the shared copy STALE and telling the owner. A recipient asks the agent "is this skill still verified?" instead of trusting a stamp from the day it was shared.
- Novel aspect: Verification as a living service, not a point-in-time receipt — an agent with session memory and a Drive tool that remembers the verified state across shares and re-proves it on every drift. It's the frontier version of Sheldon's own rule: the receipt already lists the SHA-256 of every file it rests on, but a hash only helps if someone recomputes it when the file changes, and nobody does that by hand on a shared skill. Today is also the sharpest possible test case: Gems auto-convert to Skills today, and the conversion itself rewrites the artifact the receipt was issued against — so the first job of the guardian is to answer whether skill-gate's own Gem survived the migration byte-identical or went STALE on day one.
- Why it matters: A "verified" skill that someone else can silently edit after you share it is verified in name only — and this lands the day Google made skills shareable. To a Google hiring manager it reads as: he took the verification standard he wrote, found the exact day it stopped being true, and built the agent that keeps it true after sharing.
- Smallest next step: Don't build the watcher yet — prove the gap is real today, on the migration. Take the auto-converted Skill for `skill/gemini-gem.md`, diff its text against the Gem instructions, and run `check-stale` against the dogfood receipt; if a single byte differs, the receipt is STALE on migration day and the share bundle is the fix. One diff, one run, and you know the idea is live before you write the agent.
GitHub issue draft saved — it'll be filed on your next tap.

## Open follow-ups carried forward
- signal-intelligence-system Decisions-API bakeoff: still blocked on
  the Nov 4 Jev promotion-gate draft landing + the Jev identity
  question (TypeSafe Jev 1.14 vs Sheldon's Jev). Do not pitch until
  both resolve.
- pm-confessional Dec 1 threshold re-derivation — folded into the
  Nov 14 draft (ADK harness sweep on Hydrogen). Closes when that
  draft is filed; Dec 1 is 14 days out.
- surface-ledger + Hydrogen bakeoff for AI commit notes kept as a
  candidate for a later run.
- "psis" anchor still unconfirmed with Sheldon (ProductMangementOS
  assumed, last pitched Oct 30).
- Today's pitch doubles as a concrete form of the Nov 17
  Gems-to-Skills verification check: the smallest next step IS the
  diff-and-check-stale on skill-gate's own Gem.
