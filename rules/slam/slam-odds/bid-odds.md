# Bid-filtered slam odds: from an auction to a knowledge-feature key

Rick, 2026-12-13. Layer 1 of the slam primitive (`we.slam`, `we.grand`) reads `slam-odds.txt`,
averaging each pair cell over everything partner's ranges allow, weighted by how often a single
hand holds it. At 1x-1M-4M it overpredicted (26.4% predicted, 17.1% made at 275 test positions):
the auction had already excluded hands the ranges still admit (shapely 17-21 hands splinter, the
opening caps at 21, shortness-heavy minimums hold fewer keycards). No rule condition was added
for it. Instead the deals are bid with our rules and the table is counted again on the deals
whose auction reaches the target: that one test enforces every denial the auction makes.

## The key: what is known, not how it was said

A row is keyed by **features of what the calls showed** of the hidden hand, never by the
auction or the card fields, so that every auction and every convention that reaches the same
knowledge reads the same row. `slam::knowledge_key(knowledge, trump)` in the engine:

| feature | from | example |
|---|---|---|
| trump class | the trump suit | `M` (major), `m` (minor) |
| trump length | the seat's length range in the trump suit | `len=4-5` |
| strength | the seat's HCP range | `hcp=14-21` |
| shortness | `shown`: a side suit known to be 0-1 cards; `deniedN`: every side suit that may be short was passed up from N HCP (a splinter not bid); `open`: neither | `short=denied16` |
| controls / keycards | not in the key: the keycard answer already picks the cell class (missing none, one, two or more) through the keycard weights | |

1x-1M-4M with splinters is `M len=4-5 hcp=14-21 short=denied16` after 1C, 1D or 1H; without
splinters `M len=4-5 hcp=14-21 short=open`. A 2C range or a strong-raise convention that changes
what the raise shows changes the HCP or length range, so it changes the row by itself; a new
splinter convention that denies the same shortness reuses the row.

**Shortness passed up** is a new knowledge field (`SeatKnowledge::short_denied`): in the review
of a call, every three-level-or-higher suit bid the caller outranked and did not make, whose
meaning puts a side suit at 0-1 cards, records that suit and the HCP floor of that meaning. It is
kept apart from the ranges and never read by a rule: a splinter has no honour in its short suit,
so the denial is honour-qualified and the ranges could not hold it soundly (that is why the
negative inference left it out before).

**Control bidding** (Rick, 2026-12-13) reduces to per-suit partnership coverage, in three
classes: all suits covered; one suit open (neither hand has first- or second-round control);
uncertain. The first two are feature-table keys (a fifth feature, `ctl=all|open1`, when the
control rows are built); uncertain goes to the live simulation with the same bid-and-keep
filter. Relay systems are out of scope: their keys would be exact shapes and counts, a different
table.

## How the engine looks it up

`eval::slam_odds` takes the key from partner's knowledge as the auction left it (before my own
hand caps his HCP; capping would move the key from hand to hand), then `slam::bid_row(key)`. With
a row, `slam::odds_with` reads:

- partner's weights from the row (his declarer or support points by trump length, or HCP by
  shortness points at equal length) in place of the single-hand frequencies;
- each pair cell's chances from the row's filtered deals, shrunk toward the unfiltered cell by
  20 deals (`BID_PRIOR`); the shortness and queen classes are mixed by the filtered deals.

A combination with no filtered deals falls back to the unfiltered cell; a view with no weight in
the row falls back to the average. No row: the average, as before. The keycard state, Layer 2
and everything after it are unchanged.

## Where it runs

Rick, 2026-12-13 (replaces the earlier wordings of that day). Tables are the baseline on every
host. The live simulation is an optional path, enabled per host and possibly by processor load.
The droplet may run it: at qualification (2026-12-06) a slam simulation took about 265 ms median
and 515 ms at the 95th percentile with N=20 there. The droplet does not drive the simulation's
design; performance tests after qualification decide where it uses the simulation.

## Building it

`build_bid_odds.py` (docstring): select the prefiltered deals from the index, bid them call by
call with `rbb call --batch` per card variant (dropping a deal as soon as it leaves the target),
key each target auction with `rbb slam-check --auction`, and write `bid-odds.txt`: per row the
deals, the pair cells with their even and odd halves, and the hidden hand's weights. The engine
embeds it (`scripts/slam_bid_table_from_pack.py` in rusty-bidding-bot). Aggregate counts only.

**Source:** Richard Pavlicek's 10,485,760 random solved deals, (c) 2007, rpbridge.net
(noncommercial use); Rick's rulings of 2026-12-13.
