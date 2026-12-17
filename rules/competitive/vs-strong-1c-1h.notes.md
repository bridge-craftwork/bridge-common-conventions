# vs-strong-1c-1h (`vs-strong-1c-1h.bid`): notes

Our call in the fourth seat after (1C) P (1H) when they play a strong, artificial 1C
and 1H (Precision: 8-11 HCP, any shape). Cases: `vs-strong-1c-1h.test`.

## Guidance (Rick, 2026-12-16, on bridge-common-conventions #345)

On the 2/1 cards: natural overcalls, and X = lead-directing, showing hearts. Their 1H names
no suit, so the generic overcall rules (which need an opened suit) said nothing and every
hand passed. **Written:** X, a good five-card heart suit (too weak for 2H: under 12 total
points, 6+ HCP; the floor is ours); 1S five spades 8-16; 2C/2D/2H five or more cards 12-17,
the ranges of `overcalls.bid` and its suit-quality conditions. Gate: `two_over_one` on the
card and `defence_to_strong_openings.strong_1c` empty (Mathe or Suction there take the
direct seat; their continuations after (1C) P (1H) are not written). Cards that play it:
the 21GF-* family (21GF-DEFAULT, 21GF-GIB, ...); SAYC, Basic-Bridge and the Precision
cards do not. The advancer's calls after our X or overcall are the generic ones.
**Not written:** jump overcalls, 1NT, a takeout-style double, any advancer rule.

## Measurement

Forced prefix `1C Pass 1H` (`bid-pbn --auction-prefix`), 3,000 seeded deals (dealer script
`dealer north`, North 16+ HCP, South 8-11, East at most 10, West 6+; seed 11), NS
Standard-Modern-Precision, EW 21GF-GIB (21GF-DEFAULT identical), base
`--rules-at origin/bottom-review` against the branch on one binary, paired by board, EW the
side that made the first differing call, p-weighted errors (`errors_p`, profile default):
392 boards changed; EW **contract errors +42 IMPs** (p = 1: +44), halves **+20 / +22**, 10 better
and 7 worse beyond 0.05 IMP; EW **doubling errors 256 IMPs lower** (fewer missed doubles
of their failing contracts). Modest, but both halves agree and both verdicts point the same
way. **Tripwire** (`compare --limit 50`, all scenarios, branch against `--rules-at origin/bottom-review`): 22 of 17,205
boards changed, every one a 1C-1H auction where the corpus opponent is a 2/1 card acting in the fourth seat
(Mathe 2, SCS16_1C_3-Suit_Resp and neighbours 20); the "(no rule)" count is 17 before and after.
Our partner reads the new X and overcalls by the same rules (`explain-auction`: no "(no rule)" on them).
`bid test` 6,029 / 6,029; `bid check`, `desc_lint.py` clean.

## Sources

- Rick, 2026-12-16 (answers on #345): X lead-directing showing hearts, natural overcalls.
- Standard Modern Precision (Neill) p. 36 for what their 1H shows (8-11, any shape); page
  cite only. Overcall values: `overcalls.bid` and its notes (our own, GIB/BBA derived).
- The X floor (6 HCP, a good five-card suit) is our judgment, as `vs-1nt.bid`'s transfer double.
