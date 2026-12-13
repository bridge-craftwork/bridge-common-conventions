# Slam odds: the table behind `we.slam` and `we.grand`

`slam-odds.txt` counts, by cell, how often a suit contract made 11+, 12+ and 13 tricks at double
dummy. **Source:** Richard Pavlicek's 10,485,760 random solved deals, (c) 2007, rpbridge.net
(noncommercial use). Only **aggregate counts per cell** are kept here, never a deal; the deals
stay in scratch (`../rpdd-library`). Rick, 2026-12-12: the aggregate table, its build script and this
line may be committed; no bridge_deals_db data, ever.

- `build_slam_odds.py` builds it with `rbb select --from pavlicek:1M@k` (every tenth deal from
  index k; sources @0..@8 train, @9 is held out in `slam-odds-holdout.txt` for the calibration
  test). Slam zone only: a combined role count of 24 or more (so the 9M part-score deals are never
  scanned for results).
- Cell: trump class (M major, m minor); keycards missing from the pair (unknown, none, one, two or
  more); **role count** (24-40): the hand with fewer trumps (both when equal) counts support points
  (HCP plus void 5, singleton 3, doubleton 1 in the side suits, capped by its trumps), the longer
  hand declarer points (HCP plus a point for every card beyond four); fit (0: 8, 1: 9, 2: 10+);
  shortness of the short-trump hand (0 none, 1 singleton, 2 void); trump queen held by the pair.
- Columns: deals, deals making 11+, 12+, 13 tricks (North declaring, in every rotation).

The engine embeds the file (rusty-bidding-bot, `scripts/slam_table_from_pack.py`, a test checks the
embedded table equals it). `rbb slam-check` checks the two layers on any state or deal set.

**Equal trump length (2026-12-13).** With equal trump length (4-4, 5-5) the pair counts both hands'
HCP and the shortness of ONE hand, the larger (the ruffing is done once). Counting both hands'
shortness overstated the shortness-heavy pairs; on held-out 4-4 deals the log loss is 0.1481
(both) against 0.1458 (the larger) and 0.1658 (HCP alone); at exact states on the held-out slam
zone the equal-length overprediction of 5-14 points is gone. `slam-odds-hand-joint.txt` gives a
single hand's HCP and shortness together by trump length, which the engine needs to read
partner's HCP and shortness apart.

**Bid-filtered rows (2026-12-13).** `bid-odds.txt` counts the same cells again on the deals our
rules bid to a target auction (1x-1M-4M first), one row per knowledge-feature key, with even and
odd halves; Layer 1 reads the row in place of the average over partner's range. How an auction
becomes a key, and how the engine looks it up: `bid-odds.md`. Built by `build_bid_odds.py`.
