# minorwood (`minorwood.bid`): notes

Minorwood (2026-10-05). Gated on `slam.minorwood.play`; off when the card
also plays Kickback (kickback.bid is then the ask). No stock card plays
it and the `.bbsa` format has no key for it.

## What the rules do

- **The ask:** with a minor agreed, four of it while the auction is
  below that: in a game force with rkcb-1430.bid's values (33 on
  partner's floor), or uncontested in a forcing or limited auction (33
  on partner's maximum, no two bare suits). The source: "if there is any
  question about what is going on, 4m is forcing and we should usually
  treat it as Minorwood". Priority 11, as Kickback, so 4m reads as the
  ask whatever else could claim it.
- **Answers:** four steps above the ask, 1430 or 0314 as the card's
  keycard ask has them in a minor (`kc_first_14`, dopi-ropi.bid: the
  `slam.rkcb.minor_0314` treatment, or `general.style=bba` with
  0314). Over 4♣: 4♦ 4♥ 4♠ 4NT; over 4♦: 4♥ 4♠ 4NT 5♣.
- **The asker:** grand, six, or five of the minor (partner corrects to
  six with the higher count of an open answer, `ask=mw_correct`).
- rkcb-1430.bid's trump-agreed 4NT asks step aside while Minorwood
  applies (`mw_asks`).

## Gaps and open questions

- With Minorwood on, any uncontested 4m in a minor-agreed auction reads
  as the ask, so the natural 4m calls other modules make (a raise to
  four, "game try in the minor") become unavailable in meaning. That is
  the convention's price; the source accepts it.
- Not in competition below a game force (the source: "not in
  non-forcing competitive auctions").
- ~~No queen ask~~ (built 2026-12-09, below); no 5m+1 king ask (the
  source's follow-up; 4NT's 5NT ask is used).

## Corpus

Minor_Game_Or_Slam `--limit 50 --set slam.minorwood.play=true`: 7 asks,
7 boards changed, +26 IMPs against BBA by par (-243 against -269
without). Mostly 1m-2m(inverted)-4m, which our base bid as a natural
non-forcing raise and partner passed; as Minorwood it reached slams that
make.

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only minorwood`.
IMPs by the errors yardstick, positive when the convention makes fewer;
"actor" is the side that made the first differing call.
Minor_Game_Or_Slam: 96 boards changed; actor contract +492 (with the 5NT
king ask added, +478 before), double-dummy +641, halves +236/+256 (z
+8.5): gains. Mostly the 1m-2m-4m auctions our base passed out in four
(Corpus, above).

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
3") the next step, skipping trumps, asks for the trump queen (clubs 4♦-4♥ and 4♥-4♠, diamonds 4♥-4♠ and 4♠-4NT).
Without the queen, five of trumps; with it, the cheapest side king below
trumps, 5NT with none (in clubs always 5NT). The asker asks with four
keycards or more between us and no queen; ten trumps between us count
as the queen, for both hands (Rick 2026-12-09, Kantar's ten-card-fit
treatment). The answers and what follows are rkcb-1430.bid's
(`asked queen`, `answered queen`; rkcb-1430.notes.md, "The queen ask").
The card's `slam.rkcb.queen_ask` turns it off. Cases: `minorwood.test`.

## Ten trumps in the 2-or-5 answers (Rick 2026-12-09)

With ten trumps between us the fourth step ("2 or 5 keycards and the
queen") is bid without the queen, and the asker counts the queen with
ten (rkcb-1430.notes.md, "Ten trumps in the 2-or-5 answers"). Its text
reads "the queen (or ten trumps between us)"; the inference about
partner's trump length is not expressible in `shows` (gap noted there).

## Sources

- **The convention:** Robert S. Todd, "Slam Bidding: Minorwood",
  Adventures in Bridge #405
  (https://www.advinbridge.com/this-week-in-bridge/405): when 4m is
  Minorwood (game forcing with a minor fit and no major fit; jumps that
  are clearly not weak), the 1430 step answers over 4♣ and 4♦, the queen
  and king asks. Convention-card
  `spec/conventions/bidding_conventions/minorwood.toml`.
- **Where we differ:** no queen or king ask.
- **The queen ask, Rick 2026-12-09:** Rick's ruling (above); the
  structure is RKCB's queen ask (rkcb-1430.notes.md: Kantar, *Roman
  Keycard Blackwood: The Final Word*, not checked against page numbers).
- **Ten trumps in the 2-or-5 answers, Rick 2026-12-09:** Rick's ruling (above).
