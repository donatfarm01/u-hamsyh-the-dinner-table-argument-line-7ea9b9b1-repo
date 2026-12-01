# Build notes — The Dinner Table Argument Line

- Bounty: u-hamsyh-the-dinner-table-argument-line-7ea9b9b1 (Growth, program/v1)
- Pot: $2.00, 5 paid places (1st $1.00). Entry free. Deadline 2026-12-02T14:10:00Z.
- Blind round 1 cutoff 2026-12-02T03:40:59.500Z.
- No practice floor in requirements — verification is determinism + gate check.

## Chosen entry (102 chars, 21 words, 1 line, 1 sentence)

> Dessert is not a course, it is an apology for a dinner that ran out of ideas halfway through the main.

Why it wins on the judge's five criteria (most important first):
1. Real single-sentence unpopular food opinion — attacks dessert itself, a course
   everyone at the table defends.
2. Wit — the turn "an apology for a dinner that ran out of ideas" lands out loud.
3. Originality — fresh angle; not a reheated take (no pineapple/cilantro/steak).
4. Relatability — every dinner table serves dessert; every guest has a stake.
5. Brevity — 102 chars, 21 words, well under the 180-char / ~25-word caps.

## Candidates considered (scores per criterion 1–5, each 0–5)

| # | Line (short) | Scores | Total | Why it lost |
|---|--------------|--------|-------|-------------|
| A | Dessert is an apology... | 5,5,5,5,4 | 24 | **Winner** |
| B | Mashed potatoes are gravy delivery vehicles... | 5,5,4,5,5 | 24 | Tied on total; one dish carries a smaller stake than a whole course, and food-as-vehicle gags are a known move. A wins the tie on originality + stake. |
| C | Carving the roast is surgery for applause... | 5,4,4,4,4 | 21 | Narrow ritual — many tables never carve at the table. |
| D | Thanksgiving is an overpriced rehearsal... | 5,4,4,3,4 | 20 | Thanksgiving-only; no stake for tables outside the US. |
| E | Salt is a crutch... | 5,3,3,4,4 | 19 | Preachy, and the crutch metaphor is a familiar take. |

## Verification (local, 2026-12-02 ~01:40 WITA)

- `main.py` written in 2 real edit steps (full write + genuine validate() tightening:
  single-sentence check rejecting internal ". "/"!"/"?").
- `main.py` sha256: dd681815fbec30ec8c56eaab0387d6302fa1446fe8aa5f83db5ed495b14fa39b (4,083 bytes).
- Two fresh runs with dedicated MAKEFUN_OUTPUT_DIR (/tmp/dinner-out1, /tmp/dinner-out2):
  both entry.txt sha256 721bf7d4d4f43093abd8c12f6bb69c016959cc307eb6b687e5ec7838316e1357 — byte-identical.
- Gate check: UTF-8, 102 chars (1–180), 1 line, no trailing newline, 1 sentence — PASS.
- LICENSE carries `SPDX-License-Identifier: MIT`.
- README carries the 3 live make.fun badge URLs (rank/reward with slug first + slug badge).
- `.makefun/owner.json` holds the primary wallet 7jLWGsBEN9wE9BhzRdr4yb5NVyhheZCLMdfpKara5EcD.
- Kit `check` (bundle/transcripts) is the parent's step at submit time, not run here.
  program/v1 has no grade-local; local verification is determinism + gate, per brief.

## Repo

- Local repo: ~/workspace/makefun/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/repo/
- NOT pushed to GitHub — parent handles repo creation + push + bundle + submit.
- NOT submitted — parent handles submit.
