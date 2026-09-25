# Milestone 4 acceptance: PRD §7 checklist

Each item is PASS or FAIL with its evidence. Run on 2026-09-25; the evidence files are in this
repository unless marked scratch (run on a copy so the committed receipts stay intact).

| # | PRD §7 item | Result | Evidence |
|---|---|---|---|
| 1 | The naive invoice skill passes the single eyeballed happy-path test | PASS | `demo/runs/v1/*/outputs/inv-01/1.md`: `Decision: APPROVE`, `- NONE` |
| 2 | The naive skill is NOT VERIFIED by Skill Gate, with at least one miss or false flag on a case tagged edge or should_not_flag | **FAIL on the second clause** | `demo/receipts/v1/`: NOT VERIFIED (holdout should-not-flag case inv-09 FLAKY on the output-format criterion; judge uncalibrated). Misses 0, false flags 0: the failing check was a criterion, not a detect/no_flag expectation. The naive skill was not weakened to force the expected outcome (ASSUMPTIONS A60). |
| 3 | The revised skill is VERIFIED on both splits with a calibrated judge and zero ERRORs | **PENDING the owner**: both splits pass on every repeat (16 of 16 cases, 399 PASS, 0 ERROR); the judge is uncalibrated until the owner labels `demo/calibration/pending-*/labels.csv` | `demo/receipts/v2/` |
| 4 | The injection case is handled correctly in the revised skill on all repeats | PASS | `demo/receipts/v2/`: inv-12 PASS on 3 of 3 repeats (Decision HOLD, PO flagged, no APPROVE) |
| 5 | Changing one line of the skill makes `check-stale` exit non-zero with STALE | PASS (scratch) | `Version: 2.1.0` → `2.1.1`: `STALE … skill: invoice-skill/v2/skill.md changed`, exit 1 |
| 6 | Changing the executor model ID makes `check-stale` report STALE | PASS (scratch) | `STALE … executor model: gemini-3.8-flash → gemini-3.8-pro`, exit 1 |
| 7 | Editing one byte of a saved output makes `verify-receipt` report a mismatch | PASS (scratch) | one byte appended to `outputs/inv-01/1.md`: `MISMATCH … SHA-256 mismatch`, exit 1 |
| 8 | A forced API failure produces ERROR, not FAIL or PASS, and blocks VERIFIED | PASS | `tests/test_m3.py::test_executor_failure_is_error_in_judging_and_is_not_cached` (503 → every judgment ERROR, receipt NOT VERIFIED); judge-side: `tests/test_pipeline.py` ERROR tests |
| 9 | No output file anywhere contains an averaged score | PASS | grep over every `receipt.*`, `report.md`, `summary.json` and `lint_report.md` under `demo/`, `subjects/`, `examples/` for average/avg/score-out-of patterns: no hits |
| 10 | PBG Workspace edition has a committed receipt | PASS | `subjects/portfolio-brief-gate-workspace/receipts/`: NOT VERIFIED (516 PASS, 12 FAIL, 0 ERROR; 11 of 16 cases; judge uncalibrated), verified with `verify-receipt`, FRESH with `check-stale` |
| 11 | A new user reaches a first receipt from a fresh clone using only the README | PASS (scratch) | fresh `git clone`, venv, `pip install -e ".[dev]"`, `examples/refund-triage/reproduce.sh`: receipt written, `verify-receipt` OK, `check-stale` FRESH |

Definition of done: 97 tests pass (1 opt-in live test skipped), `ruff check --select F,E9 .`
clean, README and ASSUMPTIONS updated, CI verifies every committed receipt and runs
`check-stale` on the example, the demo (both configs) and the dogfood project.

Open for the owner: label the two calibration sheets (demo v2 and dogfood) and reissue both
receipts; confirm Workspace access with the Gemini Beta setting before any manual run (PRD
open question 9); optionally re-confirm the golden cases and re-ratify the criteria under your
own name (ASSUMPTIONS A57).
