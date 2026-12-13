# suction (`suction.bid`): notes

Suction over their 1NT (`competitive.vs_1nt_strong.system = suction`,
the option existed but no rules played it: it fell to the pass). Each
two-level suit bid shows the next suit up or the two above it; X clubs
and hearts, 2NT diamonds and spades. Cases: `suction.test`. Scenario:
Suction (BBA on 21GF-DEFAULT, so natural/Cappelletti there: with `--set
competitive.vs_1nt_strong.system=suction` only our problems count; 50
boards, 2026-10-05: two in competition after their double, none at
Suction's own calls).

## Structure

- One-suiter: six or more, or a good five, with no second four-card suit
  beside a five. Two-suiters 5-4 or longer at the two level, 5-5 where
  they may play at three (2♥ minors, 2♠ diamonds-hearts, 2NT). Strength
  as cappelletti.bid: HCP plus a point a card beyond four from 10, HCP at
  most 17. Preempts and the pass are vs-1nt.bid's.
- Advancer bids the next suit (the one-suiter); the overcaller passes,
  or shows the two-suiter: after 2♣ the majors (vs-1nt.bid's
  `nt_majors`), after 2♥ the minors (`nt_minors`), after 2♦ / 2♠ the
  first of the pair, which advancer keeps or corrects. Over X and 2NT
  advancer takes the longer suit, the higher when equal.

## Gaps and questions for Rick

- Advancer never raises or jumps with a fit or values; game is found only
  through the generic rules. Decision: the relay first, as Bridge Bum
  ("advancer usually assumes a one-suited hand, and bids that suit").
- Our side after their double or redouble of a Suction call: not built
  (the problems seen in the scenario).
- `weak` is read now (vs-1nt.bid `nt_weak_part`).

## Across contexts (2026-12-13, Rick's ruling and the design note, pack #242)

One Suction convention, one setting per context. The meanings are the 1NT
ones everywhere: a suit bid shows the next suit up, or the next two after
that; NT diamonds and spades; X clubs and hearts.

| Context | Card part | Their opening, read from their side |
|---------|-----------|-------------------------------------|
| strong NT | `defence_to_1nt.strong` | `(1N)`, their range's top above 14 |
| weak NT | `defence_to_1nt.weak` | their range's top 14 or less (vs-1nt.bid `nt_weak_part`) |
| strong 1C | `defence_to_strong_openings.strong_1c` | `(1C:strong_club)`: the opener's declared override |
| 1C-1D | `.1c_1d` | `(1C:strong_club) P (1D)`, `rho.last_artificial` (a natural 1D under Precision `responses=natural` is excluded) |
| strong 2C | `.strong_2c` | `(2C)`, `rho.hcp.min >= their_strong_2c_min` |
| 2C-2D | `.2c_2d` | `(2C) P (2D)`, same floor, `rho.last_artificial` |
| 2NT | `.2nt` | `(2N)` |

`defence_to_strong_openings` is a function with those five parts (Rick's
answer 1). vs-preempts' natural defence over a strong 2C steps aside when
`strong_2c` is filled. No Suction rule reads a field of OUR card about their
opening.

- **Level shows shape** (Rick): the shape floor is the level at which we may
  have to play: the relay's for a one-suiter, the first suit of the pair's
  correction for a two-suiter, plus one for a jump and two for a double jump.
  Eight named defines (`suc_one_light/_/_long/_freak`, `suc_two_...`); no
  length in a rule line. Of two calls a hand can make, the higher (the
  jump) is preferred (priority = jumps). Over 1NT there are no jumps and the
  tiers reproduce the old shapes, except the clubs one-suiter (2S, relay 3C),
  now six cards (Rick's answer 7, pending the self A/B below).
- **HCP**: flat in a context. Over 1NT the old 10+ points, at most 17; over
  the strong openings 6-14 (Mathe's and CRASH's band, Rick's answer 6, to be
  measured).
- **Treatments**: `balancing = direct | rotated`. Rotated applies in the
  seats where their opener is on our left: `(1N) P (P)`, `(2N) P (P)` and
  the fourth seat after 1C-1D and 2C-2D (Rick's answer 2). A suit bid shows
  the next two suits up, or the suit above those (2C = diamonds and hearts,
  or spades); advancer names the better of the pair (`suc_rot`), the
  overcaller passes with the pair or bids and plays his one-suiter
  (`suc_fix`). X and NT keep their direct meanings.
  `weak_nt_double = suction | penalty | natural`: with `penalty`, where Suction is the
  `weak` part, X of a weak 1NT is for penalties with HCP at least the bottom
  of THEIR announced range (`rho.hcp.min`, `lho.hcp.min` in the balancing
  seat); clubs and hearts then have no call, the hand passes. **Our reading
  of Rick's "equiv of their range or better"** (answer 3): read from their
  range, not a literal 15.
  `weak_nt_double = natural` (Rick 2026-12-13): over a weak 1NT (their range's
  top 14 or less) no Suction call is made and the natural overcalls play
  (overcalls.bid, `nt_suction_natural`), over a strong 1NT Suction stays on.
  **Decision:** the weak NT is read from THEIR range (`rho.hcp.max`, `lho.hcp.max`)
  whether or not the card fills `weak`, because without `natural` there was no
  way to play Suction over strong and natural over weak (an unfilled `weak`
  plays the strong part against every range). It applies when Suction is the
  strong part with `weak` unset, or the weak part itself; if the card's `weak` is
  another defence, that defence plays and the setting is moot. The preempts
  over a conventional defence (vs-1nt.bid) stay as they are; the natural block's
  own three-level preempts are not added (the card has a conventional strong
  part). Default `suction`: no card changes.
- **Over their X, XX and bids**: every answer rule allows `rho.last` P, X
  and XX (the Mathe/CRASH lesson). Their bid over our artificial call:
  advancer passes, or bids the relay suit naturally with three cards up to
  the two level (`suc_natural_ceiling`); the overcaller's return after it is
  a gap. Backstop: a Suction call that is passed out (`passes_out_artificial`)
  bids the longest suit up to the four level.
- **Found while building**: `,` binds looser than `|` in a condition, so the
  old `suction_one` (`x>=6, second_longest<=4 | (x=5, ...)`) never accepted a
  good five. The tier defines parenthesise their alternatives, so a good five
  now bids at 1NT: an intended-but-never-active change, measured below.
- **Dependency, not mine**: the natural 2C of Precision and Benjamin
  declares no opening override (only 1C does); the strong_2c context against
  SMP's natural 2C is kept off by the 17-HCP floor, not by the opening's
  meaning. The override is a separate small PR (Rick's answer 5).
- Mathe and CRASH are not yet declared as implementing
  `defence_to_strong_openings.strong_1c`, so a card playing Mathe and Suction
  for `strong_1c` is not reported as a conflict. Left for a migration.

Tests: `suction.test` (an `ew-card` line gives East-West the opening's card):
each context, the answers over their X, XX and bids, the negative cases (a
natural 2C, no strong club, a natural 1D, our own natural 2C against their
strong 2C), the rotation and the penalty double.

## Measurements (2026-12-13)

Targeted deals: `rbb select --rotate` (pavlicek index, 2,000 deals a
context, East dealer except the fourth-seat contexts' North), through
self_ab's no-reference path (rbb #158), part unfilled (base) against filled
(variant) on North-South only, `--p-model default`, rbb 0.24.0, pack
`suction-impl` after the six-card correction. The verdict is NS's contract
errors, p-weighted; positive = Suction makes fewer. "Other" and DD IMPs are
the whole table. East's conditions: strong 1C and 1C-1D, 16+ (17+ balanced),
West 0-7 for 1C-1D; strong 2C and 2C-2D, 22+ or 19+ unbalanced; 2NT 20-21
balanced; NT 15-17 (strong) or 12-14 (weak, a 12-14 card on East-West);
South 6-14 HCP with a five-card suit (NT: 8-17); for the fourth-seat contexts
North, with South 11 or less. EW cards: Standard-Modern-Precision over 1C,
21GF-DEFAULT elsewhere.

| Context | boards changed | VERDICT (NS contract errors) | halves | z | other side's contract errors | DD IMPs to NS |
|---------|---------------:|-----------------------------:|--------|---|-----------------------------:|--------------:|
| strong 1C | 1,763 | **+146** | +92 / +54 agree | +4.2 | -1,123 | +1,252 |
| 1C-1D | 1,510 | **+153** | +106 / +47 agree | +4.0 | -739 | +766 |
| strong 2C | 371 | +46 | +57 / -11 differ | +1.4 | -107 | +103 |
| 2C-2D | 258 | +1 | +0 / +1 | 0 | -331 | +397 |
| 2NT | 590 | **-1,350** | -439 / -911 agree | -14.6 | +969 | +1,181 |
| strong NT (vs natural) | 1,092 | -61 | -12 / -50 agree | | -33 | +474 |
| weak NT (vs natural) | 983 | **-284** | -125 / -159 agree | | +234 | +28 |

(Whole table: the other side's contract errors go the other way from ours
when Suction pushes them to bid on or to defend; DD IMPs are scored at
double dummy to the Suction side.) Read:

- **Over 1C and 1C-1D Suction gains** on NS's own contract errors with both
  halves agreeing (+0.08 and +0.10 an IMP a board over the 2,000), and the
  whole table agrees (+0.71 and +0.51 DD IMPs a board to the defenders).
  Against BBA's Precision (probes/tools/bba_opp.py, 300 boards of the same
  deals, Rusty NS with Suction on against off, BBA East-West on
  `Precision.bbsa`, Precision 1C on in the card Rusty reads it by): 185
  boards differ, **+501 IMPs to Suction (+1.67 a board; even +288, odd
  +213)**.
- **Strong 2C**: +46, but the halves differ (+57 / -11): neutral. Against
  BBA's 21GF-DEFAULT (strong 2C): 43 boards differ, +56 IMPs (+0.19 a board;
  even +38, odd +18). 2C-2D: neutral.
- **Over 2NT it loses badly** (-1,350, both halves, z -14.6, though the DD
  total to NS is +1,181: the opponents' failure to double and our
  overbidding at the three and four level). Every Suction call over 2NT is
  made at the three level or higher and the one-suiters' relay sits at the
  four level (3S, clubs, relays 4C): 6-14 HCP is too wide there. Not tuned
  here: the context stays available but should not be recommended until
  the band is measured upward (9-14, 10+). **Question for Rick.**
- **Over 1NT**: against the natural default (21GF-DEFAULT, no defence),
  Suction leans a loss on contract errors (-61, halves agree) but gains on
  DD IMPs (+474); against a weak 1NT it loses (-284, halves agree). The
  1NT module itself did not change: against the old suction.bid the new one
  differs on **0 of 2,000 boards**. The old 2S already needed six cards, so
  Rick's answer 7 needs no change (the "good five" clause of `suction_one`
  never fired; admitting it cost 56 IMPs on 123 changed boards and a further
  72 at 2S alone, so it was dropped).
- **Worst boards read**: no engine bug found. The losses are the risks of the
  convention itself: a 5-4 pair shown at the two level, then doubled in the
  unbid suit (`1C 1S X 2C P 2D X`, -1,700; `1C 1H P 1S P 2C X`, -1,400), and
  a seven-card suit bid at the four level over their strong 2C (`2C 3S P 4C`
  doubled). One design weakness to consider: the correction of a pair is
  passed back to the doubled suit (`suc_keep` passes with a>=b even after
  their double): a runout rule after X would pay.

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only suction`.
IMPs by the errors yardstick, positive when the convention makes fewer;
"actor" is the side that made the first differing call. Against the
card's default defence, Suction: 401 boards changed. First -90 to the
actor (z -1.2), two bugs: the overcaller did not correct the relay once
they had doubled it (1NT 2♦ X 2♥ X left in with spades and clubs,
-1400), and advancer passed their redouble of the Suction double. Both
continue now over X and XX. After: 400 changed; actor contract -32,
doubling +84; other side doubling -238; double-dummy +238; halves +60/-8
(z +0.8): neutral.

## Sources

- **Bridge Bum, "Suction"** (https://www.bridgebum.com/suction.php): the
  meanings, "a good 5+ card suit at the 2-level, or a 6+ card suit if
  forcing the bidding to the 3-level", 5-5 for three-level two-suiters,
  advancer bids the one-suiter. convention-card
  `spec/conventions/competitive_bidding/suction.toml` cites it.
- **Where we differ:** strength thresholds follow our other 1NT
  defences (cappelletti.bid), not Bridge Bum (which gives none).
- **Rick, 2026-12-13**: the `natural` value of `weak_nt_double` (Suction over strong, natural over weak NT), the contexts, the 1NT meanings across them, the
  penalty-X option, the balancing rotation, "level shows shape", the
  answers to the design note's seven questions (pack #242).
- **ACBL**: Suction over a strong artificial 1C is allowed (Rick, 2026-12-13);
  the convention chart's wording is still to be quoted (the PDF refused an
  automated fetch). Over 1NT the ACBL disallows Suction in Basic and Basic+
  and allows it in Open and Open+ (Bridge Bum).
- **Our own choices, not cited**: the tier rule and its jump bump, the light
  tier's 4-4 at favourable, the 6-14 HCP band, the rotation's advancer rules,
  `suc_natural_ceiling`, the backstop.
