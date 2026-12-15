# weak-jump-shifts (`weak-jump-shifts.bid`): notes

Weak jump shifts by responder over a one-level suit opening. The jumps
are in `responses.bid` (card fields `general.jump_shifts.weak_2` and
`weak_3`); opener's continuations and responder's answers are here.
Cases: `weak-jump-shifts.test`. Scenario: Weak_Jump_Shift (21GF-WJS-MSS).

## Structure

- Two level (1♣-2♦/2♥/2♠, 1♦-2♥/2♠, 1♥-2♠): six cards, 2-5 HCP. Over
  1♥, 2♠ also denies three hearts (BBA passes those hands).
- Three level (1♦-3♣, 1♥-3♣/3♦, 1♠-3♣/3♦/3♥): seven cards, 2-6 HCP.
- Opener after a two-level jump: pass; 4 of a major with 18+ and two or
  more; 3y (16-17, three cards) invites; 2NT asks (16-17 with three, or any
  strong hand with a minor jump): responder bids 3y (minimum, or no
  feature), a feature with 4-5, 3NT with 4-5 and two of the top three;
  3x with seven of opener's suit, not forcing; a new suit 17+, forcing.
- Opener after a three-level jump: pass; 4M with 17+ and two cards; 3NT
  with 18+ and a fit for the minor; 4 of his own major with seven (or six
  good ones) and 16+.
- Card precedence: weak beats strong at two (21GF-WJS-MSS sets both;
  BBA plays weak), and weak beats invitational at three (21GF-MSS,
  -Multi, -NoInvertedMinor set both; not probed).
- `responder-rebids.bid`'s 2/1 continuations and `rebids.bid`'s answers
  to a 2/1 and to an invitational three-level jump are switched off after
  a weak jump shift (`two_level_jump(x, y)` here).

## Corpus (Weak_Jump_Shift, 2026-10-05)

Same final contract as BBA on 6 of the first 50 boards before (strong
jump shifts), 17 after; identical auctions 0 to 14. All 500: calls
agreeing 80.1% (NS 77.0%). BBA's
range is 3-5 HCP at two and up to 6 at three. Remaining divergences at
the convention's calls are mostly EW's (BBA's GIB card competes over the
jump, ours does not), and BBA passing where our opener rebids 3NT with a
long minor (rebids.bid's 18-21 3NT, not this module).

## Convention score (2026-10-07)

`probes/tools/conv_ab.py --only weak-jump-shifts` (Weak_Jump_Shift, 500
boards): -0.62 IMPs per changed board before (Rusty +233, BBA +464, 372
boards), -0.02 after (Rusty +456, BBA +464; halves -68/+60), good.
What was wrong: **3NT opposite a weak jump shift.** rebids.bid's
"18-21 with six or more of my minor: 3NT" fired over the jump (1♣-2♠-3NT
with a singleton spade), and after opener's forcing new suit 3NT came
from 19. On the corpus deals 3NT opposite 2-5 HCP makes on about one
board in five even with 18-21; BBA almost never bids it. Now rebids.bid's
3NT is off after a weak jump shift (as its other rebids already were),
opener rebids a six-card minor at three with 18+ and a misfit (not
forcing), and 3NT after the new suit needs 22. About +220 of Rusty's
gain.

## Default on the 2/1 card (Rick 2026-12-14)

**Ruling (replaces the 2026-12-13 "21GF-DEFAULT plays Soloway").** On the
2/1 card, 21GF-DEFAULT, responder's uncontested two-level jump shifts
(1C-2D/2H/2S, 1D-2H/2S, 1H-2S) are **weak**: a six-card suit, 2-5 HCP,
the module's own. Soloway stays in the pack as a card setting
(`bidding_conventions/soloway`, and the strong box on the cards that
play it), not as the default. A strong hand responds at the one level and
continues with new minor forcing, fourth-suit forcing or a two-over-one
game force. A negative A/B result does not block it (Rick).

**How.** `wjs_on` now also holds when the card ticks the strong box
(`strong_jump_shifts:two_level`, every BBA 21GF card does), is a 2/1 card
(`bidding_conventions/two_over_one` is not off: the SAYC and Acol cards
write `play = false`), does not play Soloway, and the tuning switch
`responses.weak_jump_shift.default` is on (`tuning/common.toml`, true).
The weak jumps, opener's continuations and responder's answers are the
module's, as before; the strong-jump rules in `responses.bid` and the
Soloway continuations in `soloway.bid` already read `!wjs_on` (Rick's
principle: a convention's follow-ups outrank the generic ones; gated off,
not outranked). The switch is false in the `gib`, `bba` and `brill`
profiles (they play their own jump shifts). The 2/1 card's three-level
invitational jump shifts are unchanged (the card ticks them; the weak
three-level box stays off).

**Opener over the jump.** Pass; the invitational raise 3y (16-17, three
cards) and the 2NT feature ask (Bridge Bum: a forcing game try implying two
cards in the suit) were there; new this change: a **preemptive raise** of a
major (3y with exactly four and 11-15, 4y to play with five or more and
11-17; Bridge Bum: opener "may raise, not forcing"). Over 2NT responder
bids a feature or 3NT with a maximum (unchanged).

**Per card** (what each stock card plays on 1C-2H, 2-level jumps):

| card | jump shift (1C-2H over 1C, 17+ hand over 1H) |
|---|---|
| 21GF-DEFAULT and the other 21GF BBA cards that tick the strong box and play 2/1 (Flannery, Gazzilli, MSS, Multi, NoInvertedMinor, Ogust, PolishTwoSuiters, Puppet, SPECIALS, GIB-Bergen) | weak (new default) |
| 21GF-WJS-MSS | weak (its own box, as before) |
| 21GF-GIB | weak in the pack today: no card field tells it from DEFAULT; see the follow-up below |
| 21GF-SPECIALS2, BEN-GIB-BBO, Brill | Soloway (their `soloway` field; GIB's types, `soloway.bid`); no weak jump |
| 21GF-MSTandMSS | strong, Soloway types at 17 (its card does not play 2/1) |
| Basic-Bridge, SAYC, Natural, Natural-4CM | strong, Soloway types at 17 (SAYC and Acol cards: their own system) |
| Precision cards | their own 1C; no change |

**Follow-up for rusty-bidding-bot (not in this pull request).** Rick wants
21GF-GIB to keep Soloway, "since GIB plays it". The pack cannot tell its
card from 21GF-DEFAULT: the stock `cards/bbsa/21GF-GIB.bbsa` and its JSON
differ from DEFAULT only in "Fit showing jumps". The fix is on the card:
`metadata.tuning = "gib"` in `cards/json/21GF-GIB.json` (the profile sets
the switch off; it also brings GIB's other tuning values) or
`Soloway Jump Shifts = 1` in the stock `.bbsa` (GIB's own types,
`soloway.bid`). The `.test` cases here use `card 21GF-DEFAULT tuning=gib`
for the cases that played Soloway.

## Sources (default on the 2/1 card)

- Rick 2026-12-14 (ruling above).
- **Bridge Bum, "Weak Jump Shifts"** (https://www.bridgebum.com/weak_jump_shifts.php):
  the weak range, the six-card suit, opener's pass, raise, new suit and 2NT.
- **Robert S. Todd, "Thinking and Responding: Jump Shifts After 1-Level
  Openings - Weak and Invitational"** (Adventures in Bridge,
  https://www.advinbridge.com/this-week-in-bridge/512); "25 More Bridge
  Conventions You Should Know", chapter 12 (the convention's `see`).
- Not cited: the preemptive raise numbers (11-15 with four, 11-17 with
  five), ours, from the nine- and ten-card fits they raise; standard
  practice after a weak two.

## Open questions

- Weak jump shifts by a passed hand and in competition: the jump is weak
  in both here (Bridge Bum: on in competition). The card has
  `competitive.weak_jump_shifts_in_comp`; competitive rules are elsewhere.
- Weak and invitational both set: weak wins at three. Not probed.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 8 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Sources

- **Bridge Bum, "Weak Jump Shifts"**
  (https://www.bridgebum.com/weak_jump_shifts.php): ranges (2-5 and six,
  2-7 and seven) and opener's options. We take 2-6 at three (BBA's
  corpus maximum is 6).
- **BBA evidence:** the Weak_Jump_Shift corpus (500 boards): 2♠ over 1♥
  denies three hearts; opener rarely rebids a six-card suit.
- **Par on the corpus deals** (2026-10-07): no 3NT opposite the weak
  jump below 22; Bridge Bum's "rebid his own suit (not forcing)" covers
  the 18+ six-card minor.
- **Where we differ:** opener's 3y raise as invitational and the feature
  answers to 2NT are standard practice (as after a weak two), not yet
  cited.
