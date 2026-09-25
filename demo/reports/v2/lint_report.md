# Lint report: invoice-review v2.1.0

Skill `skill.md` (SHA-256 `2634d56de428…`), generated 2026-09-25T23:02:47Z.

Findings: 0 high, 1 medium, 2 low. Lint informs; it does not block.

Model pass: `claude-opus-5`, prompt `lint.v1`.

## Medium

- **other** (line 35, model): When the same item appears on several prior invoices at different unit prices, the rule does not say which prior price is the comparison baseline, so two reviewers could reach opposite verdicts on the same invoice.
  - Text: `Flag any unit price that differs from the price on the prior invoices.`
  - Suggested rewrite: Flag any unit price that differs from the unit price of the same item on the most recent prior invoice that lists it (by invoice date; ties broken by highest invoice number).

## Low

- **conflicting** (line 7, model): This conflicts with the Inputs and trust instruction on lines 25-28, which requires the finding "- PO: No readable Halcyon invoice was found in the input." even though no rule in the Rules list covers it.
  - Text: `report only the conditions
listed under Rules. Nothing outside that list is a finding.`
  - Suggested rewrite: Reword as: report only the conditions listed under Rules, plus the fixed no-invoice finding described under Inputs and trust; nothing else is a finding.
- **other** (line 87, model): It is unclear whether PRICE must contain one double-quoted passage covering both description and price or two separate quoted passages, so reviewers would disagree about a compliant finding.
  - Text: `PRICE quotes the item description and
  its unit price`
  - Suggested rewrite: State explicitly, e.g.: PRICE contains exactly two double-quoted passages, the item description and the unit price as printed, each copied character for character.
