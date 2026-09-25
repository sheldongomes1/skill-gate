# Skill Gate: a receipt for "this skill works"

## The gap

Google Workspace now lets any team write a skill: a reusable prompt with its rules, templates
and reference files, built in a Google Doc, tested in Workspace Studio, and shared or published.
The announcement covers authoring, sharing and access control. It does not cover correctness.
Testing is one output looked at once before rollout. Nothing says how the skill behaves on the
twentieth input, on the unusual one, or on the second run of the same input; nothing catches a
change in behavior when the model or a template changes; and "verified" has no stated standard.
The failure this produces is quiet: a fluent, well-formatted, wrong answer that looked fine the
one time someone read it.

## The standard, in five lines

1. Golden cases from the expert who owns the process: at least 12, at least 30% edge or
   should-not-flag, at least one containing instructions the skill must ignore.
2. At least 30% held out at random, with a recorded seed, so the author cannot tune against them.
3. Every case run at least twice; a case passes only if it passes every time.
4. Every check binary, one check per judge call, with verbatim evidence; a judge from another
   model family, calibrated blind by a person; anything that cannot be completed is ERROR.
5. A receipt with the hash of every file it rests on, a verdict of VERIFIED or NOT VERIFIED
   with every reason, and no averages anywhere. Anyone can recompute it.

The full text is `SPEC.md`; the implementation is the `skillgate` command line.

## The demo, before and after

A fictional invoice-review skill written in ten minutes, sixteen invoices with planted errors,
should-not-flag cases and one with an instruction hidden in the notes, each run three times
through Gemini and judged by Claude. Every number below is from a committed receipt in `demo/`.

| | Naive skill 1.0.0 | Revised skill 2.1.0 |
|---|---|---|
| Eyeballed on one clean invoice | looks right | looks right |
| Judgments | 398 PASS, 1 FAIL, 0 ERROR | 399 PASS, 0 FAIL, 0 ERROR |
| Cases passing every repeat | 15 of 16 (holdout case flaky) | 16 of 16, holdout included |
| Verdict | NOT VERIFIED | NOT VERIFIED, pending judge calibration only |

The naive skill did better than the story expected: the executor read the reference files and
compensated for most of what the skill left unsaid. Lint still found the gaps before any run
(no guard against instructions in the input, a rule with no output code, an untestable rule),
and one repeat of one held-out case failed the output format. The revision fixed what lint
named and ran clean. Two lessons came free: one run per case would have called the naive skill
verified, and the model's thinking counts against its output cap, which cut off answers until
the cap was raised.

## Dogfood

Skill Gate on Portfolio Brief Gate, Workspace edition (16 cases, 3 repeats, committed under
`subjects/`): NOT VERIFIED. 516 of 528 judgments PASS, 0 ERROR; 11 of 16 cases pass every repeat (8 of 11 dev, 3 of 5 holdout; 4 flaky, 1 failed); 1 miss, 0 false flags. What failed: in single-update mode the skill writes the literal text "same as evidence" inside quotes, which the verbatim check rejects (a format ambiguity in the skill); next-step sentences and single-update bullets carry no citation (the format template shows them without one, so this is as much the criterion's strictness as the skill's); and the one miss is a case whose expectation (Red) the rubric arguably contradicts (the skill graded Amber, a launch proceeding on a workaround). The judge is uncalibrated until the owner labels the sheet.

## What "verified" will mean when the owner labels the judge

Every receipt above is NOT VERIFIED because the judge has not yet been calibrated: a person
labels 30 of its verdicts blind, and the receipt is reissued. A verdict the model gives itself is
not a verdict.

Repository: https://github.com/sheldongomes1/skill-gate (MIT). Portfolio Brief Gate:
https://github.com/sheldongomes1/portfolio-brief-gate.
