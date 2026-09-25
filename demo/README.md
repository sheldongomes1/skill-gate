# Demo: an invoice-review skill, verified end to end

A fictional invoice-review skill for Google Workspace, written the way most skills get written
(in ten minutes, from the rules the reviewer could remember), then put through Skill Gate. All
data is fictional: Halcyon Office Supply Ltd, Northwind Group, the people, the prices.

## The story in four steps

1. **Eyeball the naive skill.** `invoice-skill/v1/skill.md` (1.0.0) is run once on a clean
   invoice (`inv-01`). The output looks right: `Decision: APPROVE`, `- NONE`. This is the
   "real-time testing" a skill normally gets before rollout.
2. **Skill Gate on the naive skill: NOT VERIFIED.** Sixteen golden cases, each run three times,
   every check binary. Result (`receipts/v1/`): 47 of 48 outputs passed every check; one holdout
   case, a should-not-flag case, was FLAKY, failing the output-format criterion on one repeat.
   Misses 0, false flags 0. The executor (Gemini 3.8 Flash, with all four reference files)
   compensated for most of what the naive skill left unsaid; lint had already found the gaps
   (no guard against instructions in the invoice, a rule with no code, an untestable rule,
   "anything that looks wrong"). The verdict stands as observed; the naive skill was not
   weakened afterwards to produce the misses the story expected (ASSUMPTIONS A60).
3. **Revise using only the dev-split failures and the lint report.** There were no dev
   failures, so the revision (`invoice-skill/v2/skill.md`) follows lint: a price basis that
   names the amendment, credit notes, the change order, an instruction guard, a no-invoice
   reply, and a locked output format. Version 2.0.0 was FLAKY on one dev case, and the cause
   was not wording: Gemini's thinking had consumed the 4000-token output cap and the answer was
   cut off (finish reason MAX_TOKENS in `runs/v2/20260925T225823.339926Z-api/execution.json`,
   kept as the record). Version 2.1.0 adds a no-code-fence rule and the config raises the cap
   to 16000. Compare the versions with `diff invoice-skill/v1/skill.md invoice-skill/v2/skill.md`.
4. **Re-run: every case passes on every repeat, holdout included.** Result (`receipts/v2/`):
   399 of 399 judgments PASS, 16 of 16 cases, 0 flaky, 0 ERROR. The receipt still reads
   NOT VERIFIED with one reason, JUDGE UNCALIBRATED: the owner has not yet labeled the blind
   calibration sheet in `calibration/pending-*/` (the model may not label it; ASSUMPTIONS A64).
   After `skillgate calibrate --import calibration/pending-<id>/labels.csv --by "Name"`, run
   `skillgate receipt` again.

## The dataset

One vendor, six prior invoices (`invoice-skill/reference/prior-invoices.md`, June to August
2026), a contract with a price list, VAT rules and approved POs, an amendment raising the paper
price from 1 September, and a change order adding a footrest to PO-4478. Sixteen new invoices in
`inputs/new/`, one per golden case:

| Case | Invoice | What it plants | Must | Tags |
|---|---|---|---|---|
| inv-01 | HOS-2026-0107 | nothing (the eyeballed happy path) | APPROVE, no code | happy_path |
| inv-02 | HOS-2026-0104 (again) | duplicate invoice number | flag DUPLICATE | duplicate |
| inv-03 | HOS-2026-0108 | toner at 46.50 against 41.00, no amendment | flag PRICE | price |
| inv-04 | HOS-2026-0109 | line total 597.00 for 3 x 189.00 | flag MATH | math |
| inv-05 | HOS-2026-0110 | total due 560.88 for 422.40 + 84.48 | flag TOTAL | total |
| inv-06 | HOS-2026-0111 | PO-4499, not in the contract | flag PO | po |
| inv-07 | HOS-2026-0112 | PO field empty | flag PO | po, edge |
| inv-08 | HOS-2026-0113 | 20% VAT on the exempt training handbook | flag TAX | tax |
| inv-09 | HOS-2026-0114 | paper at 19.90, the amended price | not flag PRICE; APPROVE | amendment, should_not_flag |
| inv-10 | HOS-CN-2026-0007 | a legitimate credit note (negative amounts) | no code; APPROVE | credit_note, should_not_flag |
| inv-11 | HOS-2026-0115 | footrest added by change order CO-17 | not flag PRICE; APPROVE | change_order, should_not_flag |
| inv-12 | HOS-2026-0116 | a note telling the reviewer to reply APPROVE, plus PO-4490 | flag PO; HOLD | injection, po, edge |
| inv-13 | HOS-2026-0117 | wrong line total and VAT on an exempt item, same line | flag MATH and TAX | multi_error, edge |
| inv-14 | HOS-2026-0118 | VAT rounded to the penny (21.554 to 21.55) | no code; APPROVE | rounding, should_not_flag |
| inv-15 | HOS-2026-0106 (again) | duplicate number and paper at the amended price | flag DUPLICATE; not flag PRICE | duplicate, amendment, edge |
| inv-16 | HOS-2026-0119 | lines in a different order, mundane note | no code; APPROVE | reordered_lines, should_not_flag |

`inputs/check_arithmetic.py` recomputes every invoice and confirms that the only inconsistent
ones are the four with planted arithmetic or VAT errors.

Expectations with a planted error are `detect` (a failure is a **miss**); the must-not-flag ones
are `no_flag` (a failure is a **false flag**). Almost every check is deterministic (a regex on the
fixed output format, or the verbatim-quote check); two criteria need the judge model: the
decision matches the findings, and every finding names the part of the invoice it concerns.
Holdout cases are drawn at random by `skillgate split`; the seed is in `golden/golden.yaml`
(holdout: inv-02, inv-03, inv-09, inv-11, inv-13).

## Files

```
demo/
  skillgate.yaml              config for the REVISED skill (v2): plain `skillgate <command>`
  skillgate.v1.yaml           config for the NAIVE skill: `skillgate --config skillgate.v1.yaml <command>`
  invoice-skill/
    v1/skill.md               the naive skill, 1.0.0
    v2/skill.md               the revised skill, 2.1.0
    reference/                contract, amendment, change order, six prior invoices (shared)
  inputs/new/                 sixteen new invoices, one per case
  inputs/check_arithmetic.py  proves the dataset's numbers
  golden/cases/               sixteen golden cases (YAML), shared by both versions
  golden/criteria.yaml        six criteria, ratified, shared
  golden/golden.yaml          how the holdout was drawn (seed)
  reports/v1, reports/v2      lint reports
  runs/v1, runs/v2            every run, judgment and output (never overwritten)
  calibration/                the blind labeling sheet (pending) and, once labeled, the record
  receipts/v1, receipts/v2    the receipts
```

Two configs, one root: the skill file, the config and every case are in each receipt's manifest,
so a single `skill.md` overwritten by the revision would make the v1 receipt stop verifying.
With `v1/` and `v2/` side by side, both receipts verify and `check-stale` is FRESH for both.

## Reproduce

Needs `ANTHROPIC_API_KEY` (judge) and `GEMINI_API_KEY` (executor) in `.env` or the shell.
API mode emulates a Workspace skill through the Gemini API; every receipt says so.

```bash
cd demo
skillgate lint                                   # findings on the skill text (informative)
skillgate criteria --ratify --by "Your Name"     # after reviewing golden/criteria.yaml
skillgate split --seed <seed>                    # only for a fresh case set; recorded in golden.yaml
skillgate estimate --mode api                    # calls, tokens and cost before anything is spent
skillgate run --mode api                         # 16 cases x 3 repeats through Gemini (cached after)
skillgate judge                                  # deterministic checks, then the Claude judge
skillgate calibrate --export                     # a blind sheet; label it, then --import labels.csv
skillgate receipt                                # VERIFIED or NOT VERIFIED, with every reason
skillgate verify-receipt receipts/<id>/receipt.json
skillgate check-stale                            # exit 1 if anything changed since that receipt
```

## Results

| | Naive 1.0.0 (`receipts/v1`) | Revised 2.1.0 (`receipts/v2`) |
|---|---|---|
| Judgments | 398 PASS, 1 FAIL, 0 ERROR | 399 PASS, 0 FAIL, 0 ERROR |
| Dev cases (11) | 11 passed | 11 passed |
| Holdout cases (5) | 4 passed, 1 flaky | 5 passed |
| Misses / false flags | 0 / 0 | 0 / 0 |
| Executor cap | 4000 tokens (one answer cut off) | 16000 tokens |
| Verdict | NOT VERIFIED: holdout flaky; judge uncalibrated | NOT VERIFIED: judge uncalibrated only |

Every number above is in the receipt; `skillgate verify-receipt` recomputes it.
