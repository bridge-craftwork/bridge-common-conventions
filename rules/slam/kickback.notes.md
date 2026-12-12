# kickback (`kickback.bid`): notes

Kickback (2026-10-05). Gated on `slam.kickback.play`, `.rkcb_1430` or
`.rkcb_0314` (any of the three; the `.bbsa` keys "Kickback 1430" and
"Kickback 0314" set the last two). No stock card plays it.

## What the rules do

- **The ask:** with a suit agreed, the step above four of the trump
  suit: 4♦ for clubs, 4♥ for diamonds, 4♠ for hearts; spades keep 4NT
  (rkcb-1430.bid). The values are rkcb-1430.bid's (33 on partner's
  maximum when he is limited, with no two bare side suits; 33 on his
  floor in a game force). After a heart control-bid exchange, as the 4NT
  ask there. Available while the auction is below the ask; once past
  it, 4NT is keycard again.
- **Priority 11:** the engine reads a call by its highest-ranked rule,
  so the ask must outrank anything else that could claim 4♦/4♥/4♠. It
  stays below a control bid (12): a hand with an uncontrolled suit
  control-bids first, as with 4NT.
- **Answers:** four steps, 1430 (0314 with `rkcb_0314`): first step "1
  or 4", second "0 or 3", third two without the queen, fourth two with
  it. The fourth step is always five of the trump suit.
- **The asker:** as after 4NT: grand with every keycard and the queen,
  six with at most one missing, sign off in five otherwise (a pass when
  the answer is five of our suit), partner correcting to six with the
  higher count of an open answer (`ask=kb_correct`).
- rkcb-1430.bid's trump-agreed asks and control-bids.bid's past-game 4♠
  control bid (hearts trumps) step aside when Kickback applies
  (`kb_asks`, `kb_spade_ask`).
- This is also the cure for the club problem in rkcb-1430.notes.md (an
  answer past 5♣ leaves no sign-off): with Kickback every answer leaves
  five of the minor.

## Gaps and open questions

- ~~No queen ask~~ (built 2026-12-09, below). No king ask of our own
  (4NT's 5NT ask is used); DOPI/ROPI over interference with the Kickback ask is not
  written (the ask is simply lost).
- A fit known but not agreed (rkcb-1430.bid's `kc_open`, `shown_fit`)
  still asks with 4NT, also in a minor. **Question for Rick:** should
  Kickback extend there? Decision taken: no, to keep 4NT unambiguous
  where nothing set the trump suit.
- Kickback for hearts as well as the minors follows the convention-card
  summary and Todd. Some partnerships play it in the minors only
  ("Redwood"). **Question for Rick:** minors only? Decision taken: all
  three, as the card's source.

## Corpus

No PBS scenario plays Kickback, and BBA's 21GF cards have it off. Checked
with `--set slam.kickback.play=true` on Minor_Game_Or_Slam and
Slam_After_Major_Fit (`--limit 50`): the ask came up 3 times in the
minors and 8 times in hearts, answered and placed as written; no final
contract changed (same par scores as without Kickback).

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only kickback`.
IMPs by the errors yardstick, positive when the convention makes fewer;
"actor" is the side that made the first differing call.
Minor_Game_Or_Slam and Slam_After_Major_Fit: 154 boards changed; first
-11 to the actor (contract), the grands that 4NT-5NT found and Kickback
could not: its asker had no king ask. With the 5NT king ask added
(rkcb-1430.bid answers it): actor contract +8, double-dummy +26, halves
-8/+16 (z +0.2): neutral. What is left is the price of the step ask
itself: with diamonds agreed 4♥ is the ask, so a heart fit found later
cannot be bid there (Slam_After_Major_Fit 445).

## Five keycards and the count that fits (2026-10-07)

As in rkcb-1430.bid (rkcb-1430.notes.md, same date): five keycards
answer with the third/fourth step, as two (the steps wrap 0/3, 1/4,
2/5; before, a five-keycard answerer had no answer and passed the
ask), and the asker settles an open count by the high cards
(`kc_high`): with 30 HCP between us the low count is impossible, so six
(or the king ask with all five and the queen) instead of the sign-off.
With the king ask on the card the asker asks before the 35-HCP grand.
The correction to six now shows `keycards in 3|4|5`, which the engine
can combine with the first answer. `.test` cases: the five-keycard
answers.

## The queen ask (Rick 2026-12-09)

Rick: "Give Kickback and Minorwood the queen ask too (same structure,
their own step logic)." After the first or second step ("1 or 4", "0 or
3") the next step, skipping trumps, asks for the trump queen (clubs 4♥-4♠ and 4♠-4NT, diamonds 4♠-4NT and 4NT-5♣, hearts 4NT-5♣ and 5♣-5♦).
Without the queen, five of trumps; with it, the cheapest side king below
trumps, 5NT with none (in clubs always 5NT). The asker asks with four
keycards or more between us and no queen; ten trumps between us count
as the queen, for both hands (Rick 2026-12-09, Kantar's ten-card-fit
treatment). The answers and what follows are rkcb-1430.bid's
(`asked queen`, `answered queen`; rkcb-1430.notes.md, "The queen ask").
The card's `slam.rkcb.queen_ask` turns it off. Cases: `kickback.test`.

## Ten trumps in the 2-or-5 answers (Rick 2026-12-09)

With ten trumps between us the fourth step ("2 or 5 keycards and the
queen") is bid without the queen, and the asker counts the queen with
ten (rkcb-1430.notes.md, "Ten trumps in the 2-or-5 answers"). Its text
reads "the queen (or ten trumps between us)"; the inference about
partner's trump length is not expressible in `shows` (gap noted there).

## Sources

- **The convention:** Robert S. Todd, "Kickback Keycard Ask",
  Adventures in Bridge #582
  (https://www.advinbridge.com/this-week-in-bridge/582): 4♦ asks in
  clubs, 4♥ in diamonds, 4♠ in hearts; 1430 step answers. Convention-card
  `spec/conventions/bidding_conventions/kickback.toml`.
- **Where we differ:** no queen or king ask yet.
- **The queen ask, Rick 2026-12-09:** Rick's ruling (above); the
  structure is RKCB's queen ask (rkcb-1430.notes.md: Kantar, *Roman
  Keycard Blackwood: The Final Word*, not checked against page numbers).
- **Ten trumps in the 2-or-5 answers, Rick 2026-12-09:** Rick's ruling (above).
