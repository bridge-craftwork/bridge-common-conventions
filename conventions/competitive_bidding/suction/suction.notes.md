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

- **Ruling (Rick, 2026-12-16): no advancer development for game.** Suction
  is meant to interfere, not to find our own game, so advancer neither raises
  nor jumps with a fit or values; game is found only through the generic
  rules. (This replaces the gap "Advancer never raises or jumps".) The relay
  comes first, as Bridge Bum ("advancer usually assumes a one-suited hand,
  and bids that suit").
- Our side after their double or redouble of a Suction call: built
  2026-12-16, see "After their double" below.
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
- Mathe and CRASH now declare `implements = ["defence_to_strong_openings.strong_1c"]`
  (2026-12-13), so a card playing either with Suction for `strong_1c` (Suction's
  entry with no `for`, or `for` naming that part) is reported as a conflict by the
  card reader (`bridge_card::Card::from_json`, `LoadReport.conflicts`). Mathe and
  CRASH defend only the strong 1C, so they fill that part only; Suction's other
  parts (`1c_1d`, ...) stay free for them. Note: `rbb card check` does not print
  conflicts yet (its `print_load_report` omits them): an engine gap, not a pack one.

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

## Whole-table nets and the 2NT floor (2026-12-13, Rick's instructions)

Same deals, same runs as "Measurements (2026-12-13)" above (the JSONs were
kept and re-read, nothing re-run for the first table); errors_diff.py,
`--p-model default`. Every figure is "total (even / odd)", positive = fewer
errors, or IMPs gained, for the side the column names. The VERDICT is NS's
contract errors with the p-weighting; the other columns are the tool's
`p = 1` lines (a failing contract above par taken as doubled; the tool gives
no p-weighted figure for the other side), so **net, both sides** is NS plus EW
contract errors at p = 1 (the whole table's contract error change; negative =
more errors at the table) and **NS minus EW** is NS's change less EW's (who
gains on whom; negative = the opponents gain more than we do). Doubling
errors are reported apart, each side, never added to the contract errors.

| Context | boards changed | VERDICT (NS contract errors, p default; halves) | EW contract errors | net, both sides | NS minus EW | NS doubling errors | EW doubling errors | DD IMPs to NS |
|---|--:|---|---|---|---|---|---|---|
| strong 1C | 1,763 | +146 (+92 / +54, agree) | -1123 (-558 / -565) | -1030 (-497 / -533) | +1216 (+619 / +597) | -187 (-99 / -88) | -15 (+0 / -15) | +1252 (+618 / +634) |
| 1C-1D | 1,510 | +153 (+106 / +47, agree) | -739 (-348 / -391) | -623 (-253 / -370) | +855 (+443 / +412) | -195 (-64 / -131) | -10 (-10 / +0) | +766 (+406 / +360) |
| strong 2C | 371 | +46 (+57 / -11, differ) | -107 (-101 / -6) | -61 (-44 / -17) | +153 (+158 / -5) | +9 (+7 / +2) | +15 (+18 / -3) | +103 (+116 / -13) |
| 2C-2D | 258 | +1 (+0 / +1, agree) | -331 (-176 / -155) | -331 (-177 / -154) | +331 (+175 / +156) | +17 (+5 / +12) | +0 (+0 / +0) | +397 (+211 / +186) |
| 2NT (6-14) | 590 | -1350 (-439 / -911, agree) | +969 (+351 / +618) | -1036 (-300 / -736) | -2974 (-1002 / -1972) | +483 (+214 / +269) | -3818 (-1684 / -2134) | +1181 (+905 / +276) |
| strong NT (vs natural) | 1,092 | -61 (-12 / -50, agree) | -33 (-7 / -26) | -360 (-104 / -256) | -294 (-90 / -204) | +212 (+114 / +98) | -657 (-280 / -377) | +474 (+262 / +212) |
| weak NT (vs natural) | 983 | -284 (-125 / -159, agree) | +234 (+116 / +118) | -151 (-44 / -107) | -619 (-276 / -343) | +219 (+176 / +43) | -487 (-219 / -268) | +28 (+61 / -33) |

Read:

- **Over 1C and 1C-1D** the Suction side gains on its own contract errors
  with both halves agreeing, and on the whole table it is ahead of the
  opponents (NS minus EW +1,216 and +855, both halves positive), but the
  table as a whole makes more contract errors (net -1,030 and -623, both
  halves) because the opponents are pushed into worse contracts: that is
  the convention working as an obstruction, and the DD IMPs agree (+1,252,
  +766, both halves). NS's own doubling errors rise (-187, -195): the
  runout after their double still wants a rule.
- **Strong 2C**: NS +46, halves +57 / -11, differ: neutral on the verdict,
  and NS minus EW +153 is carried by the even half (+158 / -5). **2C-2D**:
  neutral on the verdict (+1); the opponents' contract errors (-331) are what
  moves the DD IMPs (+397, halves agree). Neither is touched (Rick: both
  keep 6-14).
- **2NT** is a clear loss on every figure but the DD IMPs (below).
- **Over 1NT** both are a loss on NS contract errors (halves agree) and on
  NS minus EW; the strong 1NT is a gain only at DD (+474, both halves), the
  weak 1NT a wash at DD (+28; +61 / -33).
- **The opponents' doubling errors** are the large figure everywhere Suction
  is a loss: -3,818 over 2NT, -657 and -487 over 1NT. They are the missing
  doubles of our weak, artificial overcalls (their failure to double us, as
  the earlier table noted), not a statement about the call; they are
  reported, not judged here.

### The 2NT floor: 6-14 against 9-14 and 10+

Local variants only (a temporary `suc_hcp_vs_2n` define used by the 2NT
calls in a scratch copy of the pack; nothing is proposed for the pack and
the 2NT context stays off by default). Same 2,000 deals and the same
unfilled base. The 6-14 run was repeated and reproduces the table above to
the IMP. The deal set has South at 6-14 HCP, so "10+" can only be tested at
10-14 on these deals; I used **10-17** (the top the NT contexts use,
`t_suction_hcp_max`), and 15-17 never occurs here, so it is 10-14 in
effect.

| Context | boards changed | VERDICT (NS contract errors, p default; halves) | EW contract errors | net, both sides | NS minus EW | NS doubling errors | EW doubling errors | DD IMPs to NS |
|---|--:|---|---|---|---|---|---|---|
| 2NT floor 6-14 | 590 | -1350 (-439 / -911, agree) | +969 (+351 / +618) | -1036 (-300 / -736) | -2974 (-1002 / -1972) | +483 (+214 / +269) | -3818 (-1684 / -2134) | +1181 (+905 / +276) |
| 2NT floor 9-14 | 259 | -651 (-218 / -433, agree) | +535 (+170 / +365) | -454 (-163 / -291) | -1524 (-503 / -1021) | +274 (+139 / +135) | -1548 (-672 / -876) | +180 (+269 / -89) |
| 2NT floor 10-17 | 161 | -359 (-103 / -256, agree) | +339 (+105 / +234) | -241 (-67 / -174) | -919 (-277 / -642) | +189 (+91 / +98) | -869 (-380 / -489) | +34 (+148 / -114) |

Per changed board the verdict is the same at every floor (-2.29, -2.51,
-2.23 an IMP a board): a higher floor only makes the convention act on fewer
boards, so the loss shrinks in total (-1,350, -651, -359) without ever
turning. Both halves agree at every floor, on every contract-error and
doubling figure. The DD IMPs fall toward nothing (+1,181, +180, +34) and the
halves stop agreeing at 9-14 and 10-17 (+269 / -89, +148 / -114): the DD
gain at 6-14 does not survive the floor (a guess: it came from the weak hands).

**Recommendation.** Do not raise the floor as a cure: 9-14 and 10+ lose
as much per board as 6-14 (both halves agree), so the
strength band is not what loses here. The loss is the level: every call is
a three-level or four-level bid, and the downside is the contract itself
(NS contract errors of about -3.5 an IMP a board taken as doubled, the
opponents' unmade doubles besides). If a floor is wanted for 2NT, 10+ costs
least in total (-359) and is the only one where the DD IMPs are near zero,
but it is a smaller version of the same loss, not a gain. The context should
stay off by default, as Rick ruled, and not be recommended; what to try next
is the shape side (a stricter three-level one-suiter, the pair shown only at
5-5) rather than strength. Not done here.

### The 2NT shape study (2026-12-13, Rick's follow-up)

Same 2,000 deals, same unfilled base, same method and column meanings as
the floor study above; HCP stays 6-14. The variants are scratch copies of the
pack with the 2NT calls (lines of `after suc_2n_dir` and `suc_2n_rot` only)
edited; nothing in the pack changes and 2NT stays off by default. Baseline
(6-14, current rules): 590 boards, VERDICT -1,350 (-439 / -911), net -1,036,
NS minus EW -2,974, DD +1,181 (+905 / +276).

Over 2NT the current rules already show two-suiters only at 5-5 or longer
(`suc_two_long`: X clubs-hearts, 3C hearts-spades, 3D spades-clubs) or 6-5
(`suc_two_freak`: 3H minors, 3S diamonds-hearts, 3N diamonds-spades), and
one-suiters at 6+ (3C/3D/3H) or 7+ (3S clubs). So Rick's variant A is read
two ways, both run:

- **A** relaxes the 6-5 calls to 5-5 (every two-suiter call is 5-5 or longer);
- **A2** drops the 6-5 two-suiters (3H minors, 3S diamonds-hearts, 3N
  diamonds-spades) and leaves those hands to pass;
- **B** is A plus 7+ for every one-suiter bid over 2NT (they are all bid at
  the three level, the relay answer at the four);
- **B2** is A2 plus the same 7+.

| Variant | boards changed | VERDICT (NS contract errors, p default; halves) | EW contract errors | net, both sides | NS minus EW | NS doubling errors | EW doubling errors | DD IMPs to NS |
|---|--:|---|---|---|---|---|---|---|
| A: 5-5 at every two-suiter call | 657 | -1693 (-609 / -1084, agree) | +1184 (+467 / +717) | -1250 (-396 / -854) | -3618 (-1330 / -2288) | +578 (+272 / +306) | -4149 (-1852 / -2297) | +968 (+815 / +153) |
| B: A + 7+ one-suiters | 304 | -814 (-278 / -536, agree) | +460 (+169 / +291) | -632 (-213 / -419) | -1552 (-551 / -1001) | +291 (+140 / +151) | -1579 (-723 / -856) | +267 (+328 / -61) |
| A2: no 6-5 two-suiters | 567 | -1312 (-422 / -890, agree) | +971 (+352 / +619) | -981 (-278 / -703) | -2923 (-982 / -1941) | +471 (+207 / +264) | -3640 (-1597 / -2043) | +1060 (+821 / +239) |
| B2: A2 + 7+ one-suiters | 210 | -415 (-94 / -321, agree) | +209 (+45 / +164) | -368 (-104 / -264) | -786 (-194 / -592) | +154 (+64 / +90) | -1019 (-457 / -562) | +349 (+323 / +26) |

Read: **nothing turns positive**. Every variant has its halves agreeing in the
wrong direction on the NS verdict, the whole-table net and NS minus EW, and
the opponents' doubling errors stay the largest figure. A (looser) is worse
than the baseline per board; A2 is about the same (-2.31 an IMP a board
against -2.29); requiring 7+ for the one-suiters (B2) is the best of the
four per board (-1.97) and cuts the total loss to -415 on 210 boards, with
the DD IMPs still positive (+349, +323 / +26, halves do not quite agree),
but it is still a loss on the verdict (both halves) and on the net. As with
the floor, restricting the convention shrinks the loss by acting less, not
by turning it. The 2NT context stays off and the pack is unchanged.

**Parked (Rick, 2026-12-13).** Suction over 2NT is parked; B2 with the 10+
floor is not run (about 100 boards cannot settle it). The DD IMPs flatter
Suction here: the opponents' doubling errors are the largest term in every
2NT row (-3,818 at 6-14, -1,019 at B2), so DD credits Suction with the
doubles our defending engine fails to make. Against opponents who double,
the real loss is probably larger than the verdict shows. Suction is done
apart from whatever comes back on the 1C card defaults.

## After their double (2026-12-16, Rick: yes to the runouts, low priority)

What already stood (2026-10-05, tests in `suction.test`): every answer rule
allows their P, X and XX, so over a double of a Suction call advancer still
relays (`suc_relay`, `suc_relay_g`) or picks (`suc_pick`, `suc_rot`), and the
overcaller still passes or corrects (`suc_correct`, `suc_correct_g`). Every
Suction call is artificial, so there is no "pass = to play" on the first round:
the relay is the runout, and no SOS redouble is needed there.

Added, the same in every context (the defines are the module's own):

- **The pair, doubled** (`suc_keep(a, b)`, their X after the overcaller's
  correction): pass is to play and needs three cards in the doubled first suit
  `a`; the correction to `b` needs three there; with two or fewer of both the
  redouble is **SOS** (alert, artificial) and the overcaller runs to his
  second suit (`suc_run`, four or more by the pair's own meaning). Over their
  pass nothing changes (keep `a` when a >= b).
- **A pick, doubled** (`suc_pick` now sets `suc_picked(x)`): the pair showed
  four or more in both suits, so the pick is a known fit and the overcaller
  leaves their double in. Over anything but their double nothing is said.
- No advancer development for game (ruling above).

**Measured: no effect.** 12,000 targeted boards (the 2,000-deal sets of the
2026-12-13 measurements, strong 1C, 1C-1D, strong 2C, 2C-2D, strong and weak
NT; East-West on Standard-Modern-Precision over 1C, 21GF-DEFAULT elsewhere,
the weak NT on 21GF-WeakNT), North-South playing Suction, rules at
`96a3d807` (bottom-review) against the working tree, one binary, `errors_diff.py`:
**0 boards changed in every context**, so the verdict is +0 IMPs, both halves
+0. The new calls never arise: of the boards, 420 (strong 1C), 146 (strong NT),
259 (weak NT) and 90 (strong 2C) have the first Suction call doubled, 14-61
a second (relay or pick) call doubled, and **none** a third call (the pair's
correction) doubled. The frequent doubled endings are another shape:
`1N 2D X 2H P 2S P P X P P P` (their balancing double after advancer kept the
pair, or after a pick that two passes left in), 7-14 boards of 2,000 in each
context; a runout there needs the overcaller to know whether partner's pass
promised a fit, which the keep-pass (`a >= b`, any length) does not say. Open
question for Rick: tighten the keep-pass to three cards, and let the overcaller
run after a late double.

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
- **Runout after their double (2026-12-16)**: standard practice for SOS
  redoubles and runouts of a doubled two-suiter (not cited to a text); Rick's
  ruling of 12-16 (yes, low priority; no advancer development for game).
- **Our own choices, not cited**: the tier rule and its jump bump, the light
  tier's 4-4 at favourable, the 6-14 HCP band, the rotation's advancer rules,
  `suc_natural_ceiling`, the backstop.
