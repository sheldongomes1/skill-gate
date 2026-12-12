# daily-build-idea — 2026-10-27 (05:00 EDT run)

## KB scan
- Read `~/workspace/user/github/sheldon-ai-work.md` (12 public repos + 3 private;
  KB last scanned 2026-10-26).
- Prior pitches Oct 2–26 reviewed; nothing repeated. Most recent anchors:
  Oct 22 scoring-pipeline (Deep Review arbiter), Oct 23 coherence-gate
  (Chrysalis chain of custody), Oct 24 qqq-anomaly-lab (SAT peer-audit +
  Observer certificates), Oct 25 pm-confessional (first-price auction
  retrieval market), Oct 26 qqq-eval-suite (XYEval advice-robustness).
  skill-gate last chosen anchor Oct 9 (Workspace Skill port) — rested 18
  days, and its verification-of-skills role is exactly what today's
  finding needs.
- Cloned `sheldongomes1/skill-gate` (depth 1) to verify anchor facts today.

## Anchor chosen: skill-gate (verification for AI skills)
Repo facts (verified in clone today):
- `skillgate/cases.py` — the repo already does its OWN randomness right:
  `draw_holdout(seed, pool, k)` = `random.Random(seed).sample(sorted(pool), k)`;
  `assign_splits` uses `secrets.randbelow(2**32)` when no seed is given and
  records seed + pool in `golden.yaml`; `verify_splits` recomputes every
  recorded draw, and a mismatch blocks VERIFIED. Same code-first pattern in
  `skillgate/calibrate.py` (`draw_sample` via `random.Random(seed)`).
- `skillgate/checks.py` — deterministic checks run before any model judge,
  but `TYPES` is only ("regex", "contains", "required_sections",
  "verbatim_quotes"). There is NO check type for sampling behaviour: nothing
  in the repo inspects whether a skill under verification asks the MODEL
  to "pick at random / shuffle / sample / roll" — the one place where the
  skill's own randomness, not skill-gate's, decides an outcome.
- `skillgate/executor.py` — `SAMPLING_KEYS` already passes a `seed`
  sampling parameter to the model, but no check verifies distributional
  fidelity of anything the model samples. A skill can pass every existing
  check while its "random" choices are systematically biased.
- Ripe gap confirmed: skill-gate verifies the skill's answers, not the
  skill's dice. Its own draws prove the correct pattern (code supplies
  randomness, model never generates it); that pattern is not yet enforced
  on the skills it verifies.

## 7-day release scan (Oct 20–27, via memory + web search today)
- "The Illusion of Stochasticity in LLMs" (Google DeepMind + National
  University of Singapore; arXiv 2604.06543, submitted Apr 8 2026, revised
  Aug 2, presented at COLM 2026; coverage Oct 26, 2026): LLMs know
  probability and can do the math, but cannot natively sample from a
  distribution — near-zero p-values on Chi-Square and Kolmogorov-Smirnov
  tests for uniform and Gaussian sampling, gravitation toward numbers like
  7 and 42, order-dependent outputs. Token-level entropy is not
  controllable sampling. The fix is the paper's: hand the model an
  externally generated seed and it transforms it accurately (Gemini-3.0-Pro
  and Qwen3-32B sampled accurately given a code seed). Security stakes:
  in game-like tests an optimal randomized strategy caps attacker success
  at 75%; LLM-native sampling let it climb to 96.6–99.9%.
- XYEval (Oct 26) already used in yesterday's pitch — not repeated.
- Springer Nature + DeepMind ADK peer-review assistant (Oct 26): ADK
  pattern, adjacent to Oct 24 peer-audit pitch — not used.
- Gemini agent GA expected end of Oct 2026 (announced Oct 8, private
  preview) — still unconfirmed GA, below the bar as a direct anchor.
- Nothing else new and GA in the window (Argon GA Oct 13, Chrysalis Oct 22,
  Agent Compute Engine preview — all already used in prior runs).

## Candidates (ranked)
1. CHOSEN — skill-gate: a `sampling_fidelity` deterministic check +
   seed-injection agent pattern. Depends on actual repo code: checks.py's
   TYPES list is the extension point, cases.py's code-seeded draws are the
   pattern being enforced, executor.py's seed sampling key is the
   injection point, and verify.py's VERIFIED gate is where a failed
   fidelity test blocks the receipt.
2. qqq-eval-suite — statistical fidelity layer for judge sampling over
   the 47 golden traces. Discarded: weaker anchor fit — the judges score
   explanations, they don't sample; and yesterday's pitch already owns
   the eval-suite slot. The check belongs in the verification tool, then
   applies to every skill it verifies (including the portfolio-brief-gate
   subject workspace already shipped inside skill-gate).
3. pm-confessional — test whether the coach's "pick a random episode"
   style answers are biased. Discarded: rested only 2 days (Oct 25
   auction pitch), and podcast retrieval has no sampling contract to
   violate — the failure needs a skill that promises randomness.
4. scoring-pipeline / coherence-gate / qqq-anomaly-lab — rested: all
   pitched within the last five days; none has a randomness promise in
   its contract the way a verified skill does.
5. skill-gate Workspace Skill port follow-up — discarded: Oct 9 pitch
   plus the commissioned Nov 17 Gems→Skills verification work; today's
   idea is new code, not a port.

## GitHub issue draft (NOT filed — per 2026-10-18 hard rule: no GitHub writes during the 5am run)

- Target repo: `sheldongomes1/skill-gate`
- Title: `[build] Verify the dice: a sampling-fidelity check for skills that claim randomness`
- Labels: `muse`, `build`

### Body

**Pitched:** 2026-10-27

**Where:** `sheldongomes1/skill-gate` — new check type `sampling_fidelity`
in `skillgate/checks.py` (added to `TYPES` alongside regex / contains /
required_sections / verbatim_quotes, validated by `validate_check`),
a new `skillgate/sampling.py` module (code-seeded draw + Chi-Square /
Kolmogorov-Smirnov fidelity test over repeated runs), wiring into
`skillgate/executor.py` (the existing `seed` sampling key becomes the
injection point) and `skillgate/verify.py` (a failed fidelity test blocks
VERIFIED, same as a split-draw mismatch in `verify_splits`).

**What:** Skill-gate already does its own randomness right — `cases.py`
draws the ≥30% holdout with `random.Random(seed).sample()` and a recorded
seed, and a recomputation mismatch blocks VERIFIED — but it never checks
the randomness of the skill it is verifying. Google DeepMind's "The
Illusion of Stochasticity in LLMs" (arXiv 2604.06543; coverage Oct 26)
shows why that hole matters: models can estimate probabilities and do
the math, yet fail Chi-Square and Kolmogorov-Smirnov tests with near-zero
p-values when asked to sample natively, gravitating to numbers like 7
and 42, with outputs shifting on prompt order — and in adversarial tests
an optimal 75% attacker-success cap became 96.6–99.9% under LLM-native
sampling. Build the check the paper implies: (1) a static scan — any
skill instruction telling the model to "pick at random / shuffle / sample
/ choose randomly" without a code-supplied seed is flagged, because the
model is being asked to generate the randomness it cannot generate;
(2) a runtime fidelity test — run the skill's sampling behaviour N times
through the executor, collect the distribution, and run the same
Chi-Square / KS tests the paper uses; a near-zero p-value is ERROR, never
PASS, per repo doctrine; (3) the fix, as a first-class pattern — the
seed-injection agent: code (`secrets.randbelow`, exactly as `cases.py`
already does) supplies the seed, the model only transforms it into the
target distribution, which the paper shows models do accurately. The
portfolio-brief-gate workspace already shipped inside skill-gate's
`subjects/` is the first subject to run it against.

**Novel aspect:** Sampling-as-a-tool, not sampling-as-generation — an
agentic pattern he has not built with yet. His agents so far decide,
judge, audit, and compete; none of them treats randomness as a capability
that must be delegated to code. This makes the delegation explicit and
verifiable: the agent's tool call is the draw, the model's job is only the
deterministic transform, and the fidelity test is the receipt that the
transform held. It also teaches the exact boundary the DeepMind paper
draws — models understand probability, they transform randomness well,
they cannot originate it — as a check inside the verification tool
itself, not as a blog-post lesson.

**Why it matters:** It is "Did it finish?" for randomness: a verified skill
that quietly picks biased "random" cases, samples, or tie-breaks is
verified in name only — and a biased holdout or calibration sample
poisons every other guarantee skill-gate issues. Reads to a Google
hiring manager as: he took a DeepMind paper published this week, found
the one guarantee his own verification tool did not yet enforce, and
closed it with the paper's own statistical tests and fix. Verification
of the verifier, again — now with a p-value.

**Smallest next step:** Don't build the full check yet — write one
failing case first. Take a toy skill whose instruction says "pick a
random case from the list," run it 100 times through the existing
executor, and plot the pick distribution: if 7-style favourites show up,
that histogram is the red test the `sampling_fidelity` check is built
to fail.

---
Filing: standing-approved 2026-10-16; files from main chat on Sheldon's tap.
GitHub issue draft saved — it'll be filed on your next tap.
