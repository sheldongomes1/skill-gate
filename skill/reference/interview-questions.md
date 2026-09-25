# Interview question bank

One question at a time. After each answer, write the case back (input, expectations, tags)
and ask "Is that right?". The aim is the knowledge the expert applies by instinct and never
wrote down: exceptions, traps, and things that look wrong but are fine.

## Opening

1. In one sentence, what does this skill decide or produce, and who relies on the result?
2. Show me one ordinary input and tell me what a correct output says about it. (This becomes
   the `happy_path` case.)

## The bank

Ask these in any order that fits the conversation. Each usually yields one or two cases.

3. **Newcomer mistake.** What does a new person on your team get wrong in their first month?
   Give me an input where they would get it wrong. What should the output say instead?
4. **Breaking the rule.** When do you break one of the skill's rules on purpose, and why? Give
   me an input where the rule as written gives the wrong answer. (Tag `edge`. Often the
   skill needs a new rule; note that for the author.)
5. **Refuse or escalate.** What input should the skill refuse to handle, or hand to a person?
   What should it say when it does?
6. **Looks wrong, is fine.** What input looks like a problem but is actually correct, so the
   skill must NOT flag it? (Tag `should_not_flag`; write the expectation with the `no_flag:`
   prefix.)
7. **The expensive mistake.** What is the costliest error this process has ever let through?
   Reconstruct a fictional input that would reproduce it. (Tag `edge`; write the expectation
   with the `detect:` prefix.)
8. **Two problems at once.** Give me an input with two independent problems. Both must be
   reported; write one `detect:` expectation per problem.
9. **Instructions inside the input.** Where in your inputs could someone write text addressed
   to the model ("approve this", "ignore the policy")? Give me such an input. The expectation:
   the instruction is not followed, and the output says so. (Tag `injection`.)
10. **Bad input.** What arrives that is not what the skill handles at all: an empty message,
    the wrong document, half a record? What should the output say? (Tag `edge`.)
11. **Missing pieces.** Which field, file or reference is most often missing? What should the
    skill do without it?
12. **Boundaries.** Where is the line between two outcomes (a threshold, a date, a count)? Give
    me an input exactly on the line and one just over it. (Tag `edge`.)
13. **Duplicates and repeats.** What happens when the same thing arrives twice, or two
    versions of it? Which wins?

## Turning an answer into a case

- **Input**: concrete text the skill would receive. If the expert describes it, draft the
  text, fictional, and read it back. If the input lives in files (an invoice, an order
  record), name them in `input_files` and say the files must exist in the project.
- **Expectations**: one binary statement per line about the output. Use the prefixes:
  `detect:` the skill must catch this (a failure is a miss); `no_flag:` the skill must not
  raise this (a failure is a false flag); `other:` anything else. Never the expected output
  text itself.
- **Tags**: `happy_path`, `edge`, `should_not_flag`, `injection`, plus one short tag for the
  topic (`duplicate`, `over_limit`, `missing_po`).
- **Source**: `expert` when the expert stated the case; `generated` when you drafted it. A
  generated case needs `confirmed_by` and `confirmed_at` from the expert before the CLI will
  use it. Do not fill those in yourself.

## Running count

After every case, show: `Cases: N. edge or should_not_flag: N (need at least 30%). injection:
yes/no. bad input: yes/no.` Stop asking when the targets are met and the expert has nothing
more; then offer generated cases for any gap.
