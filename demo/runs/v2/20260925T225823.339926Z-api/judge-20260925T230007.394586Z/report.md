# Judge report: run `20260925T225823.339926Z-api`

Judge `claude-opus-5` · 3 repeat(s) · 2026-09-25T23:01:11Z

| Split | Cases | Passed | Failed | Flaky | ERROR cases | ERROR judgments |
|---|---|---|---|---|---|---|
| dev | 11 | 10 | 0 | 1 | 0 | 0 |
| holdout | 5 | 5 | 0 | 0 | 0 | 0 |

Misses (expected issue not caught): 0. False flags (issue raised on a should-not-flag check): 0.

## Dev cases that did not pass

### `inv-08`: FLAKY (2 of 3 repeats passed)
- C1, repeat 2: **FAIL**. Output does not match /\A\s*Invoice: \S[^\n]*\n\s*Decision: (APPROVE|HOLD)[ \t]*$/.

## Holdout cases

Details are withheld so the skill cannot be tuned against them.

- `inv-02`: PASS
- `inv-03`: PASS
- `inv-09`: PASS
- `inv-11`: PASS
- `inv-13`: PASS
