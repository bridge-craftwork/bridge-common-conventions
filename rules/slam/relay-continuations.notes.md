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

## Open

- The slam layer asks over a sign-off whenever `slam_count(trump)` holds on
  opener's floor; "Signoff" (`slam-catch.bid`) narrows nothing, so the floor
  overstates opener. The worst S-SJS boards are that.
- Balanced 15-17 with a five-card suit stays the biggest part of #260's loss
  against A (-242 of -364 on S-SJS); C barely moves it. Only a one-call
  description (the jump shift of a balanced hand, "type (c)") or the 15-HCP
  floor (the recorded alternative) buys it back.
- A declined quantitative 4NT costs (67 boards -71 on S-SOL-BAL); a stricter
  gate (16-17 HCP) is untried.

## Sources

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
