# KK Relay: notes

Design: rusty-bidding-bot `docs/kk-relay-design.md` (section 8 steps 1-3, Rick's
rulings 2026-12-16 at its end). Source: Karen McCallum and Kit Woolsey, *KK Relay*
(Bridge Winners Press, 2021), Rick's copy. Chapter and printed page only; the
tables, descriptions and hands here are our own.

## What is built (v1, steps 1-3)

| File | Holds |
|---|---|
| `kk-coding.toml` | the coding table: the first response, the second round, the shortness nodes, the balanced node; the exact patterns, with page cites |
| `../../../scripts/gen_kk_relay.py` | table to rules and tests; `--check` fails when the generated files are stale |
| `kk-relay-shape.bid` | generated: the asker's relays (77) and the teller's answers up to the exact pattern, except the end-of-line calls |
| `kk-relay-eol.bid` | generated: the end-of-line calls with the controls (the zoom), the balanced 15+ calls past 3NT, and with `super_positive` the super-positive calls |
| `kk-relay-responses.bid` | hand-written: the 1C responses (1D, 1H, 1S, 1NT, 2C, 2D) |
| `kk-relay.test`, `kk-relay-shape.test` | cases, own hands; the shape file is generated and seeded |

Gating: with `kk_relay` on, `precision_1c`'s responses, opener's rebids after a
positive response and the asking bids carry `!kk` and stand aside (Rick: wholesale,
passed hands included; the book bids a passed hand's positive in the same structure,
Ch. 18 p. 389, so no passed-hand rule of SMP's is kept). Opener's continuations after
1D stay `precision_1c`'s.

### The structure, page by page

- First response and hand types: Ch. 4, pp. 21-27; summary Ch. 10, p. 133. First suit
  by MAFIA (pp. 23-24); three-suiters the one exception (p. 26).
- Balanced 9-11 (2D then the relayed 2H), 12-14 (the same node at once), 15+: Ch. 5,
  pp. 29-39, summary p. 139. The 15+ hand with four or more controls bids 2D; with
  fewer it answers as 12-14 (pp. 39, 168).
- Second round by first suit, two-suiter subtypes (reverser, long, short), three-suiters:
  Ch. 10, pp. 134-138.
- Shortness nodes and the exact patterns (the pivot, the generic patterns, the equal
  step): Ch. 11, pp. 145-149.
- End of the line, the zoom, the super-positive: Ch. 12, pp. 161-174 (summary p. 173-174).

### Decisions (ours; Rick's rulings are in the design note)

- **Generated rules.** Every node is a literal `after` context; the asker's relay is
  one rule per node (the cheapest call after the teller's answer; the generator
  checks it). The design note's "one relay rule per node kind" needs engine state
  (E1); the literal form needs none and is equivalent.
- **Interior answers show the union of the exact patterns beneath them**, so a hand
  is routed to an answer only if some leaf below fits. Patterns the table leaves out
  (eight-card suits, 7-5 and 6-6 two-suiters: the book shows the nearest pattern,
  p. 12) have no rule and fall to the generic fallbacks; recorded gap, rare.
- **Singleton honour** (4-4-4-1 at 3C, p. 134): ace, king or queen; a jack or smaller
  is "small" (3D, 3H, 3S, 3NT by pattern).
- **Jacks** (E3, rule language 10): the engine's honour set holds the jacks, so `has(J,x)`
  is read for a seat and its HCP is exact. The pack names language 10; the KK rules do not
  read a jack yet (the jack scan comes with the relay answer function, E1).
- **Controls** use the engine's `relay.controls` (ace 2, king 1, a king alone in its
  suit not counted, p. 189; engine E2, rule language 10). The general `controls` counts
  a singleton king and stays as it was for every other module. Read from a call, the
  count uses the lengths the same call showed; a suit that may or may not be a singleton
  is read either way (a hand is never excluded by what the lengths leave open).
- **Super-positive** (4 controls and 13+ HCP, or 5+ controls; pp. 165-167) is behind the
  `super_positive` treatment, off (Rick: after the v1 core). Without it a strong
  teller at the end of the line bids like any other with three or more controls.
  The balanced 15+ calls past 3NT (p. 168) are always on: the 2D response is
  ambiguous without them. The ladder is 4C, 4D, 4H, 4S for 4, 5, 6, 7+ controls
  (5, 6, 7+ and the 3NT-shape ladder starting at 4D when the node ends at 4C,
  pp. 170-174); the book says "and so on".
- 3NT as a shape call is not marked artificial (the asker may pass it, p. 173);
  every other call is.
- The 4-4-4-1 semi-solid special sequence (2S, p. 134) is not played.
- 2H as the solid-suit response (Ch. 16) is not played.

### Deviations from the book

- None known in the structure. The control count differs for a singleton king (above).

## Not built yet

The weak relay and the natural slam tries (a direct 4H to 5D while the 4D puppet is open). The placement
after the count and the sign-offs before it are built, see "The placement by the odds" and "Signing off
before the control ask" at the end of these notes.

Interference (design 4.4, Rick: a double ignored, a bid ends the relay) is built, see "Interference"
at the end of these notes.

## E1: the answers after the shape (rbb PR kk-e1, rule language 10)

Built: `kk-relay-answers.bid` (generated: 17 rules `step(n)` on `relay.answer = n`, and the
7-4-1-1 node written out literally, Ch. 13 p. 191), `kk-relay-asker.bid` (the control ask,
the denial ask, the 4NT queen shortcut), `kk-relay-answers.test` (generated, 425 cases) and
`kk-relay-asker.test`. The engine's function is `rbb_engine::relay`; the generator carries its own
Python walk written from the design note (section 10.2), so `bid test` compares two codings.
The generator's cases: every control and denial answer of a seeded sample of exact leaves, run
to the end of each hand's walk, plus the equal-short node.

Not built yet (the placement work of the design's section 6): 3NT to play, the 4D puppet, the
natural slam tries, `{relay.says}` in the descriptions. (E4-E6 below.)
The queen shortcut is a rule at priority 7 that fires whenever its stated conditions hold
(four or more controls shown, an unbalanced teller, answered at 4C-4H, no denial ask yet);
`queen_shortcut=false` turns it off, which the generated answer cases do.
A new term beyond the design: `partner.relay.denial` (a denial ask has been made in this relay),
which the shortcut needs to tell the control answer from a denial answer.

### The six open questions of design 10.9

Each question is settled: 1, 2 and 5 by the book's text (the coordinator read it in place for
the three the counts could not separate), 3 and 4 by the example counts. The engine keeps the
other reading behind a switch (`RBB_RELAY_VARIANT=q1=b,q2=b,q3=b,q4=b,q5=a`, the `[variants]` of `kk-relay.scheme.toml`) for
reproduction. Counts: `kk_examples.py --only ch13,ch14,ch15`, calls with a hand shown that our
call matches, of 678.

| Q | Reading adopted | Basis | Counts adopted / other | 
|---|---|---|---|
| 1 | two singletons: one singleton-king item (a king in either) | text: Ch. 14 p. 254 gives that scan two answers only, no for step 1 and yes for step 2 | 558 / 558 |
| 2 | no control after a 0-2 answer: step 1 like one control | text: Ch. 14 p. 239 makes no provision for zero controls (a hand without control makes a negative response), and the first step after a 0-2 answer shows one control | 558 / 558 |
| 3 | tied shortest suits: the lowest-ranking is left out of the ace-king scan, so the higher doubleton is scanned (p. 229) | example counts | 558 / 549 |
| 4 | a "no" with both ace and king counts both as shown, for every suit (pp. 242-243) | example counts | 558 / 552 |
| 5 | the singleton-king scan is its own ask: the run of yeses ends after the jacks | text: Ch. 14 p. 254 makes it a separate ask after the jack scan is complete | 558 (zoom reading) / 558; after the switch 558 |
| 6 | no distorted shapes in v1 (Rick, 2026-12-16); the function supports them, nothing uses it | ruling | |

True ties left for Rick: none. Question 5 was adopted as the alternative to the design note's
first choice, so the generated cases were regenerated (the generator's Python walk ends an answer
before the singleton-king item) and `bid test` was rerun: 6464 cases pass.

### Checks (E1)

- `kk_examples.py --only ch13,ch14,ch15`, example matches before (rbb main 57a83c1 with this
  pack's base, bottom-review 96b20808) and after: 54 and 89 of 192 (mismatch 87 and 52; the rest
  no hand shown, unseated or invalid and unchanged); our call matches 455 and 558 of the 678 calls
  with a hand; by chapter 13: 24 and 24, 14: 4 and 36, 15: 26 and 29.
- `bid test` over the module's folder: 1095 cases (425 generated answers, 5 hand-made), all pass;
  the Python walk and the engine's agree on every case.
- Identity with `kk_relay` off (`compare --limit 50`, main against the branch): see the rbb PR.

## E4, E5, E6: captaincy, room, the six-card suit skip (rbb PR kk-e456, rule language 10)

- **E4, `sets captain=me`.** Every ask of the asker (control ask, both denial asks, the 4NT queen
  shortcut, and the literal control ask of the equal-short node) says `sets relay=..., captain=me`.
  The asker is the captain from his first relay and the teller, who limits nothing, makes no slam
  move through `may_start_slam` (the pack's slam-entry gate); the system's own overrides (zoom,
  super-positive, balanced 15+) are his own rules and do not read it. Sticky like a limit: a hand
  that had limited earlier keeps it. Gate rule: it changes who may START a slam move, never how a
  call is read; the reading check below. Book basis: the asker's next relay is a command, the
  teller answers (Ch. 13 pp. 189-194, Ch. 17 p. 380 tip 25); the engine text of the design, section 3, E4.
- **E6, `step(1 skip 3N long6)`.** The relay steps over 3NT and over game and above in every suit
  the teller has shown six or more of (Ch. 14 pp. 225-229: 4, 5 or 6 of a long major, 5 or 6 of a
  long minor, 6NT and 7 of anything are sign-offs and not eligible for DCB; Ch. 17 p. 379 tip 23).
  The form is a strain word of the skip list, not a `define`: a skip list is read as part of the
  call, and the level cut with a possible 6-6 teller does not fit one strain, so the smaller change is
  one word in the parser plus one case in the engine. The generator knows the same rule
  (`relay_call`), so the generated denial asks and the teller's answers after them follow it.
- **E5, `relay.room(<call>)` and the `room_check` treatment (off).** The Death Response (Ch. 13
  p. 193, Ch. 14 pp. 226-227, Ch. 17 p. 378): before relaying, the asker asks whether the worst
  answer still lets him stop. With `room_check` the relays carry `kk_room_ok` (for each suit with a
  known eight-card fit, `relay.room` of its game: 4 in a major, 5 in a minor) and the asker signs
  off in the first fit suit without room, major first. Our choices, not the book's: the strain is the
  best fit by suit order, not by length (strain choice is the placement work of section 6), and
  with no known fit nothing is checked. Off by default, so the generated cases and every other
  auction are unchanged; measured by `.test` only (kk-relay-room.test), not yet A/B'd.
  The engine's reading of "room": the answer is the call or a cheaper bid in its strain (pass),
  or the call is above the answer and not the next relay. The 4D puppet adds nothing: while it is
  on the next relay is at most 4C, below every sign-off the puppet reaches.
- **Tests.** `kk-relay-room.test` (E6 with the six-card heart suit and its controls; E5 on and off a
  room); the generated answer cases were regenerated (the asker's denial ask over a long suit skips
  it, the teller's steps count from the ask actually made). No `.test` case for E4 alone: the key
  moves no call by itself here (the sign-off machinery that would meet it is placement); the engine's
  `captain_by_agreement` integration test covers both seats.

### Reading check (E4)

Same positions for every run: 417 auctions (every post-shape case of the pack's tests, with its
expected call), `explain-auction --json` on a card with KK Relay on.
- engine alone: the kk-e1 pack's rules read by the main engine and by this branch: identical
  output (see the PR);
- the key alone: this pack's rules with and without `, captain=me` on the branch's engine:
  identical output, so the key moves no reading (it moves only `we.captain`, which no `shows`
  reads, and the slam-entry gates read it behind `gate_reader`);
- identity with `kk_relay` off: `compare --limit 50 --json` of main and this branch, byte-identical.
The `relay.room` term is unknown to a reader (no hand), so a rule that carries it stays possible
whatever the room: a gate cannot change how the asker's call is read.

## The slam stop (bug fix, 2026-12-17; treatment `slam_stop`, on)

Superseded 2026-12-18 by "The placement by the odds" at the end: the keycard conditions, the
placing rules and the three `tuning.slam.kk_relay` values described here are gone. Kept for the report,
the diagnosis and the measurements.

Rick's report: Practice-Bidding-Scenarios Strong_Club_&_8+_Resp board 1 (v0.28.0, rules 48).
South (asker) K5.KQ.A98.AQJT95, North 2=3=7=1 with the heart ace and the diamond king. After
North's 4H (three controls) South knows one ace is missing (with his kings, North's three
controls can only be an ace and the diamond king), yet the denial asks ran 4S, 5S, 6C, 6S, 7C
and South passed 7D, one off. BBA bid 6D; par 6NT.

Diagnosis, the three findings:

1. **No stop on the asker.** The denial ask (`kk-relay-asker.bid`) had no condition but "some
   item is still open": no keycard check, no level ceiling. With E6 the relay steps over game
   and slam in the teller's six-card suit, so after an answer at the five or six level the next
   step lies above six of that suit, and any answer to it puts the side in a grand.
2. **The foreign Pass of 7D** came from `rules/notrump/minor-transfers.bid` ("clubs, play
   here", `when answered relay`). Its relay to 3C set the pending ask kind `relay`, the same kind
   the engine gives the KK asks (`sets relay=`), so in every KK auction after an answer its rule
   was live (the same collision `modified-jacoby-2nt` met and fixed by renaming its kind
   `mj_relay`). Fix: the minor-transfer relay's kind is now `mt_relay`. No engine change: the
   engine's explanation reads any kind containing "relay" as a relay, so the text is unchanged.
3. **"aces 0|1" after 4H** is the public reading, and it is right for a reader who does not see
   South's hand: three controls are an ace and a king or three kings (the spade, heart and
   diamond kings are all possible publicly; the singleton club king is not counted). The asker's
   own view is exact: with his cards `we.keycards(N)` is 3 after 4H (checked with a probe rule).
   The step reading is precise enough; nothing to change.

The fix (`kk-relay-asker.bid`, our design; the book's principle is the Death Response, Ch. 13
p. 193 and Ch. 14 pp. 226-227, here applied at the six level):

**Rick's rulings, 2026-12-17** (on the first version of this fix):
1. Frame it as when to CONTINUE relaying, not when to stop, built from primitives: is seven still
   possible, is six; can we ask again and still stop where we want. The relay goes on until
   seven is no longer an option but six may be, and then goes that far. With a suit found
   missing its ace (no void) it may go on while 6NT might beat six of the suit.
2. Equal fits: keep the major (it scores higher, and the second suit still has to win tricks).
3. The open-keycards threshold is a tuning value.
The 6NT question and the grand floor were left to the measurement (par decides).

The composed conditions (defines in `kk-relay-asker.bid`; no engine change):

- A trump is a longest known fit of eight or more (equal fits: the major first, by priority).
- **Grand possible** (`kk_grand_possible(x)`): no ace known missing (`we.keycards(N).max = 4`),
  all five keycards not ruled out (`we.keycards(x).max = 5`), the trump queen not known absent,
  and, with `tuning.slam.kk_relay.grand_floor` above 0, `we.grand(x)` at least that floor.
- **Room to ask again**: `relay.room(6x)`, the Death Response at the six level.
- **Continue for the grand** (`kk_grand_go`): grand possible, and room, or every keycard and the
  queen known ours (seven is then the target).
- **Continue for 6NT** (`kk_nt_go`, behind `tuning.slam.kk_relay.nt_over_suit`): exactly one ace
  missing, no void, six still possible, 33 HCP between us not ruled out, and room for six. The
  final choice (`kk_nt_better`) is a proxy: 6NT when the suit missing its ace is the only suit
  without a known ace or king of ours, and 33 HCP between us.
- Otherwise the relay stops (`kk_place_six`) and the asker places the contract.
- Otherwise the asker places six of the trump (one keycard missing), passes an answer that is
  itself six of the trump, signs off in game with two keycards missing, and once past six with
  the keys bids the grand at once (or 7NT over an answer above it; 6NT when past six without the
  keys). With the keycards still open (the control count leaves aces and kings mixed) he bids
  six when `we.slam(x)` reaches `tuning.slam.kk_relay.open_keycards_slam_min` (50), else game. Every placing call is a sign-off
  (`sets ask=signoff`), which ends the relay. A last-resort six (or 6NT) at priority 1 makes sure
  that once the stop ends the relay the asker places the contract himself.
- "Known" means known: the trump queen counts for the grand only when the scan has shown it
  (`!(maybe !partner.has(Q,x))`); an unknown queen left both the ask and the placements
  undecided in a first draft, and the asker passed an artificial answer by `base.bid`.
- A placing call that is itself the next relay step would be read as the relay, so each carries
  a guard: it is a game or slam in the teller's six-card suit (stepped over), or some call the
  relay does not step over lies between partner's last bid and it. With the stop on, every
  generated teller case still passes (212 of 212), so the guard keeps the readings.
- With no fit of eight the strain is notrump for the stop (the strain choice proper is the
  placement work of the design's section 6): the relay goes on while 6NT has room or with every
  ace and king ours; otherwise 6NT (with three aces, or 33 HCP between us when the aces are still
  open), and with two aces missing 3NT or 5NT where that is not the relay (4NT stays the queen
  shortcut's). The end of the walk with nothing missing still falls to the generic placement, as
  before.
- `slam_stop=false` restores the old relay. The generated answer cases run with it off: their
  asker's hand is fixed and not dealt with the teller's, so his keycard view is not a real one.

Checks (2026-12-17; rbb v0.28.0 release build, the same binary for every arm; base = pack
main f21b77c6; "v1" = this branch's first version, 30b0503c). Two sets, N/S on
Standard-Modern-Precision-KK, E/W on Standard-Modern-Precision, `bid-pbn --par`, DD scores,
IMPs to N/S on the boards whose contract changed, halves even/odd:

- **slam zone**: 4,000 deals from `rbb select --from pavlicek:1M@3 --rotate`, North 16+ HCP, South
  9+, 28+ together (1,717 reach a KK rule): the representative sample;
- **grand set**: `.rbb-cache/kk-relay/grand-set/grand-set.pbn`, 8,987 boards where N/S make
  thirteen tricks (design 7.4): conditional on the grand, so it can only show what a stop costs.

| Arm (against the shipped arm's neighbours) | slam zone | grand set |
|---|---|---|
| v1 against main | +13,143 (+6,548 / +6,595) | +36,697 (+19,264 / +17,433) |
| continue framing, no floor, 6NT off, against main | +13,592 (+6,768 / +6,824) | +36,469 (+19,152 / +17,317) |
| 6NT proxy on, against off | -15 (-18 / +3) | +2 (+2 / 0) |
| relay on while six is open (`kk_six_go`), against off | -348 (-140 / -208) | +1,288 (+673 / +615) |
| grand floor 20, against no floor | +182 (+120 / +62) | -2,889 (-1,530 / -1,359) |
| grand floor 40, against no floor | +196 (+78 / +118) | -11,587 (-6,024 / -5,563) |
| **shipped** (floor 20, 6NT off, no `kk_six_go`) against main | **+13,765 (+6,877 / +6,888)** | **+34,744 (+18,229 / +16,515)** |
| shipped against v1 | +595 (+297 / +298) | -4,018 (-2,115 / -1,903) |

Decisions, by the measurement (par decides): the 6NT proxy does not win on either set, so it ships
off (`tuning.slam.kk_relay.nt_over_suit = false`) and the relay does not go on for it. Relaying on
while six is open and the grand floor split the two sets; the slam zone is the unbiased sample of
the auctions KK meets, so it decides: no `kk_six_go`, floor 20 (20 and 40 tie on the slam zone,
20 costs far less on the grand set). Shipped, slam zone: grands bid and failed 1,213 to 88, made
258 to 226; small slams made 513 to 1,159, failed 394 to 642. Grand set: grands made 4,268 to
3,364, failed 3,701 to 226; small slams made 647 to 5,055.

Book examples (`kk_examples.py --only ch13,ch14,ch15`): main and v1 92 of 192, 565 of the 678 calls
with a hand; shipped 90 of 192, 562 calls (by chapter 13: 24, 14: 37, 15: 29). The asker now places six at once with an ace missing where
the book's relayer goes on (the strain choice that would use the extra asks is not built), so a
few book calls move.

**Rick's rulings, 2026-12-17** (on the measured version, after the decisions above): all three
accepted. The 6NT proxy stays off (`nt_over_suit = false`); `grand_floor = 20` (fewer grands
bid and made on the grand set is the accepted cost; 0 restores them as a tuning change); and the
book-example drop (92 to 90 of 192, 565 to 562 calls) is accepted until the strain choice is built.

- **`bid test`**, the whole pack: 6,493 cases, all pass; the generated teller cases rerun with the
  stop on: 212 of 212.
- **Tripwire**, `compare --limit 50` over every scenario (17,205 boards), main against the
  shipped branch: no auction and no contract changes; only the rule line numbers of minor-transfers
  moved (the comment above its relay).
- `bid check`, `check.py`, `desc_lint.py`, `gen_kk_relay.py --check` clean; the conv-priority
  sweep `--check` against the baseline passes.

## The answer is already our game (bug fix, 2026-12-18)

Superseded the same day by "The placement by the odds": the pass is now `we.place(P)`.

Rick's report (Practice-Bidding-Scenarios SCS_1C_any_8plus_Resp, board 7): partner's 4H, three
controls, was game in our trump; the asker wanted no slam and bid 5H, one off. The sign-off list
held bids only. Now the asker passes an answer that is game (or five) in our trump when two
keycards are missing or slam is not the better bet; with no fit and two aces missing he passes
an answer of 3NT, 4NT or 5NT (he used to bid 5NT).

Measured on 2,000 boards of four SCS_1C scenarios (Standard-Modern-Precision-KK against
21GF-DEFAULT, rbb v0.30.0, before against after, double dummy): the asker's rules bid on 873,
12 auctions change, 7 gain (+80 IMPs in all), 5 are level, none lose.

Still open: a game that is itself the next relay cannot be a sign-off (spades trump after a 4H
answer: 4S asks, so he signs off in 5S). That is the placement work of the design's section 6.

## Interference: doubles ignored, 1C doubled and 1C (1D) (2026-12-18)

Rick's rulings (design 4.4 and ruling 4): a double by the opponents is ignored at every stage of
the relay, a bid of theirs ends it. The relay used to survive only a double of the control ask:
`they.bid` also counts a double, and the generated contexts spelled the opponents' calls as passes,
so a doubled response, relay or shape answer fell to the natural rules, a doubled last shape answer
got a natural 4C, and a doubled control answer was passed out (4H doubled, found 2026-12-18).

| Position | Before | Now |
|---|---|---|
| shape response, relay or answer doubled | a natural call | the relay goes on |
| last shape answer doubled | natural | the control ask |
| control ask doubled | right | right |
| control answer doubled | passed (4H doubled) | the asker places the contract, as undoubled |
| denial asks and answers, placing calls | not covered | as undoubled |
| a sign-off doubled | the asker bid again (first version of this change) | pass, both seats |
| they bid | natural | natural (a bid ends the relay; unchanged) |
| 1C doubled, 1C (1D) | SMP's responses | KK's 1H, 1S, 1NT, 2C, 2D; SMP's pass, redouble, double and 1D |

How: every generated context (shape, answers, end of the line) is written with `(*)` for the
opponents' calls and `when kk_quiet` (kk-relay-asker.bid): no bid of theirs, or only their 1D overcall
of the 1C. `kk_quiet` replaces `!they.bid` in the asker's rules. `they.level` is the level of their
last bid, a double does not move it. The rule files carry no other change; no engine change.

Over their double and their 1D overcall of the 1C the responses 1H and up are the same calls with the
same meanings (the book gives them at p. 610; the rest of the tree is the uncontested one, every call
being above 1D). Pass, the redouble and the double (over 1D) stay SMP's, and so does SMP's 1D over a
double (eight HCP and five diamonds: KK's 2C needs nine, the negative 1D is not played over a double).
`precision-1c-interference.bid` gives up its positives and jump shifts at those two positions while
`kk_relay` is on (the two `when !kk` groups); over their other overcalls and over notrump it is
unchanged. Redouble by either side during the relay stays undefined (our reading: not a bid, so also ignored,
but no case covers it). Our wording; the book's page is 610 for the opening only.

A placed contract that is doubled is not placed again (review of the first version of this change,
SCS_1C_55_Resp board 66: the asker signed off in 5D, it was doubled, and he bid 6D when the turn came
round to him in the passout seat). The relay is over once the contract is placed, for both sides: the
asker's rules read `kk_asking` (`kk_quiet`, and partner's last call is a bid, never the pass of a
sign-off that has been doubled), and the teller has no relay or answer rule for a sign-off (it sets
`ask=signoff`), so he passes. Checked on all 67 placing calls found in the asker's own tests (3NT up
to seven, both branches: no fit and a fit, 6NT, grands): the asker in the passout seat after
`X P P` passes, and the teller over the double passes with two different hands; the cases are in
kk-relay-interference.test. A bid of theirs over the relay ends it, as before; the penalty double of
their 4S (partner's control answer 4H, their 4S) is made by the generic rules and is a test case.

## Shapes the tree does not cover (found 2026-12-18, not fixed here)

SCS_1C_55_Resp board 66: the responder is 5=7=1=0 and the answers read as 6-4-2-1 (low shortness), so the
asker thought he had six diamonds. Enumeration: all 560 shapes, each with a positive hand at 10, 13 and 17
HCP (1,660 hands; the opener a fixed strong hand, the opponents passing), bid with `bid-pbn` on
Standard-Modern-Precision-KK, then the final shape answer read with `explain-auction` and compared with the real
shape. 288 shapes read right; **272 read wrong, 0.61% of hands by their natural frequency** (about one
in 160). They are exactly the shapes the table `kk-coding.toml` has no leaf for:

| Family (orderings) | share of hands | read as |
|---|---|---|
| a suit of eight or more cards: 8-2-2-1, 8-3-1-1, 8-3-2-0, 8-4-1-0, 9-x-x-x, ... (224 orderings) | 0.43% | the last leaf of the one-suiter node (six, with doubletons in the two lowest side suits, 6-3-2-2) after the reserved 4C, then 7NT as super-positive |
| 7-5-1-0 (24) | 0.10% | the same one-suiter leaf, or a two-suiter's |
| 6-6-1-0 (12) | 0.07% | low shortness 5-4-3-1 |
| 7-6-0-0 (12) | 0.005% | the one-suiter leaf |

The answers fire although the hand does not match the call's `shows`: the engine picks the closest rule when
none matches, and the teller never passes in a relay. Not a generator slip: the book's table has nothing for
these shapes and the table is the generator's input. Fixes are a table change (an "other" answer after which
the teller just says so, or the exact shapes) and need Rick's choice; reported, not changed here. 7-6-0-0 and
the eight-card suits are about 4 hands in 1,000, and 7-5-1-0 and 6-6-1-0 are ordinary hands (0.17% together).

## 7-4-1-1: the control ask (2026-12-18)

After the teller's reserved 4C (p. 191) the pattern is exact and no control count has been given, but the
asker had no control ask: the generic keycard ask in hearts (4NT) took it. The generator now writes
the ask, the next step 4D, after that 4C (`kk-relay-answers.bid`); the generic answers (`relay.answer`) follow:
AJ54.KQJ7653.2.4 answers 4S, three controls. Cases in kk-relay-asker.test. The 5-4-2-2 hand's
answers there are unchanged.

## Mulberry off by default

The `mulberry` treatment (4C after the shape as a puppet to 4D, then a keycard ask by length,
pp. 196-198) is read by no rule: the default was on while it did nothing, so a card claimed a
convention it did not play. Now off by default; nothing reads it, so no auction changes. The stock cards name
only `bidding_conventions/kk_relay: play`, so they follow the default and Mulberry shows off.

Measured (Standard-Modern-Precision-KK against 21GF-DEFAULT, rbb v0.30.0, the four SCS_1C files,
2,000 boards, before = origin/main, after = this branch): see the pull request; auctions without a
double or their 1D overcall are identical, every difference is explained by a double, a 1D overcall
or a 7-4-1-1 (the generic keycard ask became the control ask).

## Open questions for Rick

0. (E1) None: all six questions of design 10.9 are settled (table above).

1. The jack as a singleton honour in the 4-4-4-1 (3C): we say ace, king, queen only.
2. The cap of the super-positive ladder: we stop at 7 controls (4S, or 4S from 4D when
   the 3NT shape is the one past 4C).
3. A hand with a singleton king: keep `controls` as is until E2, or exclude the king
   now with an explicit definition?
4. (Slam stop) Settled by Rick's rulings of 2026-12-17 above (the continue framing, the major
   with equal fits, the tuning value) and by the measurement (6NT question, grand floor), which
   Rick accepted the same day.
5. (Slam stop) A real 6NT-versus-six-of-the-suit trick comparison would replace the proxy; it
   needs an engine primitive (a separate design). Done: `we.place` compares every strain.

## Sources

- McCallum and Woolsey, *KK Relay* (Bridge Winners Press, 2021): Introduction p. vi;
  Ch. 4 pp. 21-27; Ch. 5 pp. 29-39; Ch. 10 pp. 133-141; Ch. 11 pp. 145-149; Ch. 12
  pp. 161-174; Ch. 18 p. 389. Our wording throughout.
- Rick's rulings, 2026-12-16 (generated rules; wholesale responses, passed hands included;
  v1 scope; super-positive after the core): rusty-bidding-bot PR #211.
- Cases: our own hands (hand-made for the responses, dealt and seeded by the generator
  for the shape tree).
- Interference, 7-4-1-1 control ask: Rick's rulings in design 4.4 and the plan of 2026-12-18 (kk-finish-plan);
  Ch. 4-5 p. 610 for the responses over 1C doubled and 1C (1D) (our wording), Ch. 13 p. 191 for 7-4-1-1.
- E4-E6: Ch. 13 pp. 189-194, Ch. 14 pp. 225-229, Ch. 17 pp. 378-380 (our wording, no quotation).
- E1: Ch. 13 pp. 189-192, Ch. 14 pp. 225-255 (the walk, our wording), Ch. 15 pp. 313-317 (the
  queen shortcut); the open readings and their page citations as in the design note section 10;
  example counts from the private cache, counts only.
- Answer scheme and texts: Rick's ticket 2026-12-18/02 and rulings of the same day; the walk
  and the control counts are the E1 sources above (Ch. 13 pp. 189-192, Ch. 14 pp. 225-255, our
  wording); the texts are ours.
- The placement: Rick's rulings of 2026-12-17 and 2026-12-18 (the rule above, equal fits to the
  major, answers to asks as data); the order, the fit of eight and the rest are ours, by the
  measurements above. Ch. 13 p. 193 and Ch. 14 pp. 226-227 for the principle.
- Slam stop: Rick's bug report 2026-12-17 (the board above, from the public Practice-Bidding-Scenarios
  corpus); Ch. 13 p. 193 and Ch. 14 pp. 226-227 (the Death Response), Ch. 17 p. 379 (the teller passes the asker's placing calls); the ceiling at six of
  the trump and the keycard checks are ours. Cases: our own hands, and the report's board.

## The answer scheme as data, and the answer texts (rule language 11, Rick 2026-12-18)

Ticket 2026-12-18/02: an answer's alert said "answer to the relay ask, step n" and not what the
step shows. Rick's rulings: the text comes from the rule, not the engine; the engine may offer a
common helper that formats what has been made known; refactor now, before anyone uses it.

The answer scheme (what the teller's steps mean: the control counts, the denial walk over the
holdings, the stage and ask cursors, the caps, the stepover) was in the engine's relay.rs. It is
now this convention's data, `kk-relay.scheme.toml` (schema 1), bound to the module by its
`convention` header; the engine walks any scheme (`rbb_engine::relay`). The engine names nothing
of KK. The five open readings of design section 10.9 are its `[variants]`, selected by
`RBB_RELAY_VARIANT` (was `RBB_KK_VARIANT`): q1..q5 as in the table above.

The texts: `kk-relay-answers.bid` (generated by `scripts/gen_kk_relay.py`) words each answer with
`{known(relay.controls)}` (the controls the answer made known, as the reader's count: "0-2
controls", "3 controls") and `{known(honours)}` (what the denial answer made known of the
holdings asked: the facts every holding the answer allows agrees on, for instance a suit's ace or
king, or "no queen"). `known()` is the engine's helper, filled after the call from what the
call made known (docs/CONTRACT.md, "Explanations: known()"); the rule only says where.
Checks: the control answers' `~ "..."` meaning checks are generated into
`kk-relay-answers.test`; the denial answers' are hand-written in `kk-relay-texts.test`.
Equivalence: the scheme walker equals the old built-in one on every pattern, stage, floor, ask,
cap and holding (rbb PR relay-scheme).


Open: the denial texts say what the answer made known, not which holding was asked; a text that
names the suit asked would need the ask's item as a term. Not needed for the ticket.

## The placement by the odds (rule language 12, Rick 2026-12-18)

Rick's rule: keep relaying until the right strain and level are known, but never go past the most
likely contract in search of a less likely one (not past an 80% 3NT for a 20% 6H); equal fits go to
the major. Once the count is settled the asker relays while `we.worth_ask(denial)` says the next question is worth
more than the best contract he can place now, and otherwise bids the contract `we.place` names
(rusty-bidding-bot #236, docs/kk-relay-finish.md sections 8 and 9). What each answer shows comes from
`kk-relay.scheme.toml`; the rules name no answer.

The order (`kk-relay-asker.bid`): the grand when its keys are known ours and the answer is past six
(9), the 4NT queen shortcut (7), the asks (6), the contracts (5, then 4), a last resort (3-2).
The odds are hidden from partner, so he reads a call by the highest rule that may have made it.
With the contracts above the asks he passed relay asks as if they were contracts.

Decisions (ours, by measurement; they can be taken back one by one):

- **Six and seven of a suit need a known fit of eight.** On a fit of seven the count of tricks is
  too hopeful: of 11 grands and 66 small slams placed on seven trumps in the first 2,500 boards, 3 and
  32 made. With the condition the asker takes the best of the rest (mostly 6NT): +272 IMPs (halves
  +130 / +142) on 5,500 further boards for the six level. 3-Suit board 389, the 4-3 grand
  of the trial, is now 6NT, made.
- **Seven waits while a question is still worth more.** It ranks above the asks only when the
  answer is past six of that suit.
- **No question at the seven level.** Above 6S every answer leaves us in seven, so a bid of seven is
  always a contract.
- **The queen shortcut is asked when it is worth it** (`we.worth_ask(queens, 4N)`). Where it is
  available 4NT is never a contract, now or after the next answer.
- **The control ask is still unconditional** (changed 2026-12-19, next section). A version with sign-offs before the count measured
  -65 IMPs (SE 196, halves +77 / -142) on the same 5,500 boards, so nothing is lost by leaving it for
  its own step. `room_check` (off) keeps its check before the count; after it, the odds replace it.
- **The last resort** is for answers no hand fits (one of us has misbid): nothing can be weighed, so
  the answer is passed when it is our game, else the cheapest game is bid.
- **`slam_stop=false`** still restores the unconditional relay; the generated teller cases use it.
- **Retired tuning values:** `tuning.slam.kk_relay.open_keycards_slam_min`, `nt_over_suit` and
  `grand_floor`. New: `tuning.slam.place.tie` (30) and `tuning.slam.place.ask_margin` (0).
- **`tuning.slam.place.ask_depth`** (3) and **`ask_depth_level`** (6; Rick, 2026-12-20): how many questions ahead an
  ask is valued, and the lowest level of the best contract now at which it looks further than one. The relay looks
  three ahead only when it has a slam already: there it finds more grands. 17,000 fresh boards on the corrected trick
  count, against one ahead: +1,857 IMPs (SE 249); matchpoints +188 boards net (SE 25). Below slam the deeper look
  only added asks and odd contracts (rusty-bidding-bot docs/kk-relay-finish.md 10.3). Needs engine v0.32.0; older
  ones look one ahead (v0.31.3 and before ignore both keys).

Measured 2026-12-18 (rbb main 177f4d2, language 12; N/S Standard-Modern-Precision-KK, E/W
21GF-DEFAULT, scoring IMP, double dummy, IMPs to N/S against pack main 7fd0c9f):

| Boards | IMPs (SE) | halves | better / worse | failing contracts |
|---|---|---|---|---|
| 2,000, four SCS_1C scenarios (tuned on) | +1,447 (207) | +647 / +800 | 276 / 104 | 305 to 203 |
| 500, SCS16_1C_any_8plus (tuned on) | +595 (131) | +171 / +424 | 110 / 40 | 122 to 68 |
| 1,500, the other SCS16_1C scenarios | +1,637 (210) | +785 / +852 | 290 / 98 | 294 to 198 |
| 4,000 dealt, North 16+, South 9+ | +6,363 (402) | +3,247 / +3,116 | 1,133 / 394 | 1,244 to 712 |
| 2,000 dealt, bid once with the final rules | +3,021 (286) | +1,685 / +1,336 | 568 / 209 | 645 to 378 |

The last row is the clean one: the choice of the six-level condition was confirmed on the two rows
above it. On it and the 1,500: grands made 157 to 179, failed 86 to 69; small slams made 801 to 734,
failed 679 to 302. Partner passed none of 8,265 relay asks (10,000 boards), and no generic rule
bid for the asker.

What it costs (the same two sets): 114 made slams now stop in a making game (-1,330), 49 games became failing
slams (-555), 22 made small slams became failing grands (-342). The gain is 351 failing slams that
stop in a making game (+4,216).

Open:

- **Odd contracts.** 4NT, 5NT or five of a major is the final contract on 159 boards of the last set (was 53): the asker
  learns too late that slam is off. Sign-offs before the count cut it by more than half at no gain in IMPs.
- The count of tricks is still too hopeful on a fit of seven; that is the engine's, not a rule's.

## Signing off before the control ask, and the teller's overrides (2026-12-19)

Once the shape is known and before any count, the asker asks for controls only when the ask is
worth its price (`we.worth_ask(controls, ...)`). Otherwise he signs off in the best game
(Ch. 13, p. 189): 3NT, a pass of partner's 3NT, or the 4D puppet, which partner turns into 4H for him to
pass or to correct to 4S, 5C or 5D. When partner's last call is above 3NT there is no puppet and a game
is to play. The teller bids on over 3NT and over the puppet with a hand too strong to be signed off
on, showing his count at once, four controls on the first step (pp. 200-205). From
there the asker's rules after the count take over.

Who overrides: a balanced hand (4-4-3-2, 4-3-3-3) with 15 HCP and four controls; any other with five controls, or four
and 13 HCP. These are the hands the end of the line already calls too strong for 3NT; the
generator writes both from one definition (`SUPER_BAL`, `SUPER_UNBAL`).

Reading: the sign-offs set `ask=kk_stop` and `ask=kk_puppet`, not `relay`, so the teller's ask answers
cannot apply to them, and a step is never a sign-off. 4D over 4C is still the control ask.
After the puppet 4S is to play although it is the next step.

Decisions (ours):

- **A slam is never placed before the count.** Where six is the best contract now, the asker asks. An
  earlier version placed six at once and lost 441 IMPs on the 499 boards where it did: the ask costs little there,
  and may find seven.
- **4NT, 5NT and five of a major are not contracts before the count**, nor endings that make the ask worth
  while (`!4N, !5N, !5S, !5H` in the terms). Counting them in the ask's value left 246 of
  them on the tuning boards instead of 216, for the same IMPs (30 apart, SE 54).
- **The override is kept over the puppet by unbalanced hands too**, which the book leaves to judgement.
- **No override after the count**, over a game at 4S or above, or after the puppet is completed
  (Ch. 14, pp. 225-228).
- Doubles change nothing: 3NT doubled is passed or overridden as before, the puppet doubled is completed. A bid of
  theirs ends the relay.
- **The major after the puppet is chosen by the fit**: 4S with a known spade fit of eight no shorter than the
  heart fit. `we.place(4S)` cannot say it, because the engine always takes the next relay step (4S over 4H) as an ask.

Measured 2026-12-19 (as above, against the placement alone):

| Boards | IMPs (SE) | halves | better / worse | failing | 4NT, 5NT, 5M final |
|---|---|---|---|---|---|
| 6,500 of the last section (tuned on) | +978 (135) | +556 / +422 | 160 / 48 | 983 to 892 | 420 to 216 |
| 2,000 dealt, untouched by the tuning | +512 (86) | +250 / +262 | 70 / 17 | 378 to 332 | 159 to 77 |
| 2,000 dealt, new | +360 (82) | +211 / +149 | 57 / 14 | 327 to 296 | 174 to 92 |

On the last two rows 12 tricks were there in a contract below slam on 354 boards (350 before); ten made small slams became
games, six games became made slams. Grands are unchanged. The teller overrode 67 of 541 sign-offs.
Taking the overrides out of an earlier version cost 295 IMPs on the 6,500. Partner passed none of 3,146 asks.

Open: after a bid of theirs over a sign-off nothing in the pack describes the teller's maximum, so he passes
and the asker acts. The remaining odd contracts mostly follow an ask that was worth making.

## The reading check and the foreign-partner check (step 7 of the finish plan, 2026-12-19)

**Does partner read each call as it was meant?** `rbb bid-pbn --json --check-readings` compares, call by call,
the rule that chose a call with the rule partner reads it by, and the caller's hand with what the reading
allows. 4,000 deals at IMPs and again at matchpoints: 6,132 relay auctions, about 65,000
calls of ours. All placements, 3NT sign-offs, puppets, corrections after the puppet and overrides were read as
meant. Four things were not, or should not have happened, and are fixed:

| Found | How often | Fix |
|---|---|---|
| The denial ask over 4H from a teller with six spades is 4NT (the step goes over 4S), read as the queen shortcut: he showed queens | 6 of the 8,000 boards | the shortcut is off there (`kk_shortcut_now`) |
| 6NT to play over 6H (teller with six spades) read as a denial ask: he bid seven. Over 6S, 6NT was an ask by rule, and every answer to it is at the seven level | 1 board misread; 7 auctions change with both fixes | 6NT is never an ask (`kk_go`) |
| Teller a passed hand (9-10 HCP): his range can leave one exact shape before the tree is done, and the next shape relay was read as the control ask | 24 of 4,000 boards with the responder dealer | a shape relay outranks the control ask (priority 7) |
| No relay at all: partner's lengths were exact from natural bidding (1C - 1D, or a 1D, 1H or 2C opening) and the asker's rules took over. He answered a quantitative 4NT or Exclusion with a "control ask", and "puppeted" with 4D after 1C - 1D | 2 of 2,145 void deals at each scoring; 3 of 3,200 SCS boards | `kk_running`: a positive response, and the opener is not the limited hand. The shape relays now say `sets captain=me` |

Against the rules before, same deals: at IMPs 7 auctions change, +28 (3 boards better, 0 worse); at matchpoints
7, two better and two worse; void deals 6 at each scoring, one better and one worse. The fixes are for meaning, not score.

**A partner who is not Rusty.** With KK off, nothing changed: BBA's auctions, 20 boards a scenario, 6,885 boards and
66,218 calls, read the same by the rules before the placement and after it. With KK on for North-South over
BBA's SCS 1C auctions (3,200 boards, 35,616 calls; BBA does not play KK, so this is a partner who leaves the
system), 17 calls lost their reading and 48 gained one. 14 of the 17 follow one change of meaning:

- **Once the count is shown, the asker's 4NT is to play** unless it is the step or the queen shortcut. Before, the
  generic keycard ask had it, and the teller answered keycards. It is the definition of the placements: every call
  of the asker that is not an ask is a contract. A partner who means it as keycard will be passed.

The others: one 4D that was read as a KK answer after a 2C opening (the last row of the table), 5NT over a 3NT
sign-off, and 6C over 5C to play.
Our own call changed on 122 of BBA's positions: placements, sign-offs and overrides, or the leaks above.

**A KK partner who decides by other rules**: the 4,583 relay auctions of our own rules before the placement
(52,309 calls), read by today's rules. 93 asks are read as something else, and 78 answers to them have no reading:

- 67 times 6NT over 6S or 6H. It was the next denial ask and is now to play, so a partner who relays on with 6NT
  is passed there. Ours, not from the book: every answer is at the seven level, so the ask cannot stop in six, and
  by our own odds it was worth asking on 1 of the 8,000 boards above.
- 15 times the old 4NT shortcut over 4H, the fault in the first row of the table.
- 11 times a relay at the seven level, which has been a contract since the placement.

Not fixed, all known or outside KK:

- **Shapes the tree does not cover** (above): 19 deals of the 4,000, all the remaining misreads in relays
  but two openers with a nine-card suit (read as at most eight). The
  19 end 10.5 IMPs a board below par, the other relay auctions 4.5. Still Rick's choice.
- After 1C - 1H and interference opener's jump to 4S (15 HCP or more, six spades) is read as merely competing: 18 boards. The
  rules are `rules/base/base.bid` and `rules/competitive/total-tricks.bid`, not KK.
- A `.bbsa` cannot hold `kk_relay`: a corpus check on such a file plays plain Precision and passes. Use the JSON card.

## The placement and fitted six-suits (2026-12-23)

Gap 4 of precision-gaps.md: `we.place` weighs the seven-card suit slams the 6x rules forbid, and the second group (priority 4) then excluded every six of a suit, fitted ones too, so 6NT won over a fitted 6D. The group now stands aside for a six of a suit with a known fit of eight that is the best contract once only the other sixes are out (`kk_six_wins`, `kk_six_wins_sc` for the queen-shortcut variant), and carries its own 6x rules. Where no suit has eight cards (boards 2417, 9354, 8174: every fit seven) 6NT is still what the counter prices best of the rest; that is the optimism of gap 5 and is left to the relay judgment work. Board 5943 bids 6D on engine main already (case in kk-relay-asker.test). Sources: Rick 2026-12-23 (approved scope); the rest as above.

## The 0-8 negative and SMP's follow-ups (2026-12-24)

The negative 1D reaches 8 HCP here; the follow-ups after 1C-1D are SMP's
(precision-1c-after-1d.bid), which stopped at 7, so a KK responder with 8 had
no call over opener's 1M or 2m and passed a forcing bid. Those ranges now have
no top of their own (the negative caps them). Cases in kk-relay.test. Source:
the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`).

