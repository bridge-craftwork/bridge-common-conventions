# Lebensohl after our 1m is overcalled

Card field `competitive_bidding/lebensohl:after_1m` (BBA key "Lebensohl after
1m", 1 on 21GF-DEFAULT and 21GF-GIB; Rick 2026-12-11: both fields on as the
21GF cards say). Rules: lebensohl-after-1m.bid, and the direct suits in
after-interference.bid (`leb1m`).

## What it is here

After 1C or 1D and their two-level overcall in a major (2H or 2S):
- 2NT relays to 3C: a weak hand (6-10 HCP) with a six-card suit; opener bids
  3C as asked and responder passes (clubs) or bids his suit to play;
- a direct three-level suit is constructive, from 11 HCP (a weaker hand with
  a six-card suit goes through 2NT); the cue of their suit stays the limit
  raise or better in partner's minor (support cuebids).
Not modelled: invitational hands going through 2NT, opener's actions after
2NT other than 3C, (2D) over 1C.

## Evidence

bba-gap, 2026-12-11 (boards.csv): 87 boards where BBA bids 2NT (alert
"Lebensohl after 1m") after 1C/1D (2H/2S): 61 with 8-10 HCP, 74 with a six- or
seven-card suit; its direct three-level suits run 9-20 HCP, 11-12 the most
common. Ours then bid the natural 10+ total points suit. Compare, `--limit 50`
on all scenarios with the field on (variant) against the field-less pack
(base): see the PR for the divergences at the convention's calls.

## Sources

- Bridge Bum, "Lebensohl" and "Lebensohl over weak twos" (the same structure,
  linked in conventions/competitive_bidding/lebensohl/convention.toml): 2NT
  relay to 3C, the slow route weak.
- BBA's alert "Lebensohl after 1m" and the corpus above (Rick's rule: the
  cited definition is the spec; probes decide the judgment inside it). The
  11 HCP cut and the 6-10 HCP relay are read from BBA's hands, not from a
  text.
