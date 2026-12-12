# daily-build-idea — 2026-11-06 (05:00 EST run)

## KB scan
- Read `~/workspace/user/github/sheldon-ai-work.md` (KB last scanned
  2026-11-02; surface-ledger first recorded there, created 2026-11-01).
- Prior pitches Oct 2–Nov 5 reviewed; nothing repeated. Most recent
  anchors: Oct 31 portfolio-brief-gate, Nov 1 redink-ui, Nov 2
  qqq-eval-suite, Nov 3 surface-ledger, Nov 4 signal-intelligence-system,
  Nov 5 scoring-pipeline (Step 4 rebuild). skill-gate last chosen
  Oct 11 ("Verify the dice") — rested 26 days. pm-confessional has
  never been a chosen anchor, but its Dec 1 follow-up was logged
  yesterday and is carried below as candidate #2, not today's pitch.

## Anchor chosen: skill-gate (verification for AI skills)
Repo facts (verified in a fresh clone today, read-only):
- Demo is the invoice-review skill from the "Did it finish?" newsletter:
  `demo/skillgate.yaml` (executor gemini-3.8-flash, judge
  claude-opus-5, repeats 3, holdout_share 0.30), 16 golden cases
  `demo/golden/cases/inv-01.yaml` … `inv-16.yaml`, inputs as `.md`
  files under `demo/inputs/new/` (e.g. `INV-HOS-2026-0107.md`).
- Case schema already supports file inputs (`input.files` list), and
  receipts already hash input file bytes (`cases.py`
  `input_file_hashes` via `sha256_file`).
- THE GAP — the executor is text-only by construction:
  - `skillgate/cases.py` `rendered_input`: every input file is
    `p.read_text(encoding='utf-8')` and concatenated into one string.
    A binary .doc/.ppt/.ods cannot even be a case input today.
  - `skillgate/executor.py` `GeminiExecutor.run(system, user)`:
    `generate_content(contents=user)` with a plain string — no file
    parts, no Files API. (`google.genai` client already imported, so
    `client.files.upload` + `fileData` is a small in-idiom change.)
- The skill itself already anticipates unreadable input: its "Inputs
  and trust" section says an input with no invoice number, line items
  or totals gets `Invoice: none`, `Decision: HOLD`, and the single
  finding `- PO: No readable Halcyon invoice was found in the input.`
  So a garbled render has a correct answer (HOLD/ERROR) and a wrong
  one (a guessed verdict) — the check is binary.

## 7-day release scan (Oct 30–Nov 6, via web search today)
- Gemini API changelog, Nov 5, 2026: **Expanded Office and
  OpenDocument file support** — Gemini API now accepts PowerPoint
  97-2003 (PPT), OpenDocument Presentation (ODP), and OpenDocument
  Spreadsheet (ODS) files as input, and adds page-image processing
  for Word 97-2003 (DOC) files. ODS: model receives the data and
  formulas from the first sheet. AND **More file types and file URIs
  in function responses**: tools can now return Office and
  OpenDocument files, audio, and video to the model; function
  response parts accept `fileData` (Files API URI instead of inline
  bytes); `displayName` on inline/file data; video parts accept
  `mediaProcessing` (STATIC/AGENTIC); Interactions API
  `function_result` steps accept `document`, `audio`, and `video`
  blocks. THE chosen hook — before Nov 5, a skill claiming to review
  "an invoice" could not be verified on the formats invoices
  actually arrive in, because the API could not take them.
- Gemini API changelog, Nov 5, 2026 (same page): Gemini Omni 1.2
  Flash GA — 15-second video, 30% lower video output pricing. Not
  relevant to any repo; below the bar.
- Gemini API changelog, Nov 4, 2026: Voice remixing for Gemini 3.8
  TTS — not relevant.
- Gemini API changelog, Nov 2, 2026: 2.5 Pro/Flash deprecation, Dec 1
  reroute — used Nov 4/5; context only today (it is what makes the
  pm-confessional candidate time-sensitive).
- ADK 2.6.0 (November): OpenTelemetry `gen_ai` semantic-convention
  metrics — noted as context, not the hook.

## Candidates (ranked)
1. CHOSEN — skill-gate: format-invariance golden cases for the
   invoice-review skill. Depends on actual repo facts: the text-only
   `rendered_input` + string-only executor, the 16-case golden set
   with holdout machinery, the existing HOLD layout for unreadable
   input, and receipts that already hash file bytes. No other repo
   has a verifier whose input class the API itself could not express
   until yesterday.
2. pm-confessional: Dec 1 threshold promotion gate — re-derive the
   3-tier rerank thresholds (HIGH 0.70 / LOW 0.45) on the rerouted
   models and gate the change behind the existing
   `scripts/src/eval-thresholds.ts` eval. Verified yesterday:
   `lib/integrations-gemini-direct/src/client.ts` pins
   `gemini-2.5-flash` (line 20) and `gemini-2.5-flash-lite` (line 23);
   replit.md warns not to change models without re-measuring
   `X-Search-Timing` and to re-validate any threshold change with
   the eval script. Passed over: the gate pattern repeats Nov 4's
   Jev promotion gate and Nov 5's confirmation gate, and the
   re-derivation is a chore the eval script already supports. LOGGED
   as a live follow-up: the re-derivation is still owed before Dec 1.
3. pm-confessional: coach returns the confession as audio — Nov 5's
   audio-in-function-responses lets a tool return the episode audio
   as evidence instead of a text quote. REJECTED: no timestamps and
   no audio anywhere in the repo (regrets carry `episode_url`,
   nullable, and `headline_evidence` text only); deriving a clip
   timestamp from transcript position is guesswork, not a build.
4. coherence-gate: MCP booking-record tool returns the term-sheet PDF
   as a file part (Nov 5 function-response files) instead of
   extracted text. Passed over: Oct 28 pitch recent, and extraction
   already works from text — a fidelity improvement, not a new
   capability.
5. scoring-pipeline: Step 5 conviction synthesis as an ADK agent.
   REJECTED per Nov 5's own note: Step 5's inputs (Steps 3–4) do not
   exist in-repo yet, and Step 4 was only pitched yesterday.

## Chosen idea (ranked #1 of 5 candidates)
Title: [build] Prove the skill reads the invoice, not the file format: format-invariance golden cases for invoice-review

## Issue draft (saved, NOT filed — hard rule 2026-10-18)
- Title: `[build] Prove the skill reads the invoice, not the file format: format-invariance golden cases for invoice-review`
- Labels: muse + build
- Target repo: sheldongomes1/skill-gate (the idea's own repo)
- Body sections: Pitched (2026-11-06), Where, What, Novel aspect,
  Why it matters, Smallest next step — full text in the chat message below.

## Chat message delivered (via run result; filing NOT attempted)
**Build idea for today** — Prove the skill reads the invoice, not the file format: format-invariance golden cases for invoice-review.
- Where: skill-gate — a file-part path in `skillgate/executor.py` (`GeminiExecutor.run` takes a plain string today; add Files API upload → `fileData` URI) and `skillgate/cases.py` (`rendered_input` reads every input file as UTF-8 text today), plus new golden cases under `demo/golden/cases/` with file inputs under `demo/inputs/`, in the existing `demo/skillgate.yaml` config (executor gemini-3.8-flash, judge claude-opus-5, repeats 3, 30% holdout).
- What: The Gemini API changelog on Nov 5 added native PPT, ODP, and ODS inputs and DOC-as-page-images — the formats invoices actually arrive in. But skill-gate can't verify a skill on any of them: every case input is read as UTF-8 text and the executor sends one plain string, so a binary file can't even be a golden case. Add the file path and format-twin cases: the same invoice content as .md, .doc, .ppt, and .ods, each demanding the identical verdict — same Decision, same finding codes — across all 3 repeats. The skill already has the right answer for a garbled render (its HOLD layout: "No readable Halcyon invoice was found in the input"), so a corrupt file must surface as HOLD/ERROR, never a guessed verdict. The receipts already hash input file bytes, so the twins slot straight into the existing receipt machinery.
- Novel aspect: The verification runs as a Gemini managed agent on the Interactions API — one stateful session per case, the invoice file uploaded once as a `fileData` URI and held in session context across all three repeats instead of re-uploaded and re-parsed every time, the skill's verdict a turn in that session, and the stored interaction log filed as the receipt for the run. The agent only executes: the Claude judge still judges and the binary checks still decide — the same separation the repo's doctrine demands, with file-native agent sessions as the eval harness's execution substrate. That is the frontier version of "verified": the file lives in the agent's session, not in a pasted text dump.
- Why it matters: The frontier lesson is that a "verified" skill only ever verified on clean Markdown is verified on a format nobody sends — format-invariance is the difference between a demo claim and a production claim. To a Google hiring manager it reads as: he took his own verifier, found the input class it couldn't even express, and closed it with file-native agent sessions the week Google shipped the capability.
- Smallest next step: Don't build the executor path yet — prove the model can read the format. Take inv-01's clean invoice (`demo/inputs/new/INV-HOS-2026-0107.md`), render it as a .doc, upload it once via the Files API, and run the v2 skill on gemini-3.8-flash; the verdict must match the .md twin's APPROVE with no findings exactly. One matching verdict proves the format is readable; the executor path and the twin cases wrap it.
GitHub issue draft saved — it'll be filed on your next tap.
