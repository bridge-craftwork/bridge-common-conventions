# Precision 1♣: notes

Plan: `rusty-bidding-bot/docs/precision-plan.md` (Standard Modern Precision,
SMP, is the default system; other Precision styles are card options).
Branch `precision` of this pack; every merge into it passes the tripwire
(`scripts/precision_tripwire.py`): the 2/1 cards bid identically to
`bottom-review`.

## Source register

Systems are not copyrightable; text and example hands are. Everything here is
written in our own words with our own hands, and cites chapter and page.
**No PDF text, extract or example deal from any source below is committed.**

| Source | Covers | Licence | Use |
|---|---|---|---|
| Daniel Neill, *Standard Modern Precision*, 2nd ed., Master Point Press (2017) | The default system: openings, 1♣ responses and continuations, competition, Kickback, Serious 3NT, Part 3 options | All rights reserved. Rick's private copy (bought 2026-12-09): cited by printed page, never quoted or copied | The spec. Cite "Neill, p. P" (printed page numbers). Rules below the openings come from the book; where a rule came from another source first, a later pass re-checks it against the book |
| Master Point Press free sample of the same book | Contents, opening table (pp. 12-15) | Same | Cite "SMP sample" |
| Chris Lambie-Hanson and Marla Slusky, *Precision Notes* (2014) | Transfer positives, NT ladder, TAB, TAB4, SAB, SCAB, CAB, interference over 1♣ | No licence stated: all rights reserved | Reference for the `transfer` responses and the asking bids; cite section numbers |
| Paul F. Dubois, *Imprecise Precision*, release 10.3 (2022) | Strength-first responses, 2♠ three-suited, heart relay, Beta control steps, TAB, CAB | No licence stated: all rights reserved | Second source; the `pass_double` interference scheme, Beta; cite section numbers |
| Karen McCallum and Kit Woolsey, *KK Relay* (Bridge Winners Press, 2021) | Shape relays over 1♣ positives, Control Ask, denial cue bids; ch. 20: Two-to-Go and Grammy | All rights reserved | Scope only; rules in our words, citing chapter |
| BBA `Precision.bbsa`, `Precision-14-16.bbsa` and the PBS corpus | The yardstick (1NT 13-15 and 14-16) | Black box only | `compare` against BBA's auctions; never model BBA's code (clean room) |
| Bridge Bum pages (Precision 2♦, impossible negative, Mathe, CRASH) | Short descriptions | Copyrighted web text | Cite, never copy |

## Card fields (P0)

All off or at the SMP default; nothing bids differently on a 2/1 card.

- `precision_1c` (the module switch): `responses` (`strength` default, `natural`), `min_hcp` (16), `min_hcp_balanced` (17), `impossible_negative`,
  `three_suited` (`two_s` | `by_shortness`), `passed_hand`, `rebid_ladder`
  (`smp` | `heart_relay` | `gf_relay`), `kokish`, `vs_interference`
  (`smp` | `pass_double` | `transfer`; the last two are not built), and `asking_bids`
  (`none` | `tab_cab` | `beta`, default `none`; P4, precision-1c-asking.notes.md; it replaced
  six switches `tab`, `tab4`, `sab`, `scab`, `cab`, `beta`).
- `precision_2d:shapes` (`4414_4405` | `with_4315`).
- Own definitions, off: `kk_relay` (with `control_ask` and
  `denial_cuebids`), `grammy`, `two_to_go`.
- The `.bbsa` map (convention-card): a Precision card (`System type` 3) turns
  `precision_1c` on with the defaults. BBA has no key for any other field here.

## P1: openings and the first response (rules, `.test`)

`precision-1c-opening.bid`, `precision-1c-responses.bid`, and the gates in
`base.bid` / `strong-openings.bid` (all on the `bidding_conventions/precision_1c`
switch: a card that does not play it bids exactly as before).

- **Openings** (Neill p. 12, App. D p. 201): 1♣ 16+ unbalanced, balanced
  from 17 above the card's 1NT range (14-16) and below 2NT, and 22+; 1♦ the
  catch-all with 2+ diamonds ("could be short"), 1M five-card, 2♣ six clubs
  10-15 (p. 74), 2♦ short diamonds. Weak twos, preempts, Gambling 3NT, 1NT and
  2NT are the existing modules. The one-level suit openings stop at 15 HCP
  while the strong club is played. The natural 1♣/1♦ rules and the strong 2♣ are
  off. **Our own definition, not the book's:** the 15-point upgrade
  (p. 13: "wants to be in game opposite a random 8 HCP") is 15 HCP, an unbalanced
  hand with a six-card suit, at most five losers and 17 points counting length (P2: the
  5-5 fifteens bid better as majors than as 1C on 13 SCS boards, errors 83 vs 117;
  the book's examples are six-card suits). "Good 10" (Rick's Q6)
  is not defined: a ten-count opens when base.bid's 12 total points say so.
- **1♣ responses, `strength`** (Neill pp. 15, 36, 45; App. D p. 202): 1♦ 0-7;
  1♥ 8-11 any shape; 12+ natural (1♠, 2♣, 2♦, 2♥ five or more, 1NT balanced
  without a five-card suit, 2♠ any 4441). Passed hand: 8-10, game forcing, the
  suits natural. The 7-point upgrade (ace-king, two aces, void, five-five or six
  cards) follows p. 36; the 11-point upgrade to 12+ is not written. The book's
  1♣-1♥ continuations (pp. 36-44) belong to P2.
- **`natural`** (our reading, SMP does not play it): 8+ game forcing, the suit
  or notrump. A transfer-positive value (Lambie-Hanson and Slusky, section 2) is
  a later, separate task; so are the relay options.
- **Balanced bands** (Neill p. 12 and p. 90; p. 124 for the option): 1NT 14-16,
  1♣ 17-19, 2NT 20-21, 1♣ 22+ (rebids 1NT 17-19, 2NT 22-24, 3NT 25-27, p. 15).
  BBA's Precision cards open 1♣ on 20-21 balanced, where SMP says 2NT: BBA's
  card is only a reference, we follow Neill. Neill p. 124 offers 2NT 19-20 with
  a 14-16 1NT and 1NT 15-17 in third seat vulnerable and fourth seat as
  partnership choices: `notrump.two_nt.range_*` and `notrump.one_nt.seat_vul`
  carry them and the 1♣ bands follow the card's ranges (test cases with the
  19-20 option).
- **`two_nt_opening`** (Rick, 2026-12-12; one field, several values).
  `smp` (default): 2NT 20-21 balanced, five-card suit allowed (Neill pp. 12,
  90); rebids 1NT 17-19, 2NT 22-24, 3NT 25-27 (p. 15). `smp_19_20`: 2NT
  19-20 with a 14-16 1NT, rebids 1NT 17-18 and 2NT 21-23 (p. 124; the 3NT
  edge and 24 balanced are ours). `bba`: no 2NT opening; balanced hands above
  the card's 1NT range open 1C and rebid 1NT 16-19, 2NT 20-22, 3NT 23+.
  The `bba` value is BBA's Precision and Precision-14-16 cards read as a black
  box: grid specs `probes/bba-2nt-{Precision,Precision-14-16}-{open,rebid}.toml`
  (rusty-bidding-bot, `rbb grid`, 2026-12-12): 1NT with 16 on the 14-16 card, 1C
  with every balanced 17-26 (and 16 on the 13-15 card); after 1C P 1D P: 1NT
  16-19 ("16 to 19 total points"), 2NT 20-22, 3NT 23-26. `minors` (5-5 minors
  2NT, Dubois 3.5 p. 9, with the heart relay) waits for the heart-relay ladder.
  Interaction with 2♦ and 1♦: none (2♦ and the 1♦ range do not read it).
  Rules: `precision-1c-opening.bid` (bands, the 19-20 opening),
  `precision-1c-rebids.bid` (the notrump rebids after 1♦; the other rebids are
  P2), the `!prec | tno is smp` gate on the 2NT rule in `strong-openings.bid`.
  The `.bbsa` map sets `bba` on a Precision card (convention-card branch).
- **2NT may hold a five-card major** (and any five-card suit): Rick, 2026-12-12,
  Neill p. 12 and p. 90. The opening rule takes every balanced 20-21 (5332
  included); test cases cover a five-card suit in each of the four suits, and
  `deals-opening-2nt-20-21.dlr` deals any balanced shape.
- **Impossible negative**: the SMP cheat sheet (App. D) has no such response:
  8-11 hands with 4441 bid 1♥ and 12+ bid 2♠. The field stays off by default;
  the rule (BBA's SCS_Impossible_Negative, a 1♦ with an 8-10 4441) is not
  written yet.
- **Precision 2♦** shapes (`precision_2d:shapes = with_4315`: Neill p. 12 lists
  4414, 4405, 4315 and 3415 in 2♦): the field is set on the stock card; the
  module still reads the Bridge Bum shapes with its weak-clubs clause until the
  next batch.
- **Answered from the book** (were "needs the book"): positive structure
  (1♥ 8-11, 12+ extras, 2♠ 4441), passed-hand positives, the upgrade
  principle, the impossible negative (not played), 1♣ rebids over 1♦ (1NT 17-19,
  2NT 22-24, 3NT 25-27; p. 15).

## P1-B: re-check against the book (2026-12-12)

Re-read Neill pp. 12-15, 36, 45, 55, 56, 69, 70, 74, 90, 124, App. D 201-204
against P1. Confirmed as written: 1♣ 16+/17+ balanced and the bands; 1♦ 0-7;
1♥ 8-11 any shape; the 12+ responses and 2♠ 4441; passed-hand positives
8-10; 1♦ "could be short" only when balanced 11-13, long or six diamonds
with a five-card major also open 1♦, 4135/1435 open 1♦ (p. 55, test cases);
a six-card suit is opened before a five-card major (App. D, p. 201: the base
rule's `S>=C` already does it, test cases); 2♣ six clubs, any side suit (p. 74).
Not in the book's Part 1, kept as ours: the 1♣ 15-point upgrade test, the
7-point step-response upgrade (p. 36 gives the principle, not a count).
Open for P2: the 2♥-response structure after 2♣ (p. 75) and the 1♦ rebids.

## Floor-only reading of the 1H game-forcing response (2026-12-14)

The 1C-1H "game forcing, 8-11 HCP" response shows `hcp>=8 | upgrade7`; its
top (11) moved to the rule's selection-only `when` (`hcp<=11 | upgrade7`),
so opener no longer reads a cap: the 12+ responses are the other calls.
Same bids. errors_diff vs bottom-review on the 17 scenarios that reach the
rule (8,500 boards): 2 changed, +7.0 (+3.50 per changed board, +0.0008 per
board; halves +0.0 / +7.0, differ; P 1H P: 3N -> 6N); tripwire (`--limit 50`)
0 changed. Part of the floor-only audit (Rick 2026-12-14).

## P2a: after 1C-1D (opener's rebids, responder's second call)

`precision-1c-after-1d.bid`, `.test` (Neill pp. 15-29). The notrump rebids are
`precision-1c-rebids.bid`'s (P1). **Gap closed from P1:** the 1D response now
sets `forcing=none`; the opening's game force had stayed on, so a weak
responder's second call could not pass (a pass after 1C-1D-2C was "forcing").

- **Opener, unbalanced** (pp. 16-17, "Majors First, Always"): a four-card or
  longer major is rebid first, even over a longer minor: 1H, 1S, forcing one
  round (`forcing=round`). Two majors: the longer, the lower of two fours
  (quiz: 4-4 bids 1H), the higher of two fives. The jump to 2H/2S is game forcing
  with five or more; our own threshold is 21 HCP (the book says "a game forcing
  hand", p. 16). No four-card major: 2C or 2D with six cards or a five-card suit
  with a four-card minor, not forcing; 3C/3D the same with 21+. The freak
  4S rebid (p. 16-17) and the 3M "sets the suit" jump are not written.
- **Kokish** (`precision_1c:kokish`, off by default; the book calls it optional,
  p. 15): 2H is five or more hearts with a game force or a balanced 25-26; the 2S relay
  is answered 2NT (balanced) or 3H; 3NT is then 27 and over. With it off, 2H is
  the natural game force.
- **Responder after 1M** (pp. 19-21): 1S over 1H with four spades, denying four
  hearts; 1NT "the double negative" 0-5, no support, no four spades; 2C "good
  hand, no fit" 6-7; 2D three-card support 5-7, forcing; 2M four or five trumps
  0-4; 2NT mini-splinter, four trumps and a singleton, 5-7; 3M four trumps,
  balanced, 5-7. The book's jump shifts (4-6 HCP, a great six-card suit), the
  double jump shift (a "splinter of splinters") and the opener's 4C/4D splinter
  answers are not written.
- **Opener's second call** after the raise (pass), the double negative (second
  suit, six-card suit, 2NT 22-23, 3m game force), 2C (2D: minimum, artificial,
  asking for doubleton support or the other major; the doubleton answers are not
  written), 2D (sign off or invite), 1H-1S (the raise 2S/3S, p. 19). 1NT meaning
  "1444 likely" (p. 19) is not written.
- **Responder after opener's minor** (p. 28): pass 0-5, 2M five or more 6-7, 2NT
  6-7, 3M seven cards.
- **Thresholds that are ours**: 21 HCP for the game-forcing jump; 5-7 vs 0-4 for the
  split of responder's second call (the book: "0-4 HCP" for a single raise, 5-7
  for the mini-splinter); 16-19 / 20-21 for opener's second call.
- Unmeasured: needs the P1-gap and tripwire runs below. Competitive auctions over
  1C-1D are P3's.

## P2b: after 1C-1H and the positive responses

`precision-1c-after-1h.bid`, `.test` (Neill pp. 36-45).

- **Opener's rebid after 1H** (p. 36): balanced 1NT 17-19, 2NT 22-24, 3NT 25-27
  (the `two_nt_opening` ladders, as after 1D; responder then bids the 1NT or
  2NT system, "systems on"); unbalanced, the primary suit: the longest of five
  or more, the higher of two fives, the five-card suit before a four-card
  one. A four-card major is **not** shown first here (the book's 1C-1H-2C with four hearts,
  p. 42). 4-4-4-1: the jump to 2S, 2NT asks, 3C 3D 3H 3S name the singleton
  (p. 41). A self-sufficient suit jumps (p. 41); the jump sets the suit and the
  cue bids follow in the slam layer. Our own: six good cards or seven,
  21+ HCP (P2: at 19-20 the jump lost 53 error-IMPs over ten SCS boards against a natural
  rebid, the cue-bid follow-ups being the generic layer).
- **Responder's second call** (pp. 36-40): the major fit is "flagged" at once, the
  raise of opener's suit with three cards, setting trumps and keeping the game force
  (`sets trump=...`), the hand-off to cue bids, Kickback and Serious 3NT; a new suit is
  responder's own primary suit; 2NT is the waiting bid with no fit and no side
  suit (p. 40). Minors are raised with four cards (the book raises on three
  in one example, p. 38; two examples disagree and 2NT is "more descriptive").
  The 4M super-splinter, jump shifts after 1H (splinters) and the 3-level
  waiting structure of p. 40 (3C/3D/3H answers) are not written; the generic
  game-force machinery covers those auctions.
- **12+ positives** (p. 45): opener raises a natural major of responder's
  (1S, 2H) with three cards, setting the suit; a minor with four; else the
  primary suit. The auction "proceeds exactly as over a 1H response". The 2S
  (4-4-4-1) response's 2NT ask is written for the 1H case only; its answers
  after a positive are not.
- Not written: continuations after 1C-1NT (opener's notrump systems on, p. 45),
  the interaction of Kickback (P0's field), the KK/Rowberg options.

- **Natural game-force development** (`precision-1c-gf.bid`; pp. 36-40): a fallback
  family at priority -20 to -29, between the conventions' own rules and the
  game fallbacks of base.bid at -40, wherever we are in a game force, no suit is
  agreed and they are silent: raise a major with three cards (the suit is then
  trumps for the slam layer), a new suit of five, a six-card suit again, a
  four-card major, then notrump. It is on whenever the card plays `precision_1c`,
  so it also decides game-forcing auctions that do not start 1C (a 2/1 response
  on the Precision card): the old outcome there was the 3NT or 4M fallback.
  On the 50-board SCS corpus the auctions after 1C-1H went from 3NT stops to
  second suits and fit raises; the effect on the 2/1 cards is nil (the switch is
  the card's).

## P2c: the 1D opening (pp. 55-67)

`precision-1d.bid`, `.test`. The natural responses of base/responses stay
(inverted minors and Reverse Flannery as the card says; the stock card plays 2H
only, Neill p. 63 has both 2H 6-9 and 2S invitational). Added:
2NT 11-12 balanced no four-card major, 3NT 13-16, 3C five-four minors
and 4C five-five minors 6-10, 3H/3S seven cards 6-9 (alert in the book).
Opener: 1NT 11-13 (the card's 1NT is 14-16, so a balanced 1D is 11-13), 2NT six
diamonds balanced 14-15, 2C both minors four-four or better, or 1-4-x-x (p. 57),
the reverse 2H 14-15 non-forcing (p. 57), jump 3C five-five 13-15, 3D a long good suit.
**1D-2C / 1D-2D** (pp. 59-61): the artificial rebids are written: 2D (over 2C) five
or more diamonds, 2H 11-13 balanced (says nothing about hearts), 2S the
undisclosed splinter, 2NT/3NT exactly 4-4-4-1 (over 2C) or six diamonds balanced
(over 2D), 3D/3H/3S the diamond hands; responder after 2H: 3NT, the 2S puppet,
3 of the minor invitational. **Not written**: responder's 2NT slam try after 2H, the
passed-hand variant, interference over 1D (P3).

**1D structure, SMP queue item b (2026-12-16; Rick: over 1D follow the book's own
structure, not 2/1).** Added in `precision-1d.bid` (priority 3, above the generic 2/1-style
rules, which still answer on the cards that do not play SMP):
- Responder: 2C game forcing or invitational with a long club suit, no four-card major
  unless six clubs and game forcing; 2D the forcing raise, alerted, including the
  invitational both-minors hand (then 3C after opener's 2H); a four-card major is bid first
  even with a five-card minor and game values (p. 56, 59). Passed hands keep the generic rules.
- Opener over 2C/2D: 3C artificial (exactly three cards in responder's minor, five in the
  other, a four-card major, unbalanced, game forcing), responder's 3D asks, 3H/3S answers
  (pp. 60-62); the splinter 2S is answered to responder's 2NT by steps (3C spades, 3D
  hearts, 3H the other minor; a splinter is never in diamonds). Opener's 2D over 2C no
  longer includes the 3C hand.
- Responder after 2H: 3H/3S six of the minor, five of the major, game forcing (the generic
  "raise, 4+H, slam interest" had misread it).
- After a one-of-a-major response (p. 56): four trumps raise (2M with balanced 11-13 or
  unbalanced 10-12, 3M with unbalanced 13-15); 1NT now denies four-card support.
  Deviations: the HCP thresholds of 2C/2D (12+ game forcing, 11 or 11-12 invitational) are
  ours, the book gives no numbers; steps of the splinter answer are ours where the book
  leaves the suit set open.

## P2d: the 2C opening and the 2D opening (pp. 74-84)

- `precision-2c.bid`, `.test` (pp. 74-80). The opening now declares
  `opening 2C = natural_clubs`, so the strong-2C responses of strong-openings.bid
  stand aside on a Precision card. Responder: 2D asks (10+), 2H/2S natural five
  8-11 not forcing, 2NT puppet to 3C, 3C/3D/3H six in the next suit, 3S 6-4
  game force, 4C preemptive raise. Opener after 2D: 2H a four-card major
  (2S asks: 2NT/3C hearts/spades 10-13, 3D/3H 14-15), 2S medium or maximum
  without a major (2NT asks: 3C medium, 3D/3H/3S shortness, 3NT), 2NT maximum
  with both majors stopped, 3C "the pits", 3D/3H/3S a side five-card suit.
  Ours: the 10-13 / 14-15 splits, 12-13 for medium, 10+ for the ask. The 2NT 5-5
  game-forcing hands (p. 77), responder's slam tries (3D) and the competitive
  structure (p. 80) are not written.
  **For P3:** the override means an opponent's natural `(2C)` pattern no longer
  reads this opening (on a 2/1 card the pack has no defence to a natural 2C of
  its own), so an overcall over it is the generic advance until a defence names
  `2C:natural_clubs`. The call grid of 2026-12-13: AKQJ75.K3.A4.Q75 over (2C)
  overcalls 2S ("extra values") by the generic rule; a 17-count balanced passes.
- **Rick, 2026-12-13:** the 2C puppet 2NT (four clubs, 0-5 HCP) and the 4C
  preemptive raise (6-9 HCP) are accepted as our reading of the book (p. 77 is
  loose). A BBA probe can check it later.
- `precision-2d.bid`: Bridge Bum's answers stay on a card without the strong
  club; **a Precision card answers the 2NT inquiry as Neill does** (p. 83): 3C
  every minimum (10-12), 3D a maximum 4-4 in the majors (game forcing), 3H
  maximum 4315, 3S maximum 3415, then 3D asks a three-card major after 3C; with
  exactly 4315 opener takes a 2H sign-off to 2S. The 4C/4D/RKC puppets after the
  relays and the mixed raises 3M (p. 83-84) are not written.

## The stock SMP card (2026-12-16)

SMP queue item a; the card is rusty-bidding-bot's `cards/json/Standard-Modern-Precision.json`, a separate small PR there. The book audit
(pages 13-91) found the card out of step with the book. Fixed on the card: 2NT opening
`smp` (already explicit since the 12-13 card commit; the audit had read the `.bbsa`,
whose import has no key for it and says `bba`, so the JSON is the card to use),
`rebid_ladder = smp` written out (1NT 17-19, 2NT 22-24, 3NT 25-27: Neill p. 15),
`transfers_over_clubs` on (p. 153), Serious 3NT on (Rick 12-09, Part 2; the book's
slam section), XYZ on (it already ran; now explicit, with checkback and two-way NMF turned off because `rbb card check` reported all three claiming the same slot). In this pack:
the natural 2C opening carries the `alert` flag (Neill p. 74) and has an `alerts.toml`
entry (`bidding_conventions/precision_1c`, rule alert), so the ACBL regulator alerts it
as well (it left natural calls unalerted before); the weak-two rule texts quote the
card's minimum length (`{d_len}+ diamonds`) instead of "six", which was wrong whenever
`min_length` was 5 (third seat, the SMP card). No bidding changes in the pack.
Open: the stock `.bbsa` (`cards/bbsa/Standard-Modern-Precision.bbsa`) cannot carry the
precision fields; a client that reads the `.bbsa` instead of the JSON gets
`two_nt_opening = bba` and none of the above. Rick: should the JSON always win for the
stock name?

## Opener's notrump ladder after 1C-1H in contested auctions (Rick 2026-12-16)

Rick, 2026-12-16 (fast lane): on the SMP card (`rebid_ladder = smp`) the 1C-1H ladder
(1NT 17-19, 2NT 22-24) also applies when they come in, where there is room.
`precision-1c-after-1h.bid`, `.test` (nine cases). **Written:** after 1C P 1H (1S): 1NT
17-19 and 2NT 22-24, balanced with a spade stopper (`stop(x)`: NT names their suit,
Rick 2026-10-16); after a two-level overcall (2C, 2D, 2H): 2NT 22-24 with a stopper (1NT
has no room, 17-19 keeps today's rules); after 1C P 1H X: 1NT 17-19 and 2NT 22-24, no
stopper asked (the double names no suit and our 1H is artificial; 1C itself is exempt
the same way). Only `two_nt_opening = smp`; `smp_19_20` and `bba` ladders are as before.
**Not written:** 3NT 25-27 in contested auctions and 1NT over a two-level overcall (no
room). Our judgment; the book gives the ladder only uncontested (pp. 15, 36) and says
a positive response to a double or an overcall develops "just like over a 1C-1H
auction" (pp. 46-47); it has nothing on opener's NT in these exact auctions.

**Measurement** (branch against `origin/bottom-review`, one binary, `--rules-at`; the
opponents never overcall an artificial 1H on their own (no rule), so the call is forced
with `bid-pbn --auction-prefix`). Deals from dealer scripts, North balanced 17-19 or
22-24 (25-27 only in the first pass), South 8-11, West the overcaller: 1S (5+ spades 8-16
HCP, 1,400 deals), 2C/2D (5+, 11-16, 500 each), 2H (400), X (4+ hearts, 11+, 1,000),
plus a second set of 22-24 hands (West 6+ suit 7-10 HCP, or X; 46/42/32/144/158 deals:
22+ opposite 8+ leaves 10 HCP to the defenders, so these are rare, one deal in about
200,000). The scripts are `lad`-style: `dealer north`, `shape(north, any 4333+any
4432+any 5332)`, `hcp(north)` in the band, `hcp(south)>=8 and <=11`, the West
condition. Each pack: `rbb bid-pbn -i F.pbn --ns-card Standard-Modern-Precision
--ew-card 21GF-GIB --auction-prefix "1C Pass 1H 1S" --json --par --rules . [--rules-at
origin/bottom-review]` through `cpu-gate.sh -c 4`; paired by board; NS contract errors
(`errors_p.errors`, the `errors_diff.py` p-weighting, profile `default`), the side that
made the first differing call, the doubling errors unchanged (0.0).

| group | boards | changed | NS contract-error gain (IMPs) | halves (even / odd) |
|---|---|---|---|---|
| A: West 1S, 17-19 and 22-27 | 1,400 | 1,126 | +512 (p = 1: +492) | +139 / +374 |
| A: West 2C, 2D, 2H | 1,400 | 0 | 0 | none: 1NT has no room, 22+ hands rare |
| A: West X | 1,000 | 1,000 | +292 | +191 / +101 |
| B: 22-24 only, 2C / 2D / 2H / 1S / X | 46 / 42 / 32 / 144 / 158 | 406 | +116 / +93 / +39 / +251 / +222 = +720 | +357 / +363 (2H odd -2) |
| total | 2,532 changed | | **+1,525** (p = 1: +1,492), 451 better, 154 worse | **+686 / +838** |

Mostly 3NT replaced by 1NT then a natural continuation, which finds 4M fits the
3NT fallback skipped. A subgroup is worse: a balanced 17-19 hand with a five-card suit
that used to bid the suit now bids 1NT after the double (2D -26, 1S -30, 2C +2, 2H +19
over 320 boards); kept, because the uncontested ladder does the same (1NT first) and
the total is far ahead.
**Dropped after measuring:** the 3NT 25-27 rule over 2H and 2D (-11 and -1.4, one board
each, the first pass). Partner read *every* 3NT from opener, the stopperless 22-24
fallback too, as 25-27 and bid 5NT and 6NT. 3NT does not change a call anyway
(the generic game fallback bids it), so it is gone; 25-27 opposite 8+ leaves the
defenders at most 7 HCP, so the auction rarely arises. Gap (closed below): a stopper-less 22-24 hand
over a two-level overcall bid 3NT by the generic fallback.
**Gap closed, and Rick's rulings (Rick 2026-12-16, answers on #345).** (2) Kept as built:
after their double, 17-19 with a five-card major bids 1NT first (the uncontested ladder's
order). (3) A balanced 22-24 hand with no stopper over a two-level overcall (1C P 1H
(2C/2D/2H/2S)) now doubles, as after 1C-1D (the same file's opener rules; Neill p. 30:
the balanced 22-23 hand doubles before showing notrump, the double being any hand of 21+),
instead of the generic 3NT; `precision-1c-after-1h.bid`, three more `.test` cases. The
continuation after the double is the generic one (partner bids 3NT with a stopper or his suit
naturally). **Measurement** as above (forced prefix `1C Pass 1H 2x`, SMP vs 21GF-GIB, base
`--rules-at origin/bottom-review`, one binary, paired; four dealer scripts, North balanced
22-24 with at most 1 HCP in their suit, South 8-11, West 5+ in the suit and 6-10 HCP,
300 deals each, seed 7): 1,200 boards, 1,168 changed, NS contract errors **+888 IMPs**
(p = 1: +881; by suit 2C +325, 2D +317, 2H +142, 2S +103), doubling errors 0, halves
**+395 / +493**, 155 better / 36 worse (the rest within 0.05 IMP).
Other open points: the opponents' own overcalls of 1C-P-1H have no rule at 21GF-GIB
when we play Precision (the artificial 1H gives them no suit to overcall over, so
the contested auctions never arise in `compare` and the SCS corpus); the tripwire
below can therefore see the change only where the corpus has such auctions.

## P3: competition (2026-12-13)

Files: `precision-1c-interference.bid` (responder), `precision-1c-interference-opener.bid`
(opener), `precision-1d-competition.bid`, `.test` for each, and
`rules/competitive/vs-natural-2c.bid`. All under `vs_interference = smp` (the
default; `pass_double` (Dubois) and `transfer` (Lambie-Hanson) are field values
nothing reads yet, so nothing is built for them).

**The 1C opening forces one round, not the game.** `precision-1c-opening.bid` set
`forcing=game`, which the engine reads as "neither partner may pass, whatever the
opponents do"; the book's 0-5 pass over their overcall (pp. 46-47) could not be
made. It is now `forcing=round`: responder still cannot pass an uncontested 1C,
and every positive response and the 1D negative set their own force.

**Over 1C (Neill pp. 46-54).** The 0-7 negative range is split, 0-5 and 6-7;
8+ shows shape at once and forces to game.
- After their double: pass 0-5, XX 6-7 (promises another call), a non-jump
  suit 8+ and five cards, 1NT 8+ balanced, a jump shift 5-7 with a good six-card
  suit (our reading of "all the strength in the suit": quality good).
- After a one- or two-level overcall: pass 0-5, or the trap pass (five cards, three
  of the top five, 6+ HCP; opener reopens with a takeout double, p. 53), X 6-7 any
  shape (at the two level also a balanced game force with no stopper), a new
  suit 8+ five cards game forcing, notrump game forcing with a stopper, the
  cheap cue bid (one level only) a balanced game force without a stopper, the
  three-level cue bid a three-suited game force, jump shifts 5-7 (six cards over a
  one-level overcall, seven over a two-level one).
- After a three-level overcall: pass 0-6, X game values with no primary suit
  (7 is enough), a suit game forcing, 3NT with a stopper. Four-level overcalls are
  not written: the book says only "guessing"; the generic rules act.
- **Two-suited and conventional overcalls are ignored** (Part 2, p. 147): the rules
  read every overcall as natural, so a cue bid is natural and nothing special is
  done for CRASH, Mathe or transfer overcalls. A footnote there (p. 147) says a
  transfer overcall makes the double always 6-7: the same rules.
- Opener after the semipositive double (pp. 137-139): a stack passes, 1S/1H four
  or more at the one level (five at two), 2x five or more forcing one round,
  1NT 17-18 with a stopper, 2NT 19+ game forcing over a one-level overcall (17-18
  over a two-level one), the cue bid a general game force, a jump a good six-card
  suit. Responder's second call (raise with 3+, 4 trumps to game over a two-level
  overcall, 2NT/1NT with a stopper, a primary suit, the cue bid) is ours,
  from the book's list at p. 137 and the 2NT/3m list at p. 139.
- Opener over the redouble is the same natural list without a stopper to heed
  (the book gives none): ours.
- Opener's reopening after 1C (O) P (P): a takeout double with 16+ and the takeout
  shape, a natural suit, 1NT/2NT 17-19 with a stopper. A stack passes only over the
  semipositive double, since a pass after (O) P would end the auction.

**The catch-alls.** A game-forcing hand over their suit with no five-card
suit, no stopper to bid notrump on and no balanced shape (a 4-4-4-1, say) has no
call in the book: the cue bid (the double at the two level) is the only
game-forcing call left, and is written so (priority -2). The compare at
2026-12-13 showed 8-10 HCP hands of this kind passing where BBA doubles. A notrump
overcall (1NT, 2NT) is read as natural too: pass 0-5, X 6-7, a suit game forcing,
notrump with a balanced hand and no five-card suit.

**After 1C-1D (pp. 29-34).** Their double of the 1D is ignored (the book's
footnote): the opener's rebids and responder's second calls of precision-1c-after-1d.bid
and -rebids.bid now also read `1C (P) 1D (X)`. Their overcall: opener pretends
they opened it. X is takeout (shape and 16+) or any hand of 21+; 1NT 17-19 with a
stopper (22-23 over a two-level overcall); a natural suit 16-20 not forcing;
the cue bid Michaels, 2NT Unusual over a one-level overcall; a jump a long good
suit invitational on tricks (the reverse of a weak jump); pass with a balanced
17-19 and no stopper, or the trap. Responder: over opener's takeout double a suit
(jump with 5-7, simple with 0-4), over a natural overcall pass 0-4, raise with 5-7
(ours; the book gives "invite with 5-7 HCP", p. 32). The Michaels hand needs
5+ in the other major and a minor over a major overcall (the book: "5 hearts and a
5-card minor"); the 3-level cue bid over a two-level overcall is not written.
**After a positive** (1C-1H and the 12+ suit responses) the book gives no
interference structure: the auction is already forced to game and the generic
game-force rules act (penalty doubles, bids as natural). Nothing is written here.

**Over 1D (pp. 66-68, 143-153).** The natural competitive structure is the
pack's generic one (negative double, free bids). Written: 3C both minors and 3D six
diamonds, both less than invitational, over a one-level major overcall (p. 67-68,
143). **Transfers after 1D-(2C) and 1D-(3C)** (p. 153) are the card field
`precision_1c:transfers_over_clubs`, **off by default** (the stock SMP card sets
it; BBA's Precision cards do not play it): 2D hearts, 2H spades, 2S diamonds
(invitational), 2NT an invitation, 3C a balanced hand asking for a stopper; over
3C, 3D/3H transfers, 3S game-forcing diamonds. The completion is
automatic; after it a cue bid is a game force (the book's example). Not
written: the "negative free bids" option (p. 150, "not a part of SMP"), the
1D opener's second call table (p. 141-142), responder's later calls in
competition (p. 145-146), the support double.
**A limited opener's licence to compete** (p. 140) is the generic competition
(compete-fit, total-tricks): the generic rules already compete 3-over-2 with a
known fit; nothing SMP-specific is written.

**A defence to a natural 2C** (`rules/competitive/vs-natural-2c.bid`, ours, the
weak-two defence a level higher). The opening declares `opening 2C =
natural_clubs`, so neither the weak-two nor the strong-2C defence read it. The
module is in `rules/competitive`, so the 2/1 cards carry it too, but only an
opening that declares `natural_clubs` reaches it: the tripwire (the 2/1 cards play
themselves) is unchanged. Takeout double 12+ with short clubs, a natural suit 12-16,
2NT 15-17, 3-level jumps. The advancer is minimal.

**Over our own 2C opening** (`precision-2c-competition.bid`, Neill p. 80): the
responses of precision-2c.bid are on over their double (they now read `2C (X)`
too; systems on); the redouble is 10+ with two or fewer clubs (ours: the book's
"defensive hand" needs a reading; a club-short hand cannot want to play 3C);
over an overcall X is negative (a four-card unbid major, 8+), 3C a competitive
raise, a two-level new suit five cards and 10+ forcing one round, the cue bid a
good club raise, 3NT to play. The quiz's three-level suit as game forcing is not
written. 2D is the Bridge Bum structure and already reads `2D (X)`; over an
overcall it keeps the generic rules (p. 87's redouble for the better major is
not written).

**Rick's rulings (2026-12-13).** `transfers_over_clubs`: Neill plays them (Part 2, p. 153), so the stock SMP card sets it (engine card change, once a pack snapshot declaring the field is synced); BBA's profiles stay off. The redouble over 2C X is 10+ HCP with at most two clubs: our reading (Rick 2026-12-13). Four-level overcalls of 1C stay generic. Opener's 5-4 minors and 4-4 Michaels reading after 1C-1D-(overcall) is accepted.

**Opener after a game-forcing response to interference, and responder after the
reopening double (2026-12-16, SMP queue item b; Neill pp. 46-48, 53-54).** (1) The
natural game-force development of `precision-1c-gf.bid` required that the opponents
have been silent, so after 1C (1H) 1S or 1C (X) 1S nothing but the game fallbacks of
base.bid answered (a jump to 3NT or 4M). A second block now runs the new-suit and
long-suit part of the ladder when they have bid (a new suit of five, a long suit again,
never their own suit: that would be a cue bid), one rung below the uncontested ladder so
total tricks, the penalty double and every convention rule outrank it. The book says only
that the auction develops as after 1C-1H. **Measured and left out:** the three-card raise
of a five-card major and notrump with their suit stopped lost to the generic game
fallbacks on random deals (bid-pbn, SMP card against 21GF-GIB, 1,000 deals each, DD
scores, branch minus base over the changed boards: with both, 1C (1H) -318 IMPs over 777
changed boards and 1C (2D) +584 over 579; without the notrump, -87 over 543 and +642 over
554; without either, +221 over 500 and +510 over 456): the raise cost 246 IMPs over 96 boards (a direct 4M beat 2M followed by a
slam try), the notrump 256 over 215 (a direct 3NT beat 2NT). So the generic game
fallbacks answer those hands. **Open question for Rick:** the 1C-1H opener rules (1NT
17-19, 2NT 22-24 and so on, written for the uncontested auctions) are not repeated for the
contested ones. (2) 1C (1x) P (P) X P and 1C (2x) P (P) X P: responder, who passed 0-5
or trapped, converts the takeout double to penalty with five or more cards headed by
three of the top five in their suit, otherwise bids the best side suit of four or more
cards with 0-5 HCP, or 1NT with 4-5 HCP and their suit stopped. Measured on 1,000 deals
(opener with a takeout shape, East a six-card diamond overcall, responder 0-5): +5,096
IMPs over 974 changed boards against passing every hand (a pass of the double with
no diamond stack leaves them in a making 2D doubled). Not written: the trap-passer's cue
bid or 2NT after the fourth hand bids another suit (p. 54), and the jump or 1NT with a
good five-card suit (the book gives no hand type beyond "very good for the pass").

**Open questions for Rick (answered above).**
0. The stock SMP card (engine, cards/json/Standard-Modern-Precision.json) cannot
   set `transfers_over_clubs` until the pack snapshot that declares it is
   synced: the card loader refuses an unknown field. Set it to true in that
   release.
1. `transfers_over_clubs` default: off on every card but the stock SMP card (which
   sets it), so BBA's Precision profiles stay faithful. Right?
2. Their four-level overcall of our 1C has no structure in the book; left generic.
3. A 4-4 Michaels cue bid and 5-4 minors for opener after 1C-1D-(O) are ours.
4. `upgrade7` in precision-1c-responses.bid still joins its parts with `|`
   (P6's finding, section "Practice deals"); not touched here.

## Practice deals (P6, 2026-12-13)

Twenty dealer scripts sit beside the rules (`deals-*.dlr`, each named by a
`[[deals]]` entry in `convention.toml`): one per opening (1C unbalanced and
balanced, 1NT, 2NT, 1D, 1H, 1S, 2C, 2D short) and per first response
(negative 1D, 1H 8-11, a seven upgraded to 1H, 1H with a 4441, 1S, 2C, 2D,
2H, 1NT, 2S for 4441, and a passed hand's positive). The impossible negative has
no script: there is no rule for it yet (see Open questions).

Hit rate: 100 deals each (seed 7), bid with `bid-pbn --json` on the
Standard-Modern-Precision card JSON with `general.min_hcp_open = 11` (engine
card change, Rick 2026-12-13), pack at origin/precision 87cac61; a hit is the
target call at the target seat.

| script | hits |
|---|---|
| every opening, every 12+ response, 1H (8-11, upgraded seven, 4441) | 100 |
| opening 2C natural | 99 (a Gambling 3NT hand) |
| passed-hand positive | 96 (opponents' weak twos) |
| 1C-1D | 85 |

Before the card change (min_hcp_open 12, ranges 12-14) the same scripts hit
the same except the 12+ responses (85-87, a direct 6NT from the slam-entry
rule, since fixed) and 1S/1H/2D short on the 10-15 ranges (74-84, because the
card passed the lighter hands).

Open: **1C-1D** is 85 because of the `upgrade7` define in
`precision-1c-responses.bid`, which joins its parts with `|`, so `longest>=6`,
a void and 5-5 each stand alone and upgrade any strength (the intent is a
seven with one of them): a 6-HCP six-card hand answers 1H.

Ranges: the natural opening scripts deal 11-14 HCP (2D 11-14). SMP opens every
11-count and a 10 by the Rule of 19 (Neill p. 128); the card does the 11 now
(`min_hcp_open`), not the 10s, which wait on a shared rule-of-N card setting.
A 15 may upgrade to 1C or be a 1NT, and 5332 hands with 14 are 1NT, so the
major scripts leave them out. Third-seat lighter openings (p. 131) are not
dealt here.

## Responder after opener's game-forcing jumps over 1C-1D (2026-12-15)

`precision-1c-after-1d.bid`, end of file; `.test` (12 cases, own hands). Before,
no Precision rule answered 1C-1D-2H/2S/3C/3D, so base's game fallbacks chose
(4M, 3NT, 5m; the convention-over-generic sweep of #321). Neill p. 15 says the
2M jump goes on "as over a standard 2C-2D-2M"; pp. 16-17 make the 3m jump the
game-forcing form of the minor rebid. Responder's calls are ours, in that
standard style: 3M three trumps with some values (4+ HCP or an ace), 4M three
trumps and nothing (fast arrival), a five-card suit of one's own, 2NT the
waiting bid with no fit; over 3m, 4m with three, a five-card major, else 3NT.
Under Kokish the 2H block stays off (2H is the relay). Not written: the
"cheaper minor second negative" (Neill: optional).

Measurement (rbb v0.27.0 676ba05, compare SCS*, Mathe, Weak_NT_* with
`--par-all`, bottom-review via `--rules-at` vs this): 104 boards changed,
errors_diff VERDICT **+72.2 IMPs** (+0.69 a changed board; halves +19 / +53,
agree), p = 1 +47, distance from par +60. Calls agreeing with BBA unchanged
(77.3%); "no rule in a live auction" unchanged (473): no new reading gaps at
BBA's positions. Losses: 3M -> 4M with two weak raises (10 and 14 boards,
-24 each) and 3H -> 4C (12, -21); gains over 3D and the 2NT wait.

## Responses to 1M: 2/1 game force and 1M-4M (Rick 2026-12-16)

`precision_1c:major_responses` (`standard`, default; `two_over_one`). The
stock Standard-Modern-Precision card plays `two_over_one` and a forcing 1NT
(set in the card repo, with this pack); BBA's Precision cards and every
other card are unchanged. Implementation: `rules/base/responses.bid` reads
`gf21p` = the 2/1 convention's own field, or a Precision card with
`two_over_one`, so the 2/1 modules (responses, opener's rebids in
`rebids.bid`, `game-force.bid` through `sets forcing=game`) are reused, not
copied. `system_category` and the card's `two_over_one` field are not
touched; weak-jump-shifts.bid keeps reading the card's field alone (so the SMP
jump shifts stay as they were). Tests: `rules/base/smp-major-responses.test`.

Where each part comes from:

- **From the book (Neill):** responses to 1M are the partnership's
  normal ones, and the book names a forcing 1NT and 2/1 game force as
  options; a game force is 13+ HCP in value, a constructive raise about 8 to
  a poor 11 HCP, and opener has exactly 11-15 (Part 1, chapter "1H and 1S
  Openings", p. 69). Opener's two 2/1 rebid styles are in Part 2, "2/1
  auctions": game forcing unless a suit is rebid (Lawrence style) p. 134,
  and natural, every 2/1 a full game force, p. 135 (it points to Grant and
  Rodwell). The book does not choose between them or define the 1NT
  further.
- **From the 2/1 cards (where the book is silent):** the 2/1 ranges
  (12 HCP with 13 points or 13 HCP; read as the book's 13+ in value), the
  forcing 1NT 6-12 and what opener does over it, the constructive raise
  from 8 support points, and the continuations after a 2/1. The default
  `rebid_style = bergen` is the closer fit to the book's second style (p.
  135: 2M promises six, 2NT is 5332 and shows nothing special, a new suit
  shows no extras); `lawrence` is the first style (p. 134). The card does
  not set it.
- **1M-4M (Rick 2026-12-16; book p. 69):** a preempt, or any hand with
  three-card support and game values that sees slam as remote; the book
  says it must be alerted, and that a double after they compete over it
  shows the power raise with three-card support. Read
  by one rule (`responses.bid`, the reader after `3N`): 5+ trumps from 5
  HCP, or 3+ trumps with 13+ support points, up to 15 HCP (opener
  cannot have more than 15, so responder's slam interest is the one
  case it is not for); chosen as before (the preempt rule, the 13+ game
  raise at priority -3), both now alerted on a Precision card;
  `alerts.toml` has the entry. Opener passes (`rebids.bid`, priority 30,
  above the keycard asks): the book gives opener no slam try over it, not
  even with a maximum (checked pp. 69, 125-135), so there is no maximum
  exception. The double after interference is not built (gap).
- **Not in the book, ours:** the 2/1 1NT being non-forcing on a card that
  sets neither field (the stock card sets `forcing`).

**Open question for Rick (1D).** Over 1D the 2C response is left as it was:
natural, 11+, forcing one round, not a 2/1 game force. The book's 1D
responses (p. 59, a known gap in the page-by-page audit) are a separate
structure, and a 1D opener may be short. Should 1D-2C/2H become game-forcing
when `major_responses = two_over_one`, or follow the book there? Not changed
here.

## Gaps from the KK-vs-2/1 match (2026-12-22)

The Rusty-vs-Rusty match of the Standard-Modern-Precision-KK card against
21GF-DEFAULT (rusty-bidding-bot `.rbb-cache/cup-card-ab/2026-12-22-p2`,
`precision-gaps.md`) found holes in these modules that generic rules and the
natural-development fallback filled. Rick approved the three fixes below
(2026-12-22). Every threshold here is ours; the book gives the answers, not
these continuations.

- **Missing paths** (`precision-1c-after-1d.bid`, end of file; `.test`, own
  hands). Responder after opener's game-forcing 3m over 1M-1NT, 1M-2C, 1H-1S
  and 1S-2H (Neill pp. 19-21 define the 3m; responder's answers are ours):
  preference to the major with three, six of responder's own major, the minor
  raised with four and a shortness, else 3NT; never a new suit at the four
  level (board 1291: 4H doubled six off; 64 boards on the path). Opener's
  answer to the preference (4M with five, 3NT with four, 5m with six and a
  shortness). Opener after 1C-1D-2M-3x, 2M-2NT, 3m-3M and 3m-3NT: the raise,
  3NT, and a notrump slam on the strength bands (6NT on responder's floor, the
  quantitative 4NT when slam is there opposite his top; board 4845, 26 HCP
  stopped in 3NT, 7NT making). The pass of 1H-1S-3m (a game force) is gone;
  the pass stays for the invitational 3H/3S.
- **1D** (`precision-1d.bid`): opener after 1D-2NT accepts with 13, or 12 and
  five diamonds (the base rebids' 14 was a standard-opening threshold; board
  6903); 1D-3H/3S: game with a doubleton and 13+, else pass; 1D-3C and 1D-4C:
  game in the better minor with 14+, else the better minor below game. The four
  jump responses moved to priority 3: splinters.bid's minor splinters
  (1D-3H/3S/4C, priority 2) were read instead at equal priority.
- **2C** (`precision-2c.bid`): the 2D asker is the captain (`sets
  captain=me`) and places after every answer: game in a known 4-4 major fit,
  3NT, 5C with the opener's shortness unstopped, 6NT/6C only on the strength
  bands (board 7853: 6C one off, 3NT making). The brakes (2D-2S-3C) are passed.
- **precision-1c-gf** (gap 2): only after our strong 1C (opener's shown floor
  15+; it fired after 2D, 1D and 2C openings, 69 boards); by role, after Rick
  2026-12-22 ("whoever starts a relay or an asking sequence is captain from
  that call on"): the captain with partner's exact pattern places by
  `we.place` (a suit slam only in an eight-card fit, as the KK asker) and
  describes nothing; the limited hand (partner the captain, or the 1C-1D
  negative) shows no suit past 3NT; a 4-4 major fit is raised; notrump is
  3NT only (it bid a natural 4NT); above 3NT the cheapest call in partner's
  longest suit; a slam path (6NT, quantitative 4NT on the bands) for the
  leading hand opposite a limited one. The 2NT opening (20-21) also passes
  the 15+ gate: no term names the opening call, and the notrump system
  answers there first.
- **Captaincy by asking** (Rick 2026-12-22): `sets captain=me` on the 2D
  opening's 2NT ask (precision-2d.bid) and the 2C opening's 2D ask.
- A check, `scripts/ask_paths.py`, walks every path of the Precision modules
  and the KK relay from the opening (opponents passing) and lists the forced
  positions no convention rule answers (a report; `--check` fails on
  positions with no rule at all).

## Gaps of the KK-vs-2/1 match, second round (Rick 2026-12-23)

The leftover easy gaps of precision-gaps.md (gaps 4, 6 and 7, and the notrump
rebid paths of `ask_paths.py`), one pack change before the Brill Cup card
freeze:

- **1D (competition and opening, gap 6).** Opener over 1D (1S) 3C (4S): 5D or
  5C, the better minor, with a fit and 13+ HCP, else pass (board 6474; our
  threshold). Responder's strong one-suiter over a one-level major overcall:
  the other major at the two level with six or more cards and 12+ HCP,
  forcing one round (board 1221; the generic free bid is capped at 9 and left
  such a hand no call). "Good 10-15" is made true: a 10 opens 1D only
  unbalanced with a five-card suit or a singleton or void; a flat 10 passes,
  11 and more open as before (boards 2696, 1221). The SMP stock card's own
  minimum open (11, Rick 2026-12-13) is a separate field and was not changed.
- **Thresholds (gap 7; Rick 2026-12-23).** After 1C-1D-2m-2NT opener accepts
  with 18+, or 17 with a running suit (board 4317). The 2C opening's transfer
  invitation (3C/3D/3H) is accepted with a doubleton or singleton in the suit,
  a maximum (14+ HCP of the 11-15, Rick 2026-12-23; board 5458's
  12-count now completes the transfer) and a running club suit: 4x. "A
  running suit" is five cards headed by A-K-Q or six with two of them
  (`running_suit`, precision-1c-opening.bid). The cards Standard-Modern-Precision
  and -KK play the limit raise 1M-3M (the 21GF-DEFAULT field `jump_raise.inv`)
  in place of BBA's preset Bergen and weak jump raise (board 6959: 11 HCP and
  three trumps had no limit raise; the card README row). `smp-major-responses.test`
  expected a constructive 2S there and says 3S now.
- **The notrump rebid paths (ask_paths.py, Standard-Modern-Precision).** After
  1C-xx-1NT/2NT the notrump system is on (`we.systems_on`): its transfers and
  minor transfers answer. precision-1c-gf's suit-showing fallbacks (a new
  suit of five, a long suit again, a four-card major) stand aside there; they
  made calls the system read as transfers (3H over 2NT completes to spades),
  the 14 forced positions of the report. The game force stays natural beyond
  the system's own continuations. Ours, not the book's.
- **Placement over a fitted suit slam (gap 4; kk-relay-asker.bid).** The
  priority-4 group (the contracts that are not six of a suit) now gives way to
  a six of a suit with a known fit of eight that is best once only the *other*
  sixes are out (`kk_six_wins`), and has its own 6x rules; before it excluded
  every six-suit, fitted ones too. On the match's boards the engine on main
  (PR 257/258) already bids 6D on 5943; 2417, 9354 and 8174 have no eight-card
  fit anywhere, so 6NT there is the counter's optimism over the seven-card
  suit slam the rules forbid, which is gap 5 (relay judgment), left alone.

## Gaps of the KK-vs-2/1 match, third round (2026-12-24, before the Brill Cup)

From the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`). Fixes where the call is natural and its meaning standard; each has
`.test` cases.

- **Responder after 1C-1D with 8 HCP** (precision-1c-after-1d.bid). KK's
  negative is 0-8 (kk-relay-responses.bid), SMP's 0-7, and every follow-up
  here stopped at 7 HCP: an 8 had no call over opener's forcing 1M or his 2m
  and passed (about 105 no-rule passes, the largest group of the match). The
  ranges now have no top of their own (`hcp>=6`, `hcp>=5`): the negative caps
  them, 7 on SMP and 8 on KK. The texts say "6+"/"5+" for the same reason.
  The raises with four trumps (2M, 3M, the 2NT mini-splinter) keep 5-7: the
  first paired run (p6) showed an 8 with four trumps reached game before (by
  the generic game rule) and lost 58 IMPs on 6 boards stopping in 3M, so an 8
  with four trumps now bids 4M directly.
  The 2C text "under three spades, under five hearts" was read by the meaning
  parser as three or more spades and five or more hearts (the opposite); it
  says "at most two spades, at most four hearts" now.
- **Opener after 1C-1D-2m-2M** (responder's five-card major, not forcing): no
  rule; opener passed 2H with 20 HCP. Now 4M with three-card support and 18+,
  3M with support below that, 3NT with 19+ and no fit, else pass.
- **Precision 2C in competition** (precision-2c-competition.bid): responder
  had no pass over their overcall (no rule), nor any call over their 2NT;
  opener had no rule after the negative double (he passed 2D doubled with
  6-5). Added: responder's pass and natural 2NT (10-12, a stopper); over their
  2NT a values double, 3C and pass; opener's four-card major after the
  negative double, else a pass that leaves the double in; his pass of the
  competitive raise. A first version also had 2NT, 3NT and 3C after the
  double; in the paired run they lost against the pass (their contract
  doubled), so they are not written.
- **1D-2m-2H (11-13 balanced)-3m invitation** (precision-1d.bid): opener had no
  rule; now 3NT with 12-13, else pass (over 3C after 2D, 3D with longer
  diamonds).
- **After 1D (2C) and a completed transfer** (precision-1d-competition.bid):
  responder's only calls were the 3C cue and a generic runout; now the
  competitive pass, the invitations (three of the major with six, 2NT with
  five and a club stopper), game with six, 3NT with five; opener answers them.
- **The 1D opening's and the 2M raise's texts.** "good 10-15 ..., or balanced
  11-13" was read by the meaning parser as *balanced*, and the raise's "11-13
  balanced or 10-12 unbalanced" as unbalanced, so a 2/1 opponent hearing them
  read every KK 1D as balanced and then threw out the raise as a
  contradiction (about 190 contradicted readings in the match). Reworded to
  "10-15 HCP (a 10 needs a five-card suit or a singleton; with no long suit
  11-13)" and "10-13 HCP (10-12 with a singleton or a five-card suit)", which
  the parser reads as our rules do. The conditions are unchanged.
- **A balanced 10 that does not open** (base.bid): the "good 10" (Rick
  2026-12-23) left the balanced 10 with a five-card suit without a pass rule
  (121 no-rule passes); it has one now, on the Precision card only.

Not changed (questions for Rick, in the PR): the NMF floor (1C-1S-1NT-2D made
with 7 HCP, then responder has no call over 2S), the 1D-2D-2H-2NT-3D path where
the inverted-minor and Precision 1D rules meet.

**1D-2D on the KK card (2026-12-25, Rick: "1D openers should follow the SMP
book").** The 1D-2D-2H-2NT-3D path came from inverted minors, not the book: the
card plays inverted minors, and its 2D (10+, priority 0) takes the 10-11 counts
that the book's 2D (game forcing, the six-diamond game force, or 11-12 with both
minors; pp. 59-61) leaves out; its 2NT (10-12 balanced) and "minimum, unbalanced"
3D then followed opener's 2H. Where the book puts those 10-11 counts (1NT? a 3D
invitation?) is not in these notes, so it is a question for Rick, not invented.
First try, measured and dropped: the inverted raise off over Precision's 1D. On
the first 2,400 boards of the paired match it lost about 29 IMPs on 12 boards:
the unbalanced 10-11s with six diamonds had no response and passed 1D, and the
balanced 10s with five diamonds went 2NT-3NT down. Kept instead: opener answers
1D-2D-2H-2NT as he answers 1D-2NT (3NT with 13, or 12 and five diamonds; his 2H
has limited him), and with a minimum signs off in 3D with three or more diamonds
(responder passes), in 2NT with two, and responder's game calls after 2H (3NT, the 2S
puppet) start at 12, the 2C/2D game force's floor (ours; they read 13, so a
12-count that had forced found only the 11-12 invitation); the 3m invitation
is the 11-count with six (2C's invitational hand). Still not written from the
book: responder's 2NT slam ask after 2H, and opener's rebid with 5-4-2-2 (it
bids the 2S splinter, whose 2NT answer needs a short suit, and then
inverted-minors' 3D answers).

## Open questions

Rick's plan questions 5-13 (docs/precision-plan.md, section 9) are open; the
fields exist so they can be answered by a card setting.

**The 1D opener's second call over interference (2026-12-16, SMP queue item b; Neill pp.
141-142).** Written: after 1D (1H) 1S (P): 1NT 11-13 with at most two spades (no stopper
promised), 2C both minors, 2D six diamonds; after 1D (P) 1H (1S): 1NT with a spade
stopper and at most two hearts, 2C both minors (the support double with three hearts
keeps priority over the minors). **Left out after measuring** (1,000 random deals per
auction, bid-pbn, SMP card against 21GF-GIB, DD scores, branch minus base over the changed
boards): the book's raises over 1D (1H) 1S (2S a minimum three-card raise, the 2H cue
bid for a maximum three-card or balanced four-card raise, 3S a maximum unbalanced
four-card raise) and 2D over 1D (P) 1H (1S) scored -193 IMPs over 135 boards and -284
over 313 (the cue bid is artificial with no follow-up of ours, responder passes the
limited 3S that the generic jump raise used to push to game, and responder passes a 2D
that the generic rules treated as forcing); with only the calls above: 1D (P) 1H (1S)
+285 over 191 changed boards, 1D (1H) 1S -43 over 67 (23 better, 24 worse: noise, kept
as the book's own definition). The generic raises (2S, 3S 16-18) therefore still answer
there. **Open for Rick:** write the cue-bid raise with its follow-ups later. Not written:
responder's later calls in competition (pp. 145-146: the scrambling 2NT, the penalty
double), the 1NT-response structure (p. 142), the reopening double over a pass.

## Sources

Cited above: Neill (SMP), Lambie-Hanson and Slusky, Dubois,
McCallum and Woolsey, BBA corpus (black box), Bridge Bum.

P3 (competition): Neill, Standard Modern Precision 2nd ed.: Part 1,
"Handling interference over 1C" (pp. 29-34 after 1C-1D, pp. 46-54), "Handling
interference over 1D" (pp. 66-68), "Handling interference over 2C" (p. 80),
"Handling interference over 2D" (p. 87); Part 2, "Continuations after a
semipositive (6-7) double" (pp. 137-139), "A limited opener has license to
compete" (p. 140), "1D opener's second call in competition" and "Responding to
1D in competition" (pp. 141-146), "Handling 2-suited or random interference over
our 1C opening" (pp. 147-149), "Negative free bids at the 2-level" (pp. 150-152),
"Transfers after 1D-(2C) and 1D-(3C)" (p. 153). Everything read from the
private copy, cited by chapter and page, no text or example hand taken. The
natural-2C defence is our own judgment (the book has no defender's side).

Responses to 1M (2026-12-16): Neill, Standard Modern Precision 2nd ed., Part 1 "1H and 1S Openings" p. 69; Part 2 "2/1 auctions" pp. 134-135; "Taking full advantage of limited openers" pp. 125-126 checked for the 1M-4M and found nothing on it. Rick 2026-12-16 (play 2/1 game force, 1M-4M wide and alerted, opener passes).

Opener's ladder in contested auctions after 1C-1H (2026-12-16): Rick 2026-12-16 (fast lane), Rick 2026-10-16 (NT needs a stopper in their suit); Neill, SMP 2nd ed., pp. 15 and 36 (the uncontested ladder) and pp. 46-47 (positive responses over interference develop as uncontested), paraphrased: the book has nothing on opener's notrump rebid in these exact auctions, so the extension is ours.

Gaps from the KK-vs-2/1 match (2026-12-22): Rick 2026-12-22 (approval of the three fixes; captaincy: whoever starts a relay or asking sequence is captain from that call on, the captain who knows partner's pattern places, the limited hand never shows suits past 3NT); Neill, Standard Modern Precision 2nd ed., pp. 19-21 (opener's 3m after 1C-1D-1M), pp. 15-17 (the 2M and 3m jumps), pp. 55-67 (the 1D opening and its jump responses), pp. 74-80 (the 2C opening and its 2D ask): the continuations written here are not in the book and are ours. Measurement: rusty-bidding-bot `.rbb-cache/cup-card-ab/2026-12-22-p3/report.md`.

Gaps of the KK-vs-2/1 match, second round (2026-12-23): Rick 2026-12-23 (approval of gaps 4, 6, 7 and the notrump rebid paths; the thresholds 18+/17 with a running suit, the 2C transfer accepted with a maximum, a short suit and a running suit, the limit raise for the KK card; "good 10" meaning no flat 10); the 5-4 and 5-5 minor jumps and the 1D opening's limits follow Neill, Standard Modern Precision 2nd ed., pp. 55-67 and 141-146 (chapter and page only), the continuations written here are ours. Measurement: rusty-bidding-bot `.rbb-cache/cup-card-ab/2026-12-23-p4/report.md`.
- 2026-12-24: the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`). The third-round fixes above are standard practice, not yet cited; the KK negative's 0-8 is McCallum and Woolsey, KK Relay (2021), Ch. 4 (as kk-relay-responses.bid cites it).
