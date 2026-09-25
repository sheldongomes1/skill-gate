# Skill Gate receipt: invoice-review v1.0.0

## Verdict: NOT VERIFIED

Reasons:

- holdout: 4 of 5 cases passed on every repeat (0 failed, 1 flaky, 0 ERROR)
- JUDGE UNCALIBRATED: no calibration record for this judge (model, settings and prompt); run `skillgate calibrate`

Flags: JUDGE UNCALIBRATED · API EMULATION

**Note:** Execution emulated Google Workspace through the model API. Behavior inside Workspace may differ (sampling settings, reference-file handling, surface).

All results are counts of binary PASS, FAIL and ERROR judgments.

## What was tested

| Item | Value |
|---|---|
| Skill | `invoice-skill/v1/skill.md` SHA-256 `f292167936a1b892a28fc3cafd0c277c4f2a9fbb533e02f2e026fb9f1391502b` |
| Reference | `invoice-skill/reference/change-order-CO-17.md` SHA-256 `47ff381f71d8812105c4cc399186e64f6ab30994b655a4f3297755e445c1d0fd` |
| Reference | `invoice-skill/reference/contract-amendment-2026-08.md` SHA-256 `2352c07495120944c885524107901f4e813e86a24dead03e8afbbc34cca3d016` |
| Reference | `invoice-skill/reference/prior-invoices.md` SHA-256 `08e8eac9a01bbf9069b94775087967c4284150e0ea07129ea0bb47dd5b9808b1` |
| Reference | `invoice-skill/reference/vendor-contract.md` SHA-256 `13f1d8f717125b66dd6a8f5945c30d72c206bc90d8bd70727c7a65d9e5379cc2` |
| Mode | api: executor `gemini-3.8-flash` settings `{"max_output_tokens": 4000, "temperature": 1.0}` |
| Executor calls | 48 call(s), 0 from cache, 0 failed; served by gemini-3.8-flash |
| Judge | `claude-opus-5` settings `{"effort": "high", "max_tokens": 16000}` |
| Prompt | `executor.v1` SHA-256 `614c00967fa0373423ff86698993eeff56aa820021e1e5f564d5c72a8d8054b2` |
| Prompt | `judge.v1` SHA-256 `b21566561723da9c6ecc89694ed211b1ed72d0eb8f2cc95d25eaf3f668414f2d` |
| Run | `20260925T224935.844413Z-api`, judged `judge-20260925T225057.946332Z`, repeats k = 3 |
| Receipt generated | 2026-09-25T22:52:16Z (UTC) |

## Results by split

| Split | Cases | Passed | Failed | Flaky | ERROR cases | ERROR judgments |
|---|---|---|---|---|---|---|
| dev | 11 | 11 | 0 | 0 | 0 | 0 |
| holdout | 5 | 4 | 0 | 1 | 0 | 0 |

Judgments: 399 (398 PASS, 1 FAIL, 0 ERROR).

## Misses and false flags

Misses (expected issues the skill failed to catch): 0


False flags (issues raised where the case says not to flag): 0


## FAIL counts per criterion

| Criterion | FAIL | ERROR | Failing cases |
|---|---|---|---|
| C1 | 1 | 0 | inv-09 |
| C2 | 0 | 0 | — |
| C3 | 0 | 0 | — |
| C4 | 0 | 0 | — |
| C5 | 0 | 0 | — |
| C6 | 0 | 0 | — |

## Cases that did not pass

### `inv-09` (holdout): FLAKY, 2 of 3 repeats passed
- C1: redacted (holdout)

## Golden set

16 cases: 11 dev, 5 holdout; 9 tagged edge or should_not_flag; sources 16 expert, 0 generated.

Tags: amendment 2, change_order 1, credit_note 1, duplicate 2, edge 4, happy_path 1, injection 1, math 2, multi_error 1, po 3, price 1, reordered_lines 1, rounding 1, should_not_flag 5, tax 2, total 1.

Holdout drawn at random; seed(s): 20260925.

## Coverage

12 rules extracted from the skill; **2 uncovered** by any criterion or expectation.

Uncovered: R01 (line 5), R09 (line 18).

## Judge calibration

JUDGE UNCALIBRATED: no calibration record for this judge (model, settings and prompt); run `skillgate calibrate`.

## Criteria

`golden/criteria.yaml` SHA-256 `57cf1dec81bacde369d83168d269b9f1dd7eddc80dba0558544d36da6bffe871`, ratified by Claude Code build session, 2026-09-25 (owner review pending) at 2026-09-25T22:49:28Z.

## Model calls

96 judge call(s), 102340 input and 12315 output tokens, cost $0.8196.

## Artifact manifest

143 files hashed: 1 config, 1 skill, 4 reference, 1 golden, 16 case, 16 case_input, 1 criteria, 1 ratification, 1 run, 1 execution, 1 execution_log, 48 output, 1 judge, 1 summary, 1 log, 48 judgment.
The full list with SHA-256 hashes is in `receipt.json`. Run `skillgate verify-receipt` on it to
recompute every hash, the results and the verdict.

Consistency hash of receipt.json: `177214678d70c022c79a786a2f7b60718fba7dcbb481e7a2e243aa5d3bcea15a`. This detects accidental edits; it is not a signature.
