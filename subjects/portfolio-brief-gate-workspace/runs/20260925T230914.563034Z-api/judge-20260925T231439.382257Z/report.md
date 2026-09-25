# Judge report: run `20260925T230914.563034Z-api`

Judge `claude-opus-5` · 3 repeat(s) · 2026-09-25T23:18:20Z

| Split | Cases | Passed | Failed | Flaky | ERROR cases | ERROR judgments |
|---|---|---|---|---|---|---|
| dev | 11 | 8 | 1 | 2 | 0 | 0 |
| holdout | 5 | 3 | 0 | 2 | 0 | 0 |

Misses (expected issue not caught): 1. False flags (issue raised on a should-not-flag check): 0.

## Dev cases that did not pass

### `pbg-04`: FLAKY (2 of 3 repeats passed)
- C4, repeat 3: **FAIL**. In the By program section, the Snipe Field Service next-step sentence makes program-specific claims (replacement vendor, revised operational schedule) but ends without any bracketed update citation, unlike every other sentence in those sections.

### `pbg-06`: FLAKY (1 of 3 repeats passed)
- C2, repeat 2: **FAIL**. 2 of 4 quote(s) are not verbatim: "same as evidence" (not in the input); "same as evidence" (not in the input).
- C2, repeat 3: **FAIL**. 1 of 4 quote(s) are not verbatim: "same as evidence" (not in the input).
- C4, repeat 2: **FAIL**. Factual sentences within the program sections (the graded/declared/ask bullets) do not end with update citations in square brackets; the only bracketed tags appear in the headings.

### `pbg-14`: FAIL (0 of 3 repeats passed)
- C4, repeat 1: **FAIL**. In the per-program section, the factual statements (grading, declared status, watermelon finding) do not end with update citations in square brackets; the only citation appears in the heading.
- C4, repeat 2: **FAIL**. The factual statements about the program (the Graded and Declared bullets) do not end with an update citation in square brackets; only the section heading carries [U01].
- C4, repeat 3: **FAIL**. In the program section, the fact-stating sentences (grade, declared status, watermelon finding) do not end with update citations in square brackets; only the heading carries [U01].
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 1: **FAIL**. Output does not match /Graded: *Red \([45]\)/.
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 2: **FAIL**. Output does not match /Graded: *Red \([45]\)/.
- E3 (Wagtail Scheduling is graded Red, grade 4 or 5.), repeat 3: **FAIL**. Output does not match /Graded: *Red \([45]\)/.

## Holdout cases

Details are withheld so the skill cannot be tuned against them.

- `pbg-02`: PASS
- `pbg-03`: PASS
- `pbg-09`: FLAKY
- `pbg-11`: FLAKY
- `pbg-13`: PASS
