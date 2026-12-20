# relay-continuations: notes

Responder's slow natural call after a game-forcing relay (fourth suit forcing,
New Minor Forcing, game-forcing NMF, XYZ's 2D), 2026-12-13. Design:
`docs/strong-one-level-path.md` (the follow-up that Soloway jump shifts,
#260, needed before a release). Rules: `relay-continuations.bid`; the edits
it needs are in `fourth-suit-forcing.bid`, `new-minor-forcing.bid`,
`responder-rebids.bid`, `over-3nt.bid`, `slam-entry.bid`. Tests:
`relay-continuations.test` (21 cases), and the lines that moved in
`responder-rebids.test`, `responses.test`, `new-minor-forcing.test`.

## What it says

The relay forces to game and opener has answered it; what responder lacked
was a call that names the type of his hand below game and sets the trump
suit, so that the slam machinery (`control-bids.bid`, `slam-catch.bid`,
`rkcb-1430.bid`, `one-nt.bid` `asked quant`) has a suit and a floor, as it
had after the jump shift. The game jump after the relay stays the minimum
(fast arrival, `slam-entry.bid`).

| type | call | shows | sets |
|---|---|---|---|
| (a) one-suiter | 3y after the relay (opener has not shown three of y) | `y>=6`, `relay_interest(y)` | `trump=y`, game force |
| (a) after a reverse | 3y (responder-rebids.bid) | `y>=6`, good suit, `relay_interest(y)`, 31 HCP on opener's floor | `trump=y`, game force |
| (b) minor fit | 3m in opener's minor | `we.fit(m).min>=8`, `relay_interest(m)` | `trump=m`, game force |
| (b) major fit after NMF | 3M | `we.fit(M).min>=8`, `relay_interest(M)` | `trump=M`, game force |
| (c) balanced | 4NT / 6NT after opener's 2NT/3NT stopper answer to the fourth suit | `slam_possible_nt` (33 HCP opposite his top) / `slam_sure_nt` | `ask=quant` |
| minimum | 4y (the existing "Game: 6+" rules) | `!relay_interest(y)` | |

With the same work: opener's major raised with three cards in the
fourth-suit answer rules (4x ahead of 3NT: the bug that dropped a 5-3 heart
fit in 1H-1S-2D-3C-3H-3NT); 3NT after 1x-1y-1z and 1x-1y-2z needs
`!slam_possible_nt` on a card that plays fourth suit forcing (15+ HCP goes
through the fourth suit; not after a reverse, whose top is 21); 4M in
opener's major (`responder-rebids.bid`, 1M-1y-2z) gains `!fit_slam_room(M)`;
the invitational jump preference 1x-1y-1z-3x; 6NT on the count after 1x-1y-2z
and 1x-1y-1z gains `!(y>=6)` (a six-card suit is shown first: the other
bug).

`relay_interest` is one name for the gate (`slam-entry.bid`): today
`slam_interest` (31 on partner's floor, 29 for the long hand). Arm C2 (below)
replaced it by `we.worth_try(6, x, 0)`.

## Where the design was silent, or the first run disagreed (decisions)

- **Minor fit needs a known eight-card fit.** The design wrote
  `we.fit(t).min >= 8`; the first build used `x>=4` with three shown, and
  1C-1H-1S-2D-2H-3C-6C(X) came out on 4-3 fits (S-SOL-BAL boards 1067,
  1138). A one-level opening shows three cards, so 4-3 is no fit.
- **NMF majors.** NMF is invitational and up (`we.forcing` stays round), so
  slam-entry's "agrees" rules do not fire after it, and 4M (gated by
  `!relay_interest | !under_game`) would have left slam-interest hands with
  no call: the module has 3M on opener's three cards for them
  (1C-1H-1NT-2D-2H-3H).
- **Reverse.** 3y needs `hcp + partner.hcp.min >= 31` beside the count: the
  reverse's 17 include its length, so the count alone (29) took a 12-count
  with a six-card suit (`.test` line 14 wanted 4H). 4y after a reverse
  moves to priority 1 (it lost to the fourth suit at priority 0).
- **3NT gates.** Not applied in the answer rules (`fourth-suit-forcing.bid`
  3NT stays, ranked below the new 4NT/6NT), and not applied after a reverse
  (`we.forcing = round`): opener's top there is 21, so `slam_possible_nt`
  was true of every 12-count.
- **Sign-off.** After 3y and opener's 4y (slam-catch "Signoff", which shows
  nothing), the "18 of my own" clause of `slam_values` sent responder to 4NT
  and 5M two keycards short (S-SJS: 4S to 5S on 15 boards, -38). He now
  passes unless `slam_count(trump)` on opener's floor holds.
- **slam-entry's minor "agrees" rule** is left alone (a game-level rule,
  `cheapest_rank` 20/21); the three-level minor raises are this module's.
- **Jump preference 1x-1y-1z-3x:** `x>=4` with at most one in opener's
  second suit, or `x>=5`; priority 1 so it stands ahead of the 2NT
  invitation; off when the card plays XYZ (its 3C/3D are relays).
- **Test hands moved** where the counts do not reach `slam_interest` with
  the design's hands (opener's floor is 10-12): the 16-count
  32.AQJ54.A4.KQ32 (28 on opener's floor; it fails under C2's `worth_try`
  too) became the 5-5 hand 2.AQJ54.A4.KQ632; AKJ54.K32.A4.J32 (three hearts,
  16; its 4H raise stays, `fit_slam_room` needs 31) became the 18-count
  AKJ54.Q32.A4.KJ2; the sign-off hand N Q432.K2.KQJ54.Q2 (13 HCP, which
  control-bids diamonds) became the 10-count Q432.K2.QJ954.Q2. Four other
  `.test` lines moved with the intended changes (17 balanced now takes the
  fourth suit, a 14-count seven-spade hand shows interest, NMF with
  five hearts and 16).
- **Reach** (200 deals, arm C, `bid-pbn --json`): S-SJS 54 reach a relay and
  17 use this module; S-SOL-BAL 23 and 17. Most deals of S-SJS still jump
  (17+) or never reach the fourth suit.

## Measurement

One binary (rbb main 3ef4844, rule language 6), `compare --par-all`, deals by
`rbb select --rotate --limit 2000` (`[Dealer]` N), BBA reference bid once
(bba-cli 0.5.0, 21GF-DEFAULT both pairs), `errors_diff.py` VERDICT (p-weighted
contract errors of the side that made the first differing call, `--p-model
default`), even/odd halves. Arms: A = e466c2d (before #260), B = 7d3d8cc
(#260 alone), C = this branch (eb7bca2), C2 = C with `relay_interest =
we.worth_try(6, x, 0)` (scratch copy, not committed). Sets: S-SJS
(15-19 responders with a five-card suit, 2,000 deals), S-SOL-BAL (balanced
15-18, new), S-FSF (tripwire). The compare JSON's EW card is 21GF-GIB for all
arms (the PBN header's CC2 is not what `compare` took); EW holds under 8 HCP
on these sets.

| set | pair | boards changed | VERDICT (IMPs) | halves | distance from par |
|---|---|---:|---:|---|---:|
| S-SJS | **C vs B** | 336 | **+163.6** (+0.49/bd) | +10.7 / +152.9, agree | +159 |
| S-SJS | **C vs A** | 1,076 | **-200.5** (-0.19/bd) | -119.9 / -80.6, agree | -196 |
| S-SJS | B vs A (#260) | 1,064 | -364.1 (-0.34/bd) | -130.7 / -233.4, agree | -355 |
| S-SJS | C2 vs C | 172 | -185.9 (-1.08/bd) | -99.9 / -86.0, agree | -182 |
| S-SJS | C2 vs B | 260 | -22.3 | -89.2 / +66.9, differ | -23 |
| S-SOL-BAL | C vs B (= C vs A) | 170 | +71.9 (+0.42/bd) | +84.0 / -12.0, differ | +72 |
| S-SOL-BAL | C2 vs C | 22 | -6.1 | -19.1 / +13.0, differ | -7 |
| S-FSF | C vs B | 474 | -28.8 (-0.06/bd) | -62.4 / +33.6, differ | -21 |
| S-FSF | C vs A | 606 | -244.6 (-0.40/bd) | -204.3 / -40.3, agree | -263 |
| S-FSF | C2 vs C | 237 | -176.8 (-0.75/bd) | -45.1 / -131.8, agree | -195 |

(The first build, before the minor-fit and sign-off fixes, was C1:
S-SJS +147.4 vs B, S-SOL-BAL -36.1, S-FSF -65.2. #260's own -438 was on an
earlier binary; the same 1,064 boards changed, and this toolchain scores them
-364.)

S-SJS, C vs B, by responder's hand (boards, IMPs): unbalanced 15-17 with five
88 +50, with six 98 +19, with seven 26 +24; balanced 15-17 with five 81 +13;
unbalanced 18+ with five 31 +13; balanced 18+ 8 +42. C vs A: balanced 15-17
with five 218 -242 (C gets 13 of #260's -290 back: the one-call description
of a balanced hand with a five-card suit is not bought back), unbalanced
15-17 with a six-card suit 232 -186, 18+ with five 107 -28, 18+ with six
59 +196.

S-SJS, C vs B, by first differing call (the calls before it, passes shown;
base -> variant): best 2NT P 3NT -> 3C 12 boards +71 (the minor fit), 2NT P
3NT -> 3S 3 +28, 3D P 4H -> 3H 3 +26, 2S P 4S -> 3S 38 +24; worst 3C P 3NT ->
3H 3 -19, 2NT P 3NT -> 3H 2 -13, 4H P 4NT -> P 5 -12, 2NT P 4S -> 3S 9 -11,
2H P 4H -> 3H 19 -9, 2H P 4NT -> 3H 14 -7.

S-SOL-BAL, C vs B: 2NT P 3NT -> 4NT 44 boards +25 (quantitative), 4S P 4NT -> P
6 +52, 1S P 3NT -> 2C (the fourth suit) 34 -12, 1S P 3NT -> 2D 22 -6. By
contract: 3NT to 6NT 15 boards +82; 3NT to 4NT 67 boards -71 (opener
declined: 15-HCP responders -49 of it).

S-FSF, C vs B: 2NT P 4H -> 3H 51 boards -49 (a six-card heart hand shows
interest where B bid the game), 2NT P 3NT -> 4NT 24 -34; halves straddle zero
(neutral).

Worst boards (C vs B, actor contract errors): S-SJS 1325 (-13:
1D-1H-1NT-2C-2NT-3H-4H-4NT-6H, par 3NT+1: seven hearts, 16 HCP, opener 12),
207 (-13: 1D-1S-2C-2H-3D-3S-4S-4NT-6S, par 3NT+1), 444, 442, 908 (all -13): a
slow call, opener's minimum sign-off, and the stronger hand asks anyway with
`slam_count` on opener's floor. S-SOL-BAL 1067 and 1138 (-13, -14) before the
minor-fit fix.

Tripwires (eb7bca2): `bid test` 4,462 of 4,462, `bid check` 0 errors,
`scripts/desc_lint.py` 0 labels (the new lines in the three deferred files
checked by hand), `scripts/check.py` sound. The whole corpus at `--limit 50`
(17,205 boards), C vs B: 108 boards changed (Fourth_Suit_Forcing 9,
Minor_Game_Or_Slam 8, New_Minor_Forcing 8, Two-Way_NMF 8, ...), all at
responder's rebid after the fourth suit or the relay and after; VERDICT
+49.9 IMPs (+0.46/bd; halves +7.8 / +42.1, agree), distance from par +46.

## Follow-up measurement (2026-12-14, Rick: go on part (d))

Same binary (rbb 3ef4844), `compare --par-all`, p default, VERDICT with halves.
Sets: S-SJS (2,000) and S-SJS2 (1,681 boards of the same `--where`, selected
`--from pavlicek:1M@3`, the deals of S-SJS removed), S-SOL-BAL, S-FSF. Arms:
A = e466c2d (before #260), C17 = d3ba6ed (this module as merged, Soloway floor
17), F1 = C17 + a cap on opener's sign-off, F16 / F17 = + quantitative 4NT
floor 16 / 17 HCP, G = F17 + pass the sign-off unless 33 HCP on opener's top,
E = F17 + the 2y rule below (the branch), the same at floor 15
(`--set tuning.responses.second_call.strong_jump_shift.hcp_min=15`) as C15,
F15, E15, and D = C17 + `--set bidding_conventions/xyz=true`.

**Sign-off (item 1): no effect, not kept.** "Game, no extras over the slow
call" (`shows hcp<=shown.hcp.min+3`) changed 0 boards (F1 = C17 on all four
sets): the ask is decided on opener's floor, which the cap does not move.
Using the cap, passing unless `hcp + partner.hcp.max >= 33` (G) is worse: -100
on S-SJS and -119 on S-SJS2 against F17, halves agree. The asks over a
sign-off win more than they lose; the worst boards stay as the PR #266 listed.
The F1 rule is not on the branch.

**Quantitative 4NT floor (item 2): 17 kept** (F1 -> F16 / F17, IMPs, halves in
brackets): S-SOL-BAL +60.0 (+26/+34) / +70.0 (+13/+57); S-FSF +127.1
(+38/+89) / +184.1 (+51/+133); S-SJS +22.0 (+11/+11) / +13.0 (+15/-2);
S-SJS2 +33.0 (+9/+24) / +37.0 (+13/+24). 15-16 HCP bid 3NT after the fourth
suit and opener's notrump answer.

**Soloway floor 17 against 15, each against A** (VERDICT, IMPs, per board in
brackets; halves even/odd):

| arm | S-SJS (2,000) | S-SJS2 (1,681) | pooled (3,681) |
|---|---|---|---|
| C17 (as merged) | -201.2 (-0.19) -120.6/-80.6 agree | -121.7 (-0.13) -100.9/-20.8 agree | -322.9 (-0.088) |
| C15 | -158.7 (-0.15) -150.9/-7.7 agree | -286.8 (-0.31) -167.1/-119.8 agree | -445.5 (-0.121) |
| **E17 (floor 17, 4NT 17)** | -188.2 (-0.17) -105.6/-82.6 agree | -84.7 (-0.09) -87.9/+3.2 differ | **-272.9 (-0.074)**, halves -193.5/-79.4 agree |
| **E15 (floor 15, 4NT 17)** | -145.7 (-0.14) -135.9/-9.7 agree | -249.8 (-0.27) -154.1/-95.7 agree | **-395.5 (-0.107)**, halves -290.0/-105.4 agree |

S-SOL-BAL (balanced 15-18, floor irrelevant) +142.0 (+0.99/bd; +97/+45) and
S-FSF A -> E17 -60.5 (-0.10/bd; -153/+93, differ), A -> E15 +51.7 (+0.09/bd;
-92/+144, differ). The two sets of the Soloway population disagree about
which floor is better (S-SJS prefers 15 by 43, S-SJS2 prefers 17 by 165), so each
number alone is within the noise of the set choice; pooled, floor 17 is within
Rick's -0.1/bd line with the halves agreeing, floor 15 is not.

**S-FSF -245 (item 4).** C17 vs A on S-FSF (616 boards): -244.6 = #260's -215.8
(A -> B, 375 boards) + the follow-up's -28.8 (B -> C, 474 boards, halves
differ). Of the -245: the two-level jump shift that no longer exists, 1D P
2H -> 1H 159 boards -126 and 1C P 2H -> 1H 114 boards -79, plus 1C P 2D ->
1H / 1D 43 boards -45 and the follow-up calls 2H P 2S -> 3C 10 -36, 1S P 3NT
-> 2C 94 -32. Gains in the same table: 1S P 3NT -> 2D 49 +44 and -> 2H 37
+34 (the balanced 15+ hands asking before 3NT). S-FSF holds 12-19 responders
with four hearts, so the 15-19 hands that used to jump are in it: it is
#260's population, not a tripwire for the follow-up. After the 4NT floor
(E17) S-FSF is -60.5 against A.

**XYZ (item 5, arm D, `--set bidding_conventions/xyz=true`, stock card
unchanged), D vs C17:** S-SJS -136.0 (-0.30/bd; -33/-103 agree), S-SJS2 -163.8
(-0.47; -60.8/-103.0 agree), S-SOL-BAL +37.0 (+0.13; +5/+32 agree), S-FSF
+118.2 (+0.11; +102/+16 agree). It loses on the jump-shift population
(1NT-rebid hands: 2C -> 2D 137 boards -11, 2C P 2D -> 3NT 41 -77) and wins on
S-FSF's 1x-1H-1S hands (1S P 2C -> 2D 347 boards +116, 3NT -> 2D 270 +70). Not
adopted.

**Responder's weak rebid 2y (item 6, responder-rebids.bid): measured, not
adopted.** GIB's cached tree (`.rbb-cache/gib-tree/xml/1C-1H-2D.xml`,
`1D-1S-2H.xml`, `1H-1S-2C.xml`, `1C-1S-2H.xml`, no new fetches): "2y: 3+ y;
6-10 total points", no six-card requirement (3+ is below the four that the
response showed). The pack reads "Weak: 6+" (6-10 points). Written as GIB
has it (five or more, 6-10 points; four was rejected at once, it took three
existing tests) it changes 0 boards of S-SJS, S-SJS2, S-SOL-BAL and S-FSF, and on
the whole corpus at `--limit 50` (17,205 boards, E vs the merged pack
d3ba6ed) 36 boards: **-38.0 IMPs (-1.05/bd; halves -8.9 / -29.0, agree)**,
no gains: 2NT -> 2S after a reverse (10 boards -18; the forced 2NT is
better), pass -> 2S (9 boards -11), 2NT -> 2H (2, -10). Par decides: reverted
(commit c417d45 and its revert on the branch), the rule stays "Weak: 6+".
GIB differs from us here and the corpus says we are right. **Rick,
2026-12-14: keep "6+".**

## Third set and the pooled line (2026-12-14, Rick: the -0.1/bd line is pooled)

S-SJS3: the same `--where` as S-SJS and S-SJS2, `--from pavlicek:1M@5`, the
deals of both removed (1,690 boards, BBA reference bid once). One binary (rbb
3ef4844), `compare --par-all`, p default. C = f4e23d9 (the merged pack at
d3ba6ed plus the 4NT floor of #272: the Soloway commits #260, #266, #272, and
nothing of #267/#268/#269/#271, which would pollute the comparison); A =
e466c2d. Cross-check T = the bottom-review tip 4314e43 (everything merged)
on the three sets.

| set | boards | A -> C | halves | A -> T (tip) |
|---|---:|---|---|---|
| S-SJS | 2,000 | -188.2 (-0.17/bd) | -105.6 / -82.6 agree | -173.2 (-0.16) |
| S-SJS2 | 1,681 | -84.7 (-0.09/bd) | -87.9 / +3.2 differ | -54.7 (-0.06) |
| S-SJS3 | 1,690 | -387.7 (-0.42/bd) | -4.6 / -383.0 agree (lopsided) | -383.7 (-0.41) |
| **pooled** | **5,371** | **-660.6 (-0.123/bd)** | **-198.1 / -462.4 agree** | **-611.6 (-0.114/bd)** |

The third set decides the line against floor 17: pooled -0.123/bd (the tip
-0.114), outside Rick's -0.1/bd, halves agreeing. S-SJS3's loss is the
one-level responses that no longer jump: 1C P 2D -> 1D 125 boards -93, 1D P 2S
-> 1S 121 -91, 1C P 2H -> 1H 128 -79, 1D P 2H -> 1H 152 -71, 1C P 2S -> 1S 116
-63.

## Opener over the self-set 3M: tried, not adopted (2026-12-14)

Responder's 3y in (a) sets his own six-card suit opposite opener's
denial. The controller's diagnosis put -80 net (-285 on the losses) on
opener's control bids and keycard asks with a singleton or void there
(S-SJS3 boards 181, 14, 194, S-SJS2 board 1022), so opener was made to
sign off in 4y with one card or none, above his control bids and keycard
ask, and responder to pass the sign-off. Measured (fsf-continuations
b8703b3 against 1466384, actor's contract errors, p default), the
sign-off lost the solid-suit slams: -146 on S-FSFX (1C-1H-1S-2D-2NT-3H,
AK98.J.J3.AK6542 opposite AKQ9853: base 7H, signed off 4H), -78, -60
and -20 on S-SJS, S-SJS2, S-SJS3 (about -300 in all); responder's pass
of it about -22. Gating it on opener's own slam values left a rule that
almost never fires (responder's 3y floor gives opener the count). Not
adopted; the keycard gate after a sign-off (no ask without a known
eight-card fit) is another branch's, in rkcb-1430.bid.

Opener over the slow 3m with a notrump bid behind him now bids 3NT
without slam values (it went to 5m): over all five sets of fourth-suit-forcing.notes.md (2026-12-14) 5D -> 3NT +174 and 5C -> 3NT -76.

## The 15-16 responder on the one-level route (2026-12-14, S-SOLN)

Rick, 2026-12-14 (option b): Soloway ships at floor 17; the 15-16 hands that
used to jump respond at one level and lose (S-SOLN, 667 unbiased deals,
responder 15-16: Soloway off -> on -156.1 on 349 changed boards, halves
agree; S-SOLU, responder 17-24, -18.9, about free). Design how responder shows
the strength on the one-level route; option (a), a plain 15-16 jump, is the
fallback.

**Diagnosis** (off -> on, the on route's contract errors, IMPs / boards):

| kind | IMPs | boards |
|---|---:|---:|
| overbid: slow 3M, opener's 4M sign-off, responder asks 4NT anyway (rkcb-1430.bid:144) | -185 | 18 |
| opener's 4NT over the slow call | -30 | 4 |
| missed slam, eight-card major fit | -106 | 55 |
| missed slam, nine-card minor fit | -66 | 19 |
| missed slam, eight-card minor fit | -33 | 17 |

The ask over the sign-off was the "Open" item of this file: the pass rule and
the ask both read `slam_count` (30 for the long hand), one point above the
count that made the try (`slam_count_interest`, 29), so opener's answer was
ignored. The missed slams have no dominant decision point: 27-31 HCP with a
fit, spread over FSF then 3NT, the NMF game calls, the direct 4M raises and
opener's answers, 1-3 boards each, and the same calls win elsewhere. By
responder's second call: FSF -94 on 88 boards, game-forcing NMF -91 on 26,
NMF -37 on 29, responder's reverse -50 on 11, the direct game raises about -50.
Responder's jump rebids and second-round jump shifts hardly occur: the loss is
after the relay, not in it.

**Changes.**

1. After the slow 3M (or 4m) and opener's game sign-off in the suit,
   responder passes unless six is worth bidding blind,
   `we.worth_yes(6, trump, 0)` (was `!slam_count`). The sign-off is the
   answer to the try; the same gate decides the 1x-1M-4M ask
   (rkcb-1430.notes.md, slam-site A/B, +99.9).
2. Responder's own minor raised by opener's three-card answer to the fourth
   suit (1C-1D-1S-2H-3D): 4m, past 3NT, is the slow call with slam interest
   (`relay_interest`); 3NT stays the minimum, and opener's 5m sign-off is
   passed as in 1. Standard practice, not yet cited.
   (After #307 the rule lives in `fourth-suit-forcing.bid` with the other
   slow calls; the pass of the sign-off stays here, read by state.)

**Measurement.** rbb 0.25.0 (rel025), `compare --par-all`, `--rules-at`,
`errors_diff.py` VERDICT (actor's contract errors, p default), even/odd
halves. B0 = 4b6ec07 (bottom-review), the branch = f8a3c9c.

| set (deals) | B0 -> branch | changed | /changed | /pop | halves |
|---|---:|---:|---:|---:|---|
| S-SOLN (667) | +96.8 | 28 | +3.46 | +0.145 | +25.0 / +71.8 agree |
| S-SOLU (1,333) | +18.1 | 36 | +0.50 | +0.014 | -17.9 / +36.0 differ |
| S-SJS (2,000) | +56.1 | 47 | +1.19 | +0.028 | +28.0 / +28.1 agree |
| S-SJS2 (1,681) | +21.8 | 45 | +0.48 | +0.013 | +16.7 / +5.0 agree |
| S-SJS3 (1,690) | -71.0 | 59 | -1.20 | -0.042 | -100.1 / +29.1 differ |
| S-SJS pooled (5,371) | +6.9 | 151 | +0.05 | +0.001 | |
| corpus `--limit 50`, all scenarios (17,205) | +91.0 | 18 | +5.06 | +0.005 | +59.0 / +32.0 agree |

Re-measured after merging #307 (base f4e3ac4, branch 7089b11): S-SOLN
+96.8 on 28 (+3.46/changed, +0.145/pop; halves +25.0 / +71.8, agree), S-SOLU
+47.1 on 19 (+2.48/changed, +0.035/pop; halves +9.1 / +38.0, agree).

Gates tried for change 1 (S-SOLN / S-SOLU against B0): `worth_yes` +96.8 /
-24.9 (alone; with change 2 S-SOLU +18.1); `!strength(hcp, points)>=slam`
+83.9 / -262.8 (76 boards, halves agree: 17-18 counts stopped making slams);
`worth_yes` or the slam-invite band +96.8 / +1.0. Kept `worth_yes`.
Change 2 alone (on top of 1): S-SOLN 0.0 on 5 boards, S-SOLU +43.0 on 14.

**Soloway off -> on, the branch in both arms** (off = the branch plus
#283's tuning, `soloway_types=false`, plain floor 15):

| set | off -> on, B0 (before) | off -> on, the branch | halves (branch) |
|---|---:|---:|---|
| S-SOLN | -156.1 on 349 (-0.45/changed, -0.234/pop) | **-81.3** on 349 (-0.23/changed, -0.122/pop) | -7.2 / -74.1 agree |
| S-SOLU | -18.9 on 502 | -0.8 on 502 (-0.00/changed) | -15.9 / +15.0 differ |

Reading: the branch takes about half of the 15-16 loss back (-156 -> -81);
S-SOLU stays free. S-SJS3 loses on the pass of the sign-off (4H P 4NT -> P,
23 boards -59; 4S, 16 boards -28: 16-18 counts whose slams made) and the 4D
try (15 boards -14), halves differ; S-SJS and S-SJS2 gain on the same calls,
and the three sets pool to +6.9. Not narrowed: the halves give no direction,
and the stronger gate tried (`!strength(hcp, points)>=slam`) cost S-SOLU
-263. The rest of S-SOLN's loss is the missed slams with a fit (above), with
no dominant decision point; option (a), a plain 15-16 jump below Soloway's
floor, is the remaining lever.

## Moved to the convention modules (2026-12-14)

The priority sweep (rbb `probes/tools/conv_priority_sweep.py --only
new-minor-forcing,fourth-suit-forcing`, rbb main 46d5824, corpus positions
from all50.json) found these rules ranked above the conventions' own
follow-ups (Rick's principle: a convention's follow-ups outrank the
generic rules). Real conflicts:

- After NMF and opener's three-card support, 3M was two calls: NMF's
  invitation and this module's "game forcing, slam interest, fit", read
  first (1D-1S-1NT-2C-2H-3H, 1C-1S-1NT-2D-2S-3S). The slam-interest fit 3M
  is gone; the invitation is 3M, a slam-interest fit bids 4M (NMF's 4M,
  no longer gated off) or keycard with the values (responses.test line
  222 moved from 3H to 4H).
- fit.bid's private-fit 4M (priority 1) placed the games after NMF and
  after the fourth suit's notrump answer, over the conventions' own 4M:
  fit.bid now stands aside there (`!answered nmf, !answered fsf`).

The rest are the deliberate slow calls (3M six with slam interest, 3m
fit, 4NT/6NT): no shared call, no overlapping hands with the minimum
4M/3NT (gated by `relay_interest`). They moved into fourth-suit-forcing.bid
and new-minor-forcing.bid unchanged, so the convention owns them; the
XYZ copies stay here. Accepted (generic, a different call, a more
specific hand): slam-entry's 6NT/7NT on the count and its "agrees, slam
interest" raises, rkcb-1430's keycard ask with a known fit.

After the change the sweep reports no offenders. Measured (rbb main
46d5824, base 75a7ce1 against c698bea, `errors_diff.py` VERDICT, actor's
contract errors, p default): S-NMFX 521 boards change, +24.7 IMPs (+0.05
per changed board, +0.012 per board), halves -35.2 / +59.9, differ;
S-FSFX 7 boards, +15.0 (+2.14 per changed board, +0.009 per board),
halves +9.0 / +6.0, agree. On S-NMFX the slam-interest fit hands that bid
3M now bid 4M (3S -> 4S -93 on 106 boards, 3H -> 4H -71 on 91) or
keycard (+48 on 212), and opener, reading 3M as the invitation, accepts
in game rather than cue-bidding (+136 on 66): net positive, halves
differ. Open: a slow slam-interest call with the fit after NMF that is
not 3M (a control bid at the four level) might win back the 4M losses.

## Open

- ~~The slam layer asks over a sign-off whenever `slam_count(trump)` holds on
  opener's floor.~~ Closed 2026-12-14: the sign-off is passed unless six is
  worth bidding blind (`we.worth_yes`), below.
- Balanced 15-17 with a five-card suit stays the biggest part of #260's loss
  against A (-242 of -364 on S-SJS); C barely moves it. Only a one-call
  description (the jump shift of a balanced hand, "type (c)") or the 15-HCP
  floor (the recorded alternative) buys it back.
- A declined quantitative 4NT cost (67 boards -71 on S-SOL-BAL): fixed by the 17 HCP floor (above).

## Sources

- 2026-12-14 (the 15-16 responder): Rick's ruling (option b) via the coordinator; `we.worth_yes` gate after rkcb-1430.notes.md "1x P 1M P 4M: the ask on `worth_yes` only"; the 4m slam try past 3NT after the fourth suit is standard practice, not yet cited; sets S-SOLN, S-SOLU (rusty-bidding-bot bcc-worktrees/sol-unb/sets.sh), S-SJS, S-SJS2, S-SJS3.

- 2026-12-20 (Rick, board 37 of Strong Club & 8+ Resp, SMP + KK): the pass of opener's sign-off moved from priority 5 to 12, above Kickback's ask (11). At 5 it lost to 4S over hearts, whose point count (30 on opener's floor) asked with 12 opposite 14-15 and played 5H. On 200 layouts fitting the auction, double dummy: 4H makes 80%, 5H 44%, 6H 7%. To come: the keycard asks on `we.worth_ask` with answer lists, which also weighs what the answers cost.

Read 2026-12-13, as in `docs/strong-one-level-path.md` "Sources":

- Larry Cohen, "1-level Wrap-up (Part 1)", https://larryco.com/bridge-articles/1-level-wrap-up-part-1 : jumps invitational, fourth suit forcing game forcing, a natural forcing bid next turn.
- The Bridge World, "Bridge World Standard" complete system, https://www.bridgeworld.com/pages/readingroom/bws/bwscompletesystem.html : sections I, II, III (invitational 2NT and three of a bid suit, splinter, slow arrival). The pack plays fast arrival, as `slam-entry.bid`.
- ACBL staff, "Fourth-suit Forcing", https://acbl.org/?p=3699 (2018, updated 2021).
- P. F. Dubois, *Bridge Bidding* (2024), ch. 32, https://pfdubois.github.io/BridgeBidding/AdvancedCB.html : two-way checkback, slow-shows after 2D.
- Larry Cohen, "Two-Way New Minor Forcing", https://larryco.com/bridge-articles/two-way-new-minor-forcing.
- Karen Walker, "Responder's second bid", https://www.kwbridge.com/rebids2.htm.
- Principle of fast arrival: https://en.wikipedia.org/wiki/Principle_of_fast_arrival .
- Rick, 2026-12-13: keep Soloway jump shifts at 17 and fix the follow-ups (common floors, not masking); `rules/base/responses.notes.md` "Soloway jump shifts".
- Measurements: this file; sets S-SJS and S-SOL-BAL (`docs/strong-one-level-path.md` section 5), S-FSF (rbb `docs/drafts/forcing-ask-denials.md`); rbb 3ef4844, bba-cli 0.5.0.
- Not consulted directly: Root and Pavlicek, *Modern Bridge Conventions*; Grant and Rodwell, *Two Over One Game Force*.
