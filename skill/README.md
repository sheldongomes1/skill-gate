# Skill Gate skill

The conversational half of Skill Gate. Paste a skill (a reusable prompt for Gemini in Google
Workspace, Claude, or any model) and it will:

1. **Lint** it: vague words, untestable or conflicting rules, missing references, no output
   format, no behavior for bad input, nothing guarding against instructions in the input, no
   examples. Each finding quotes the line and suggests a rewrite. Lint informs; it never blocks.
2. **Interview** you, one question at a time, to draw out the cases you know by instinct, and
   write them as a CSV that `skillgate interview --import cases.csv` accepts.
3. **Draft criteria** (binary, one property each, traced to the skill's rules) and a coverage
   matrix, for you to review, save and ratify.

**It does not run, judge or verify anything.** Only the Skill Gate CLI runs cases and issues
receipts. A skill is not verified until a receipt says VERIFIED. The skill says this at the
start of every conversation and at the end of every deliverable.

## Files

```
skill/
├── SKILL.md                       # the Claude skill: trigger, rules, three-stage workflow
├── gemini-gem.md                  # the same method as self-contained Gem instructions
├── reference/
│   ├── lint-checklist.md          # the eight lint checks, severities, rewrites
│   ├── interview-questions.md     # the question bank and how an answer becomes a case
│   ├── cases-csv-format.md        # the exact CSV the CLI imports
│   └── criteria-rules.md          # what a valid criterion is; check types; coverage matrix
└── README.md
```

## Install

**Gemini (Gem).** Create a Gem and paste the text of `gemini-gem.md` (everything below its
first horizontal rule) into the Gem's instructions. Gems cannot read separate files, so the
reference lists are inlined there. This is the path when your skills live in Google Workspace.

**Claude.ai or Claude Desktop.** Zip the `skill/` folder (SKILL.md at the root of the zip, with
`reference/` beside it), then Settings, Capabilities, Skills, upload. Then paste a skill into a
chat and ask to lint it, interview you, or draft criteria.

**Claude Code.** Copy the `skill/` folder to `.claude/skills/skill-gate/` in a project, or to
`~/.claude/skills/skill-gate/` for every project.

## Hand-off to the CLI

The receipt comes from the command line, in this order:

```bash
skillgate interview --import cases.csv          # the CSV from the interview; draws the holdout
skillgate criteria                              # then save your reviewed file as golden/criteria.yaml
skillgate criteria --ratify --by "Your Name"
skillgate run --mode manual                     # or --mode api
skillgate judge
skillgate calibrate --by "Your Name"
skillgate receipt
```

Two details the skill will remind you of:

- The CSV has no `split` column. Skill Gate draws the holdout at random with a recorded seed so
  the author cannot tune the skill against it.
- Cases the skill drafted (`source: generated`) are refused by the CLI until you confirm each
  one (`confirmed_by`, `confirmed_at`).

The CLI writes `coverage.md` with its own rule keys (`k` plus eight hex digits). Replace the R
labels in the drafted `traces_to` with those keys before ratifying, or run `skillgate criteria
--no-model` for a skeleton with the keys filled in and paste your criteria text over it.

## Data handling

What you paste goes to the model you are talking to (Gemini or Claude). The cases you export
will later be sent to model APIs by the CLI: Google for API-mode runs, Anthropic for judging.
Use fictional data, or data whose owner has approved that. The skill stops and asks for a
fictional replacement if pasted text looks like a real customer, employee, invoice or contract.

Fictional example used throughout: an invoice-review skill for "Harbor Supplies". No real
vendor, invoice or person.
