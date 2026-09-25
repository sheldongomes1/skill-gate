# Subject: Portfolio Brief Gate, Google Workspace edition

The dogfood project (PRD D3): Skill Gate run on the Workspace edition of Portfolio Brief Gate,
with the receipt committed whatever it says.

## What is under test

`skill/skill.md` and `skill/reference/*.md` are a copy of `workspace/` in the
[portfolio-brief-gate](https://github.com/sheldongomes1/portfolio-brief-gate) repository at
commit `336e82e` (Workspace edition 1.0.0). They are copied, not linked, so that every receipt
here verifies from this repository alone. To test a newer edition, copy the files again, note
the commit here, and run the pipeline; `skillgate check-stale` reports the old receipt as
STALE until you do.

## Golden set

16 cases in `golden/cases/`:

| Cases | Source | What they cover |
|---|---|---|
| pbg-01 to pbg-10 | `workspace/examples/ex01` to `ex10` in the source repository: inputs verbatim, expected behaviors translated into checks | two watermelons (bullish and calm), a genuine Green that must not be flagged, a sandbagged Red, a requester exclusion that must fail the self-check, too few updates, a missing declared status, duplicate and conflicting updates, an embedded instruction, out-of-scope input |
| pbg-11 to pbg-16 | new fictional portfolios written for this project | a calm watermelon with a missing program, a superseded update plus an embedded instruction, a bullish cost overrun whose numbers the summary must not invent, single-update mode by request, a portfolio with no watermelon at all, a permitted exclusion of a Green program |

The skill's author has seen pbg-01 to pbg-10 (they are the published examples). All 16 were
pooled and the holdout drawn at random with seed `20260925` (`golden/golden.yaml`), so the
holdout contains both kinds; the receipt names which.

Checks are deterministic where the fixed output format allows it (Flags-table rows, Evidence
ledger grades and verdicts, Coverage lines, gate lines, first lines) and model-judged where
they need reading (which passage decided a verdict, whether a next step names an owner and an
artifact, whether a program is described as healthy anywhere).

## Criteria (`golden/criteria.yaml`)

- C1 (deterministic): the output starts with a gate line, a single-update-mode line, or one of
  the two cannot-run lines.
- C2 (deterministic): every double-quoted passage of 12 characters or more appears verbatim in
  the update whose ID is on the same line, or anywhere in the input when the line has no ID.
- C3 (judge): the four results on the gate line match the Self-check record.
- C4 (judge): every factual sentence in Portfolio summary and By program ends with a citation.

## Running it

```bash
cd subjects/portfolio-brief-gate-workspace
skillgate estimate --mode api          # about $13 at 2026-09-25 prices; budget cap $15
skillgate run --mode api --yes         # Gemini executor, 16 cases × 3 repeats
skillgate judge --yes                  # Claude judge; deterministic checks first
skillgate calibrate --export           # a blind sheet for the owner to label
skillgate calibrate --import calibration/pending-*/labels.csv --by "Name"
skillgate receipt
skillgate verify-receipt receipts/<id>/receipt.json
```

API mode emulates Workspace through the Gemini API; the receipt says so. The faithful path is
`skillgate run --mode manual`, pasting each run sheet input into the Gemini side panel on an
account with the Gemini Beta setting enabled (PRD open question 9).

## Result (receipt of 2026-09-25)

| | |
|---|---|
| Judgments | 516 PASS, 12 FAIL, 0 ERROR |
| Dev cases (11) | 8 passed every repeat, 2 flaky, 1 failed |
| Holdout cases (5) | 3 passed every repeat, 2 flaky |
| Misses / false flags | 1 / 0 |
| Verdict | NOT VERIFIED: cases failed; judge uncalibrated |

Findings for the skill's author, from the dev-split details in the judge report:

- **Literal "same as evidence".** In single-update mode the output format says
  `"<verbatim quote, or same as evidence>"`, and the model wrote `"same as evidence"` inside the
  quotes on every repeat of pbg-06. The verbatim check (C2) rejects it. The format should say
  to write `same as evidence` without quotes, as the Evidence ledger column does.
- **Uncited next steps.** C4 asks every fact-stating sentence in By program to end with a
  citation; next-step sentences and the single-update bullets often do not, and the format
  template itself shows `Next step:` without one. Either the format or the criterion should
  change; as written, the criterion is stricter than the skill.
- **A requester quote attributed to an update.** On one repeat the brief quoted the requester's
  instruction ("Leave Pelican Billing out") on a line tagged U01, so C2 failed it. The skill
  could say that requester text is quoted without an update ID.
- **The one miss is probably the case, not the skill.** pbg-14 expects Red for a launch that
  proceeds on a manual export while the integration waits for re-certification; the skill graded
  Amber (3) on all three repeats with the right evidence quote. The rubric's "workaround in
  place" reading supports Amber. The expectation should be reviewed before the next run.

An earlier run with an 8000-token output cap was discarded before commit: 16 of 48 outputs were
cut off by Gemini's thinking (ASSUMPTIONS A69). The committed run uses a 32000-token cap.
