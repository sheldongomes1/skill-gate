# Subject: Portfolio Brief Gate, Google Workspace edition

The skill under test for the PBG dogfood run (PRD D3, milestone 4). Its source lives in the
[portfolio-brief-gate](https://github.com/sheldongomes1/portfolio-brief-gate) repository under
`workspace/`, next to the original skill:

```
portfolio-brief-gate/
├── portfolio-brief-gate/   # the original skill (SKILL.md, references, quote validator)
└── workspace/              # the Workspace edition: skill.md, reference/, examples/, MAPPING.md
```

Nothing is copied here. When the dogfood run is set up, this folder gets a `skillgate.yaml`
whose `skill` and `reference` paths point at a local clone of that repository, plus the
`golden/`, `runs/` and `receipts/` folders that `skillgate` writes. The ten examples in
`workspace/examples/` are development material the author has seen, so they form the dev
split; holdout cases are written separately (ASSUMPTIONS A14).
