# CRASH over a strong 1♣

Definition: `competitive_bidding/crash`. Rules: `crash.bid`, tests: `crash.test`.

## What is written

The original version (Bridge Bum "CRASH"): X strength-showing (15+ HCP, no five-card suit,
the scenario's definition), 1D same colour (clubs and spades, or diamonds and hearts), 1H same
rank (the minors, or the majors), 1S natural, 1NT same shape (clubs and hearts, or diamonds and
spades). Two-suiters show at least 5-4 (4-4 favourable) and 6-14 HCP. Advancer bids his
longest of the suits the call can mean, at the cheapest level. Variations 2-4 on the page are
not written. BBA does not play CRASH (CRASH.btn: bba-works false).

## Measurement

Self A/B on 500 dealer-script deals (East 16+, South 6-14 with a two-suiter or five spades);
see the PR. The Practice-Bidding-Scenarios CRASH button's own script needs its
`script/Leveling` include, so the deals here come from a simpler script.

## Function (2026-12-13)

Declares `implements = ["defence_to_strong_openings.strong_1c"]`, the part Suction
fills over a strong 1C: a card that plays it with Suction (or the other of Mathe and
CRASH) for that part is reported as a conflict by the card reader. Over 1C only;
the other parts of the function are free (suction.notes.md).

## Open

- The corrections after advancer's preference (overcaller choosing the other pair) are not
  written; interference after the overcall is not written.
- The strength double's follow-ups.

## Sources

- Bridge Bum, "CRASH": https://www.bridgebum.com/crash.php
- Practice-Bidding-Scenarios `btn/CRASH.btn` (the X and the pairs' definitions).
- Ranges and advancer's levels: this module's choices, not cited.
