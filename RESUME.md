# Paused: advances to a takeout double (item 1) and the X explanation (item 3)

Paused 2026-12-11 (token budget). Branch `brill-b4-reading`, stacked on
`brill-b4-hole` (PR #199, item 2).

Done:
- takeout-double.bid: double jump in a major invitational 5+, 9-11 tp
  (chosen); 2D jump over 1C; 3D over 1C and 4M described only (Brill card
  ranges in tuning/brill.toml); passed hand's cue forcing one round; the
  double's text names the power double (item 3).
- total-tricks.bid: the Law's 3-level compete (and 4M) not on the
  uncontested advance of a takeout double.
- Tests (bid test 4149/4149 with 599bb5a), notes with the survey table
  (takeout-double.notes.md "The advances surveyed", Rick's 2026-12-11
  partnerMeanings line, Sources); total-tricks notes.
- Probes: rusty-bidding-bot PR #138 (`probes/adv-x/`, BBA grids, Brill
  /explain tallies). Expert counts are in the notes.

Next step: the adoption runs against c033275 (item 2), one binary,
`bcc-worktrees/brill-b4-runs/adopt-adv.sh 131fbad` (c50 done; o1/o2/i1/i2
and BEN not run), then open the PR against bottom-review once #199 lands.
Remove this file before the PR. Triage bin for b4 not yet recorded.
