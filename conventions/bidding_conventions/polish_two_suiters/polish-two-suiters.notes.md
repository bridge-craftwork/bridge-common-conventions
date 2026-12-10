# Polish two-suiters: notes

## Decisions

- 2♥ = five hearts and another five-card suit (spades possible), 2♠ =
  five spades and a five-card minor; 5-11 HCP, seats 1-3, ahead of the
  one-level opening (BBA: 5 HCP opens, 12 opens 1♥;
  probes/polish-openings.toml). Wikipedia says 6-11.
- No weak twos in the majors with this on (preempts.bid); BBA passes a
  weak six-card major (probe).
- Responder (BBA, probes/polish-resp-2H.toml, -2S.toml): pass with
  three hearts / two spades (BBA passes 2♥ even with 13 HCP and three
  hearts); with a misfit 2♠ (over 2♥) or 3♣ (over 2♠) pass-or-correct;
  2NT asks from 15. Wikipedia: over 2♥, 2♠ is pass or correct and 2NT
  asks (3♥ = spades, others natural).
- The 3♥/3♠ preemptive raises and the asker's placements are ours.

## Partial

- No scenario plays these openings as such (Benjamin_2D's card turns
  them on, but its hands are strong). Interference beyond a double, and
  opener's strength after the 2NT ask, are not written.

## Open questions

- Does the 2NT ask also want opener's strength (minimum/maximum)? Not
  in our source; not written.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 2 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Sources

- Wikipedia, "Polish Club", https://en.wikipedia.org/wiki/Polish_Club:
  the openings, 2♠ pass-or-correct and the 2NT ask over 2♥.
- BBA probes (21GF-PolishTwoSuiters): probes/polish-openings.toml,
  probes/polish-resp-2H.toml, probes/polish-resp-2S.toml.
