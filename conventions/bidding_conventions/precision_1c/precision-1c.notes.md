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
  (`smp` | `pass_double` | `transfer`; the last two are not built), and the asking bids `tab`, `tab4`,
  `sab`, `scab`, `cab`, `beta` (each its own switch, all off).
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
3 of the minor invitational. **Not written**: the 2NT that asks which splinter,
the 3C "three cards in your minor, five in the other, four of a major" call and its
3D ask, responder's 2NT slam try after 2H, the passed-hand variant, interference
over 1D (P3).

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

## Open questions

Rick's plan questions 5-13 (docs/precision-plan.md, section 9) are open; the
fields exist so they can be answered by a card setting.

## Sources

Cited above: Neill (SMP), Lambie-Hanson and Slusky, Dubois,
McCallum and Woolsey, BBA corpus (black box), Bridge Bum.
