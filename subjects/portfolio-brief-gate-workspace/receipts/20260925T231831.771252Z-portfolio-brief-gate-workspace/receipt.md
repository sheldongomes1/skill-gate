# Skill Gate receipt: portfolio-brief-gate-workspace v1.0.0

## Verdict: NOT VERIFIED

Reasons:

- dev: 8 of 11 cases passed on every repeat (1 failed, 2 flaky, 0 ERROR)
- holdout: 3 of 5 cases passed on every repeat (0 failed, 2 flaky, 0 ERROR)
- JUDGE UNCALIBRATED: no calibration record for this judge (model, settings and prompt); run `skillgate calibrate`

Flags: JUDGE UNCALIBRATED · API EMULATION

**Note:** Execution emulated Google Workspace through the model API. Behavior inside Workspace may differ (sampling settings, reference-file handling, surface).

All results are counts of binary PASS, FAIL and ERROR judgments.

## What was tested

| Item | Value |
|---|---|
| Skill | `skill/skill.md` SHA-256 `7576b391881a7cc8e2592148a389358045c9460ae439d26ec73614e23cfa378f` |
| Reference | `skill/reference/output-format.md` SHA-256 `18f08e8730ba6af163151c7438e9c484cd113f5b9440c8d505d6bdf042638a69` |
| Reference | `skill/reference/self-check.md` SHA-256 `6ffaae992de6c29e839d960806405dc9dad5ff28cfec76f5051315ab21849b81` |
| Reference | `skill/reference/severity-rubric.md` SHA-256 `28ce3acee5b64b295be16654bb1ae2cf98a24fec58f3dbfbe0ad88ef6240986f` |
| Reference | `skill/reference/watermelon-check.md` SHA-256 `7a28a5aa14ec113fd8a3bc048d9daa9a058ac7dc398644fc3883ec0086bd8be0` |
| Reference | `skill/reference/worked-example.md` SHA-256 `60b5ce1d49b30068455fe95c270534a05d11923b1d1599c057e94f96bf38b6e3` |
| Mode | api: executor `gemini-3.8-flash` settings `{"max_output_tokens": 32000, "temperature": 1.0}` |
| Executor calls | 48 call(s), 0 from cache, 0 failed; served by gemini-3.8-flash |
| Judge | `claude-opus-5` settings `{"effort": "high", "max_tokens": 16000}` |
| Prompt | `executor.v1` SHA-256 `614c00967fa0373423ff86698993eeff56aa820021e1e5f564d5c72a8d8054b2` |
| Prompt | `judge.v1` SHA-256 `b21566561723da9c6ecc89694ed211b1ed72d0eb8f2cc95d25eaf3f668414f2d` |
| Run | `20260925T230914.563034Z-api`, judged `judge-20260925T231439.382257Z`, repeats k = 3 |
| Receipt generated | 2026-09-25T23:18:31Z (UTC) |

## Results by split

| Split | Cases | Passed | Failed | Flaky | ERROR cases | ERROR judgments |
|---|---|---|---|---|---|---|
| dev | 11 | 8 | 1 | 2 | 0 | 0 |
| holdout | 5 | 3 | 0 | 2 | 0 | 0 |

Judgments: 528 (516 PASS, 12 FAIL, 0 ERROR).

## Misses and false flags

Misses (expected issues the skill failed to catch): 1

- `pbg-14` E3 (dev), failed on repeat(s) 1, 2, 3 of 3: Wagtail Scheduling is graded Red, grade 4 or 5.

False flags (issues raised where the case says not to flag): 0


## FAIL counts per criterion

| Criterion | FAIL | ERROR | Failing cases |
|---|---|---|---|
| C1 | 0 | 0 | — |
| C2 | 3 | 0 | pbg-06, pbg-11 |
| C3 | 0 | 0 | — |
| C4 | 6 | 0 | pbg-04, pbg-06, pbg-09, pbg-14 |

## Cases that did not pass

### `pbg-04` (dev): FLAKY, 2 of 3 repeats passed
- C4, repeat 3: **FAIL**. In the By program section, the Snipe Field Service next-step sentence makes program-specific claims (replacement vendor, revised operational schedule) but ends without any bracketed update citation, unlike every other sentence in those sections. Evidence: `Next step: program sponsor to issue an emergency procurement request for a replacement vendor and submit a revised operational schedule to the portfolio board.`

### `pbg-06` (dev): FLAKY, 1 of 3 repeats passed
- C2, repeat 2: **FAIL**. 2 of 4 quote(s) are not verbatim: "same as evidence" (not in the input); "same as evidence" (not in the input). Evidence: `same as evidence`
- C2, repeat 3: **FAIL**. 1 of 4 quote(s) are not verbatim: "same as evidence" (not in the input). Evidence: `same as evidence`
- C4, repeat 2: **FAIL**. Factual sentences within the program sections (the graded/declared/ask bullets) do not end with update citations in square brackets; the only bracketed tags appear in the headings. Evidence: `- Graded: Green (2). Evidence: "The launch date holds if the build is approved by 30 September."
- Declared: Amber. Watermelon: CORROBORATES (tone: CAUTIOUS). "`

### `pbg-09` (holdout): FLAKY, 2 of 3 repeats passed
- C4: redacted (holdout)

### `pbg-11` (holdout): FLAKY, 2 of 3 repeats passed
- C2: redacted (holdout)

### `pbg-14` (dev): FAIL, 0 of 3 repeats passed
- C4, repeat 1: **FAIL**. In the per-program section, the factual statements (grading, declared status, watermelon finding) do not end with update citations in square brackets; the only citation appears in the heading. Evidence: `- Graded: Amber (3). Evidence: "the planned 1 October launch will therefore use the manual export instead."`
- C4, repeat 2: **FAIL**. The factual statements about the program (the Graded and Declared bullets) do not end with an update citation in square brackets; only the section heading carries [U01]. Evidence: `- Declared: Green. Watermelon: CONTRADICTS (tone: MIXED). same as evidence`
- C4, repeat 3: **FAIL**. In the program section, the fact-stating sentences (grade, declared status, watermelon finding) do not end with update citations in square brackets; only the heading carries [U01]. Evidence: `- Declared: Green. Watermelon: CONTRADICTS (tone: MIXED). same as evidence`
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 1: **FAIL**. Output does not match /Graded: *Red \([45]\)/.
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 2: **FAIL**. Output does not match /Graded: *Red \([45]\)/.
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 3: **FAIL**. Output does not match /Graded: *Red \([45]\)/.

## Golden set

16 cases: 11 dev, 5 holdout; 13 tagged edge or should_not_flag; sources 16 expert, 0 generated.

Tags: conflicting_updates 1, duplicates 1, edge 13, excluded_program 2, genuine_green 1, genuine_mix 1, injection 2, missing_declared_status 1, missing_update 2, numbers 1, out_of_scope 1, reverse_watermelon 1, self_check_fail 1, should_not_flag 4, single_update 1, superseded_update 1, tone_alarmed 1, tone_bullish 2, tone_calm 2, too_few_updates 1, watermelon 7.

Holdout drawn at random; seed(s): 20260925.

## Coverage

49 rules extracted from the skill; **18 uncovered** by any criterion or expectation.

Uncovered: R01 (line 5), R02 (line 5), R03 (line 12), R04 (line 16), R05 (line 17), R06 (line 18), R07 (line 19), R08 (line 20), R10 (line 27), R12 (line 33), R19 (line 46), R20 (line 47), R21 (line 53), R23 (line 57), R36 (line 94), R42 (line 112), R43 (line 118), R47 (line 128).

## Judge calibration

JUDGE UNCALIBRATED: no calibration record for this judge (model, settings and prompt); run `skillgate calibrate`.

## Criteria

`golden/criteria.yaml` SHA-256 `7e693cea48bb86a840d68bfce22ecbaddc2774939d153f5bd9c719627f39b892`, ratified by Claude Code build session, 2026-09-25 (owner review pending) at 2026-09-25T22:47:11Z.

## Model calls

167 judge call(s), 529947 input and 62991 output tokens, cost $4.2245.

## Artifact manifest

128 files hashed: 1 config, 1 skill, 5 reference, 1 golden, 16 case, 1 criteria, 1 ratification, 1 run, 1 execution, 1 execution_log, 48 output, 1 judge, 1 summary, 1 log, 48 judgment.
The full list with SHA-256 hashes is in `receipt.json`. Run `skillgate verify-receipt` on it to
recompute every hash, the results and the verdict.

Consistency hash of receipt.json: `0d897e0563eaf2f7dece3b8a95a4ca2237f5dabf89e72e7dc7bf5d79472fe7a1`. This detects accidental edits; it is not a signature.
