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

## Blocked on the engine (design note section 3)

The asker's moves after the exact pattern need engine work and are not built:

- the control ask, its answers, the denial cue bids and scans: E1 (the relay answer
  function and state), E2 (`relay.controls`), E3 (jacks in the honour set, now ahead of E1);
- the 4D puppet, the natural tries and Mulberry (v1.1): E1, E5 (`relay.room`);
- placement at the end of the relay with today's slam terms: E4 (`sets captain=me`);
- the 6+ suit skip of the DCB relay: E6.

Until then the asker's calls after the exact pattern come from the generic fallbacks
(`precision_1c`'s natural game-force rules at priority -20, the slam machinery); that
is not KK and is measured in the evaluation as the off-by-default baseline.

Interference (design 4.4, Rick: a double ignored, a bid ends the relay) is not built:
every rule here is for an uncontested auction; the relay's contexts do not match once
an opponent bids, so the generic competitive rules take over, which is the ruling's
"bidding turns natural" for the bid, and a double is not yet ignored.

## E1: the answers after the shape (rbb PR kk-e1, rule language 10)

Built: `kk-relay-answers.bid` (generated: 17 rules `step(n)` on `relay.answer = n`, and the
7-4-1-1 node written out literally, Ch. 13 p. 191), `kk-relay-asker.bid` (the control ask,
the denial ask, the 4NT queen shortcut), `kk-relay-answers.test` (generated, 423 cases) and
`kk-relay-asker.test`. The engine's function is `rbb_engine::relay`; the generator carries its own
Python walk written from the design note (section 10.2), so `bid test` compares two codings.
The generator's cases: every control and denial answer of a seeded sample of exact leaves, run
to the end of each hand's walk, plus the equal-short node.

Not built yet (stays with E5/E6 and the placement work of the design's section 6): 3NT to play,
the room check of the worst answer (`relay.room`), the skip over a teller's six-card suit at game
(`skip long6`: the denial ask is a plain `step(1)` for now, and the generated cases keep to calls
that skip nothing), the 4D puppet, the natural slam tries, `{relay.says}` in the descriptions.
The queen shortcut is a rule at priority 7 that fires whenever its stated conditions hold
(four or more controls shown, an unbalanced teller, answered at 4C-4H, no denial ask yet);
`queen_shortcut=false` turns it off, which the generated answer cases do.
A new term beyond the design: `partner.relay.denial` (a denial ask has been made in this relay),
which the shortcut needs to tell the control answer from a denial answer.

### The six open questions of design 10.9

The book is Rick's private copy and this run read only the design note's page citations of it, not
the book itself; for each question the engine keeps both readings behind a switch
(`RBB_KK_VARIANT=q1=b,...`, `relay::Variant`), and `kk_examples.py --only ch13,ch14,ch15` ran
on the engine with each switched (calls the book shows a hand for, our call matches, of 678):

| Q | Reading adopted (a) | Alternative (b) | Matches (a) / (b) | Result |
|---|---|---|---|---|
| 1 | two singletons: one singleton-king item (a king in either), p. 239 and p. 254 say nothing of two | one item a singleton, higher suit first | 558 / 558 | tie |
| 2 | no control after a 0-2 answer: step 1 like one control (p. 239 sets the hand aside) | the walk from the queens | 558 / 558 | tie |
| 3 | tied shortest suits: the lowest-ranking is left out of the ace-king scan, so the higher doubleton is scanned (p. 229) | the highest-ranking is left out | 558 / 549 | (a) adopted |
| 4 | a "no" with both ace and king counts both as shown (pp. 242-243), for every suit | counts neither | 558 / 552 | (a) adopted |
| 5 | a run of yeses through the last jack goes on into the singleton king | the answer ends after the jacks (p. 254 shows the singleton-king scan as its own ask) | 558 / 558 | tie; the page points to (b), the design chose (a): to Rick |
| 6 | no distorted shapes in v1 (Rick, 2026-12-16): the function supports a shape shown with a singleton king as a doubleton, nothing uses it | | | decided |

Questions 3 and 4 are settled by the example counts (matches by chapter, 13 / 14 / 15 with (a):
24 / 36 / 29 of 32 / 81 / 79 examples, against 24 / 4 / 26 before the answers existed). Questions 1,
2 and 5 are **true ties for Rick**: no example separates the readings (the examples that reach them
are too few or agree both ways), so (a) stays as written until he rules; the switch makes the other a
one-word change.

### Checks (E1)

- `kk_examples.py --only ch13,ch14,ch15`, example matches before (rbb main 57a83c1 with this
  pack's base, bottom-review 96b20808) and after: 54 and 89 of 192 (mismatch 87 and 52; the rest
  no hand shown, unseated or invalid and unchanged); our call matches 455 and 558 of the 678 calls
  with a hand; by chapter 13: 24 and 24, 14: 4 and 36, 15: 26 and 29.
- `bid test` over the module's folder: 1093 cases (423 generated answers, 5 hand-made), all pass;
  the Python walk and the engine's agree on every case.
- Identity with `kk_relay` off (`compare --limit 50`, main against the branch): see the rbb PR.

## Open questions for Rick

0. (E1) Questions 1, 2 and 5 of design 10.9 are true ties between readings (table above): two
   singletons' king item, no controls after a 0-2 answer, and whether a run of yeses zooms into the
   singleton king. Ours stand until he rules.

1. The jack as a singleton honour in the 4-4-4-1 (3C): we say ace, king, queen only.
2. The cap of the super-positive ladder: we stop at 7 controls (4S, or 4S from 4D when
   the 3NT shape is the one past 4C).
3. A hand with a singleton king: keep `controls` as is until E2, or exclude the king
   now with an explicit definition?

## Sources

- McCallum and Woolsey, *KK Relay* (Bridge Winners Press, 2021): Introduction p. vi;
  Ch. 4 pp. 21-27; Ch. 5 pp. 29-39; Ch. 10 pp. 133-141; Ch. 11 pp. 145-149; Ch. 12
  pp. 161-174; Ch. 18 p. 389. Our wording throughout.
- Rick's rulings, 2026-12-16 (generated rules; wholesale responses, passed hands included;
  v1 scope; super-positive after the core): rusty-bidding-bot PR #211.
- Cases: our own hands (hand-made for the responses, dealt and seeded by the generator
  for the shape tree).
- E1: Ch. 13 pp. 189-192, Ch. 14 pp. 225-255 (the walk, our wording), Ch. 15 pp. 313-317 (the
  queen shortcut); the open readings and their page citations as in the design note section 10;
  example counts from the private cache, counts only.
