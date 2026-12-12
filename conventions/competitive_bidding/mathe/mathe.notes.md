# Mathe over a strong 1♣

Definition: `competitive_bidding/mathe`. Rules: `mathe.bid`, tests: `mathe.test`.

## What is written

The direct calls (X both majors, 1NT both minors, 1D/1H/1S natural five-plus) and advancer's
reply (the better of the two suits, a jump inviting, a double jump to game). A 4-4 two-suiter
only at favourable vulnerability, otherwise 5-4 or better; 6-14 HCP (the Mathe scenario's
own 6-13, a little wider). Nothing for the two level and above: the cited pages do not give it.
The opening is read through `precision-1c-opening.bid` (`opening 1C = strong_club`), which
must be on for the opener's card: the .bbsa import does not switch it on yet (no map entry),
so the measurements set `bidding_conventions/precision_1c`.

## Measurement (self A/B: BBA does not play Mathe; the Mathe scenario's own button text)

See the PR.

## Open

- Advancer's levels are this module's; the pages give none. Opponent interference after
  the overcall is not written (we pass).
- The 2-level, 2NT and 3-level overcalls over 1C are not covered by the source.

## Sources

- Bridge Bum, "Mathe": https://www.bridgebum.com/mathe_1c.php
- Todd, "Competitive Bidding: Bidding Over Strong 2C (and 1C) Openings - Mathe",
  Adventures in Bridge: https://www.advinbridge.com/this-week-in-bridge/191
- Practice-Bidding-Scenarios `btn/Mathe.btn` (the scenario's values and the vulnerability remark).
- Ranges and advancer's levels: this module's choices, not cited.
