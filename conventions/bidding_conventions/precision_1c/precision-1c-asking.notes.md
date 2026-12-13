# Precision 1♣: asking bids after a 12+ positive (P4)

**INCOMPLETE (Rick 2026-12-13).** `tab_cab` and `beta` stay as card options,
default `none`, and are **not recommended: they lose to the natural base until
trick counting judges the grand** (self A/B on the merged branch: `tab_cab`
-543 IMPs, z -2.6; `beta` -260, z -1.7; table under Judgment). No stock card
sets either. Re-measure once trick counting exists.

Modules: `precision-1c-asking-lh.bid` (`asking_bids = tab_cab`, and the
placement rules both systems share) and `precision-1c-beta.bid`
(`asking_bids = beta`). Cases: `precision-1c-asking-lh.test`,
`precision-1c-beta.test`. The files are written in the shape of the design,
`rusty-bidding-bot/docs/precision-asking-bids.md` (engine branch
`precision-asking`), which holds the answer tables and the engine terms.
This pack needs an engine with its E1-E3 changes (`control_round`,
`we.uncontrolled(round)`, `we.quality`, the settled trump queen and
shortness in the slam table, and the hand-dependent `we.` terms), and rule
language 5 for `step(n skip ...)`; `bridge-pack.toml` says 5.

## The field

`precision_1c:asking_bids = none | tab_cab | beta`, default `none`. It
replaces the six booleans `tab`, `tab4`, `sab`, `scab`, `cab` and `beta` of
P0 (Rick 2026-12-13: one field, because the answers interlock). No `.bbsa`
key exists, so the map does not change. The six old names are gone from
`migrations/2-to-3.toml`.

- `none` is Standard Modern Precision: no asking bids and no control steps
  after 1♣ and a positive (Neill, pp. 36-38, 45, 161). The natural raises,
  control bids, Kickback and RKC bid as before. Default on
  `Standard-Modern-Precision` and on the BBA Precision profiles.
- `tab_cab` is Lambie-Hanson and Slusky's set; `beta` is Dubois's.

**Follow-up (Rick 2026-12-13, not run):** whether BBA plays asking bids on
its Precision cards is settled by one probe of what BBA bids after 1♣–1♠;
until then those profiles stay `none`.

## What is built

Over a natural 12+ positive (1♠, 2♣, 2♦, 2♥; 1NT; 2♠ the 4441) from
opener's first rebid. After 1♣–1♥ (8-11, shape unknown) nothing is asked: the
auction stays SMP's (Rick 12-13: asks only after 12+ positives).

| Ask | Trigger | Answers |
|---|---|---|
| TAB | opener's raise of the suit, below game (2♠ / 3♥ / 3♣ / 3♦) | six steps by top honours and length |
| TAB4 | after 1♣–2♠–2NT and the singleton, opener bids a four-card suit of his own | four steps, 0 to 3 top honours |
| SAB | opener's new suit (five or more, not balanced) | four steps: support and controls |
| SCAB | after a TAB or SAB answer (support shown) | four steps by control round; re-ask |
| CAB (L-H) | 1♣–1NT–2NT, `strength>=slam_invite` | four steps of two controls |
| Beta | opener's raise, as TAB's trigger | five steps, controls up to 3, 4, 5, 6, 7+ |
| TAB | after Beta: the trump suit again | the TAB steps (repeat TAB is not built, see below) |
| CAB (Dubois) | a side suit, after TAB | five steps, nearest = no control; five-level compression; repeat |
| ETA | the 4441's suit, as TAB4 | none, one, two, three top honours (steps 1, 2, 4, 6) |

The singleton ask itself (opener's 2NT over 2♠, then 3♣ 3♦ 3♥ 3♠) is in the
Lambie-Hanson file for both options; with `none` it is P2's.

**Opener's raise is the ask** under either option, with slam interest
(`we.worth_yes` or `we.worth_ask`, layer 2): opener otherwise bids game
(4♠ / 4♥, 3NT over a minor). The trigger leaves out `worth_try`: with
partner's range open at the top (12+) it is true for almost every 1♣
hand and the game bid never fires (probed 2026-12-13). The placement after
an answer:

- 7 in the trump suit: `we.worth_yes(7, t, 0)`, every side suit covered in
  the first round (`we.uncontrolled(1) = 0`) and the trump suit solid
  (`we.quality(t) = 3`);
- 6: `we.worth_yes(6, t, 0)` with every side suit covered (`we.uncontrolled = 0`);
- an ask in a side suit still open between us (`sc_open`): SCAB / CAB;
- the keycard ask (4NT, when Kickback is off) once everything is covered and
  slam is worth asking for;
- game when slam is not worth it or a side suit is known uncovered.

Control bids are replaced: these rules rank above the base control bids
(priority 12), and partner reads the call by the same rules.

## Decisions (Rick 2026-12-13 unless noted)

1. One field, `none | tab_cab | beta`.
2. Asks after 12+ positives only; 1♣–1♥ stays natural, as SMP plays it.
3. Default `none` everywhere; BBA profiles `none` pending the probe above.
4. Honours counted as the top three (A K Q); the jack is not tracked, so
   L-H's "three of the top four" (TAB step 6) reads as A K Q, and Dubois's ETA
   and TAB steps with the jack are not used (ETA steps 3 and 5 stay empty).
   The trump jack comes with trick counting.
5. Asks are off over interference: every answer and placement rule needs
   `rho.last = P`, and the trigger contexts have the passes in them. Dubois's
   uniform steps (double or redouble = step 1, pass = step 2) are a later option.
6. Opener's raise is always the ask under both options.
7. Lackwood comes later.

## Deviations and gaps

- **Repeat TAB** (Dubois 6.3) is not built: see Judgment.
- **Skipped, noted:** modified TAB (L-H 12.1.3, a guess at a multi-meaning
  call) has no use except opener naming the singleton after 1♣–2♠; opener
  never does. Not built. Above-game SCAB answers (L-H 12.3.3, three steps) are
  built but reached only after a long sequence; no case.
- L-H's TAB step 6 (three of the top four) and 3 / 5 (two of the top three)
  overlap once the jack is dropped; A K Q goes to step 6.
- Beta(2), the answer to the 8-11 response, is not built (1♣–1♥ is not asked).
- SCAB's re-ask and CAB's repeat ask only when the grand is in view
  (`grand_interest`) and every side suit is covered; opener otherwise bids
  the small slam.
- The five-level compression (Dubois 6.4) is the answers when the ask is at the
  five level (`partner.last >= 5C`).
- 4NT after the answers is the base keycard ask; with Kickback on, the
  Kickback ask replaces it (`!kb_asks`).
- `rho.last = P` stands for "no interference"; a double after an ask is
  also read as interference.

## P2's natural raises

P2 (the 1♥ and 12+ continuations, `precision-1c-after-1h.bid` on its branch)
raises responder's suit at priority 2 with `sets trump=`. Under `tab_cab` or
`beta` the asking raise has priority 5 and is chosen first, but a hand
without slam interest bids game and P2's raise would still be available:
when P2 merges, its raise rules for 1♠, 2♥, 2♣ and 2♦ take `when ab is
none` (param `ab = bidding_conventions/precision_1c:asking_bids default none`),
or the interest condition decides. Nothing here edits `precision-1c-rebids.bid`
or P2's files.

## Judgment

Self A/B, `none` against each option for North-South only (`--ns-set`), on
2,000 pre-solved deals of the Pavlicek index (`rbb select --from pavlicek
--rotate`, first 2,000 matches): South a 1♣ opener, North 12+ with a five-card
suit that is his longest, 29+ combined HCP, East and West under 10. Both
pairs on the Standard-Modern-Precision card (East-West: 21GF-DEFAULT).
Verdict: the `errors_diff.py` line, North-South contract errors, p-weighted,
halves = even / odd boards. Deals carry no reference auction (self_ab.py adds
a four-pass one, rusty-bidding-bot#158).

| Run | Option | Changed | Verdict (IMPs) | Halves | z | Word |
|---|---|---|---|---|---|---|
| 12-13, before the merges of P2 and #156 | `tab_cab` | 1,540 | +875 | +600 / +275 | +3.9 | gains |
| | `beta` | 708 | -221 | -42 / -179 | -1.3 | leans loss |
| 12-13, merged, after the fixes below | `tab_cab` | 1,515 | -543 | -183 / -360, agree | -2.6 | loses |
| | `beta` | 669 | -260 | -74 / -186, agree | -1.7 | leans loss |

The base arm (`none`) changed under the first run: P2's natural continuations
(control bids, RKC after a raise) and #156's slam layers now bid these deals
well, and the asking sequences lose to them most where they find fewer
grands (base 7 to option 6: 46 boards, -479 IMPs for `tab_cab`; 37 boards,
-369 for `beta`, before the fixes) and where they stop short of slam.

**What the losing beta boards showed (12-13)**
- Bug, fixed: opener's game sign-off (4♥ after the Beta and TAB answers) was
  answered as a raise by the base keycard and cue-bid rules; partner went on
  to 4NT or 5♣ and the auction ended in an unanswered ask (16 boards ending in
  5♣, -166 IMPs). The answerer now passes opener's game sign-off.
- Bug, fixed: after a keycard answer (5♥ over 4NT) the placement rules read
  it as an answer to an ask of ours and passed ("the answer is game"). The
  placement and ask contexts now exclude the keycard, queen, king, Kickback
  and control answers.
- Misreading of Dubois, fixed by removal: repeat TAB (the trump suit again, at
  once) is 4♠ after 2♠-3♠ asks and answers: game, indistinguishable from the
  sign-off, so partner answered sign-offs as asks. His repeat TAB sits below
  game over his transfers; over our natural positives the asks start a level
  lower and it never does. Not built.
- Bug, fixed (tab_cab): opener with a fit and a second suit of five bid it as
  SAB instead of raising (TAB); SAB now needs no fit (no three of a major,
  no four of a minor in responder's suit).
- Faithful loss, left: opener bids the small slam straight after an answer
  where the base asks for keycards and finds the grand; the grand needs
  first-round control everywhere and a solid trump suit
  (`we.quality(t) = 3`). Loosening it (worth_yes(7) alone) bid 7♠ opposite a
  trump suit with one honour, so the gate stays.
- Judgment, left: slam layer calls after the answers (4-5 board groups each).

tab_cab no longer beats the base on the merged branch. The default stays
`none`; both options stay as faithful, measurable alternatives.

## Sources

- **Natural 12+ positives, flag, control bids; no asks in SMP:** Neill,
  *Standard Modern Precision*, 2nd ed.: pp. 36-38 (1♥ development), p. 43,
  p. 45 (12+ positives, the 2♠ singleton ask), pp. 84-85, pp. 95-98
  (Kickback), pp. 99-102, p. 103, p. 161. By page only; no text or hand copied.
- **TAB, TAB4, SAB, SCAB, CAB:** Lambie-Hanson and Slusky, *Precision Notes*
  (2014), sections 12.1 (TAB, TAB4, modified TAB), 12.2 (SAB), 12.3 (SCAB
  and its reserved bids, re-ask, the abbreviated form), 12.4 (CAB). Our
  adaptation: their asks sit on transfer positives; ours on natural 12+
  positives, with the raise as the trigger. Our answers read as the
  holdings and lengths the knowledge tracks, not their wording.
- **Beta, TAB, repeat TAB, CAB, ETA:** Dubois, *Imprecise Precision*,
  release 10.3 (2022), sections 2.6, 4.3, 4.4.1, 4.6, 5.3 (interference,
  not built), 6.2-6.5. Dubois's CAB steps run opposite to L-H's SCAB.
- **Rulings and the design:** Rick 2026-12-13 (answers to the design's seven
  questions); `rusty-bidding-bot/docs/precision-asking-bids.md`.
- **Measurements:** the self A/B of the PR (this pack), the 3-card tripwire.
