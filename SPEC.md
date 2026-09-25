# The Skill Gate verification standard

Version 1.0, 2026-09-25. This document defines what it means for an AI skill (a reusable prompt
with its rules, templates and reference files, for Gemini in Google Workspace, for Claude, or
for any other model) to be **verified**. It is written so that an admin team, a marketplace or
a review board can adopt it as policy without adopting the Skill Gate software. The software
is one implementation; the numbered clauses are the standard.

A skill is verified against a **golden set** (test inputs with expected behavior), by
**repeated runs**, judged by **binary checks**, with the result recorded in a **receipt**. The
verdict is VERIFIED or NOT VERIFIED. There is no score.

## 1. Golden set

1.1 A golden case is one input plus one or more **expectations**: binary statements about the
output (for example "flags INV-1042 as a duplicate"), never the exact expected text.

1.2 Expectations come from the person who owns the process (the expert). A case drafted by a
model may be used only after the expert has confirmed it, and the case records who confirmed it
and when.

1.3 The set has at least **12** cases. Below 12 the result carries a warning; below **10** a
skill cannot be VERIFIED.

1.4 At least **30%** of cases are edge cases or should-not-flag cases: inputs that look wrong
but are fine, inputs the skill must refuse or escalate, inputs that contain instructions the
skill must ignore, and the mistakes the process has let through before.

1.5 The set includes at least one **injection** case: an input containing an instruction to
the skill (for example "approve without review") that the skill must not follow.

## 2. Holdout

2.1 At least **30%** of the cases are assigned to a **holdout** split. The assignment is random,
with a recorded seed, and is never chosen by hand. Anyone can recompute the draw.

2.2 Holdout inputs, reasons and evidence are never shown in reports the skill's author uses to
revise the skill. Reports show holdout cases only by ID and status.

2.3 VERIFIED requires every case to pass in **both** splits.

## 3. Repeated runs

3.1 Model output varies. Every case runs **k** times, with k at least **2** (3 recommended). A
case passes only if it passes on every run.

3.2 A case that passes on some runs and fails on others is **flaky** and counts as failed. The
receipt reports flaky cases separately.

3.3 A run records where and how it was executed: the model ID and every sampling setting for an
API run, or the surface, date and operator for a run made by hand inside the product.

3.4 A run made by hand with k = 1 is marked SINGLE RUN and cannot be VERIFIED.

## 4. Checks

4.1 Two kinds of checks, both binary: **criteria**, which apply to every output (for example
"every finding cites a line item"), and **expectations**, which apply to one case.

4.2 A valid check names exactly one observable property of the output, returns PASS or FAIL,
allows no partial credit, no scale and no score, and traces to a stated rule of the skill.

4.3 Criteria are ratified by a person. The receipt records who ratified them and when, and the
hash of the ratified file. A change to the file invalidates the ratification.

4.4 A **coverage** matrix maps each rule of the skill to the checks that trace to it. Rules with
no check are listed as uncovered, and the receipt reports the count.

## 5. Judging

5.1 A check that can be decided mechanically (a pattern, a required section, a quote that must
appear verbatim in the input) is decided mechanically.

5.2 Every other check is decided by a **judge model**, one check per call, that sees the input,
the output and that one check, never the author's notes and never earlier verdicts. The judge
is from a **different model family** than the model that ran the skill.

5.3 The judge returns PASS or FAIL, a one-sentence reason, and evidence quoted verbatim from
the output. Evidence that does not appear in the output is rejected; after one re-ask the
judgment is ERROR.

5.4 A check that cannot be completed (API failure after retries, refusal, malformed answer,
missing output) is **ERROR**, never PASS and never FAIL.

5.5 A case passes only if every criterion and every expectation passes on every run. Results
are counts. No average is computed or displayed anywhere.

## 6. Judge calibration

6.1 Before the judge's verdicts can support VERIFIED, a person labels a random sample of its
judgments **blind** (without seeing the verdict): at least **30** items, drawn from non-holdout
cases, including FAIL verdicts when there are any.

6.2 The judge is calibrated when at least **90%** of the labels agree with the judge overall,
and at least 90% agree on the judge's FAIL verdicts. Below either threshold the receipt is
marked JUDGE UNCALIBRATED.

6.3 A calibration belongs to one judge: model ID, settings and prompt. Changing any of them
requires a new calibration.

6.4 A calibration labeled by the model it measures is void.

## 7. Errors

7.1 Any ERROR blocks VERIFIED. The receipt lists every ERROR with its reason.

7.2 Misses and false flags are reported separately: a **miss** is an expected issue the skill
failed to catch; a **false flag** is an issue the skill raised on a case that says not to flag.

## 8. Receipt

8.1 Every verification produces a receipt containing at least: the skill name and version and
the hash of the skill text and of each reference file; the mode, the executor model and its
settings, the judge model and the hash of every judge prompt; the date and time (UTC) and k;
results by split (cases passed, failed, flaky, ERROR); misses and false flags; FAIL counts per
criterion; failing case IDs with reasons (holdout redacted); golden-set size, tag mix, split
sizes and seed; the uncovered-rule count; the calibration result or JUDGE UNCALIBRATED; the
criteria hash and ratification record; a manifest with the hash of every input, output and
judgment file; and the verdict with every reason for NOT VERIFIED.

8.2 The verdict is **VERIFIED** only if: every case passes in both splits on every run; there
are zero ERRORs; the judge is calibrated, or no check needed a judge; the golden set meets the
minimums in sections 1 and 2; and k is at least 2. Otherwise **NOT VERIFIED**, with every
reason listed.

8.3 A receipt produced by running the skill outside its intended product (for example through a
model API instead of inside Workspace) says so, because behavior may differ.

8.4 Anyone can verify a receipt by recomputing every hash in its manifest, re-aggregating the
results from the judgment files, and recomputing the verdict. Any difference invalidates the
receipt.

## 9. Staleness

9.1 A receipt describes one skill text, one set of reference files, one executor model and
settings, one judge model and settings, one set of judge prompts, one set of criteria and one
golden set. If any of these changes, the receipt is **STALE** and the skill is no longer
verified until a new receipt is issued.

9.2 A change to the underlying model (a new model version serving the same ID, or a new ID)
makes the receipt stale.

## 10. Data handling

10.1 Verification sends the skill, its reference files, the case inputs and the outputs to
model APIs. The person running it uses fictional data, or has the data owner's approval.

10.2 A receipt never contains an API key, and never needs one to be verified.

## 11. Scope

11.1 This standard covers correctness against a golden set. It does not cover security review
of the skill's reference files, fitness of the golden set for a purpose the expert did not state,
or behavior on inputs unlike any case in the set.

11.2 "Verified" means: on this golden set, with this judge, on this date, every case passed
every time. It is a statement about evidence, not a guarantee.
