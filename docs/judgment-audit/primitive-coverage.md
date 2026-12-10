# Judgment literals by the primitive that removes them

Pack `bottom-review` 89fdc7c. Rick 2026-12-09: no 447 named values. If a rule can say `strength is invite` it needs no number; remove numbers through primitives that hold the knowledge in one place, and name only the residue. This sorts the audit's 1585 judgment bounds (`judgment-audit.md`; the 45 definitions and 217 structure bounds stay as they are) by the decision each encodes and the primitive that would remove it. One row per bound in `primitive-values.tsv` (primitive, decision, value, common value, outlier). Made by `jn_primitives.py` (ordered rules on the rule's module, round, call, meaning, seat and measure), `jn_ranges.py` (each rule's auction instantiated and asked of the engine, `rbb bid rules --json`, for partner's and my shown HCP range there) and `jn_outliers.py`, in bcc-worktrees/judgment-names-runs/tools; a first pass, to correct by editing the rules, not the output.

Rulings a-d (Rick 2026-12-09) stand, applied through the primitives: invitations through the strength band, game from the engine's vulnerability and scoring thresholds, one slam value inside the band, the maximum as a primitive on the shown range.

## Ranked

| rank | primitive | bounds | share | notrump | competitive | rebids | responses | preempts | slam | openings | doubles | majors |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | **P1** Strength band: my strength against partner's shown range | 888 | 56% | 315 | 14 | 267 | 72 | 71 | 58 | 51 |  | 40 |
| 2 | **P3g** Contested game: the strength band after interference | 188 | 12% | 20 | 157 |  |  |  |  |  | 11 |  |
| 3 | **P2** Position in my own shown range: minimum / maximum | 130 | 8% | 52 | 25 | 21 | 3 | 1 | 5 | 9 | 1 | 13 |
| 4 | **P3** Fit-based competing level (LoTT, we.compete) | 122 | 8% | 11 | 104 |  |  |  |  |  | 7 |  |
| 5 | **P7** Agreement ranges that belong on the card | 90 | 6% |  | 12 | 30 | 38 | 6 |  |  |  | 4 |
| 6 | **P5** Penalty doubles, sacrifices, defence | 79 | 5% | 3 | 26 | 2 |  | 3 |  | 4 | 40 | 1 |
| 7 | **P4** Opening, preempt and overcall style by seat and vulnerability | 71 | 4% |  | 61 |  |  | 4 |  | 5 | 1 |  |
| 8 | **P6** Controls, keycards, losers for slam | 14 | 1% |  | 1 |  | 2 |  | 8 | 3 |  |  |
| 9 | **P8** Captaincy: the limited hand | 3 | 0% |  |  |  |  |  | 3 |  |  |  |
| | **total** | **1585** | | 401 | 400 | 320 | 115 | 85 | 74 | 72 | 60 | 58 |

P1 splits as: combined values for game and invite (`we.game`, ruling a/b) 165; combined values for slam and grand (`we.slam`, ruling c) 222; my own HCP or points opposite partner's known range (a literal that is the band in disguise: `3N points>=13` after a 12-14 rebid) 501.

**Coverage.** The primitives that exist or are planned for the judgment layer (P1, P3g, P2, P3, P6, P8) take 1345 of 1585 bounds (85%) with no number left in the rules. P7 (90) and P4 (71) are agreements: card fields, not judgment. P5 (79) leaves a few measured values.

## What the common values say (for the primitives work)

Full tables and outlier lists under each primitive below; every bound with its value, common value and outlier flag in `primitive-values.tsv`.

1. **Game, combined literals: 25** in both measures (points 24 of 28 placed; HCP 8 of 22). The HCP outliers are game bids at 23-24 combined HCP read against partner's minimum (`hcp>=24-partner.hcp.min`, `hcp+partner.hcp.min>=23`), mostly in a fit, where HCP stand in for total points: on the band's total-points scale they may well agree. **Invite: 23** (4 of 4 placed in points). These match rulings a/b: the band reads the engine's game and invite points.
2. **Slam, combined literals: 33 against 32 almost evenly** in points (32 bounds at 33, 30 at 32). Most of the 32s (21 of 30) are `points>=32-partner.hcp.min`: my total points against partner's HCP, a point allowed for his length. On one scale they are probably the same 33 (ruling c: one slam value). Slam tries and quantitative invitations: **31** (17 of 31 in points, 6 of 13 in HCP). The HCP slam floors mix keycard asks at 30-31 with 6NT at 33-34: two decisions, one class here.
3. **Own-hand literals read against partner's shown minimum come out two points low: game at 23**, not 25. The engine's knowledge gives a one-level opener 10-11 HCP as the floor (light openings), while the rules' literals assume 12 (`3N points>=13` after 1x-1y-1N). A strength-band primitive that reads partner's range from knowledge would move these calls; reproducing today's calls needs the band to use the floor the rules assume (the nominal opening range) or the knowledge floor raised. This is the largest single risk in extracting P1 and P3g as an identity refactor.
4. **Maximum (P2): few placed** (11 of 130; most such rules sit in `when asked` contexts with no auction pattern to place). Of the placed, the outliers are two-point maxima of 15-17 (nt-interference 169-170, over-3nt 170-172) and the rulings' list (`*.maximum_top_points`, judgment-audit.md). 48 bounds the first pass put here were acceptances from a wide range (opener's 10-21): those are the strength band, and were moved to P1.
5. **Overcalls over a preempt (P4): 13 total points** (12 of 26), 14 at the three level (8), 11 in the balancing seat (4): three agreements by level and seat, i.e. card fields, not outliers to fix.
6. **Penalty doubles (P5): the balance of strength 20 combined HCP** (4 of 14; 21 in 4, 22 in 3), the defence floor two quick tricks (6 of 12). These are the DD-study values (Rick 12-05), named, not removed.

## Each primitive

### P1. Strength band: my strength against partner's shown range: 888 bounds

- **Replaces the literals with:** `strength` / `suit_strength` = signoff / invite / game / slam_invite / slam (exists, total points against partner's shown range; game and invite from `valuation.game_points` / `invite_points` by scoring and vulnerability). Aliases `we.game`, `we.slam`; the slam band on one slam value, `valuation.slam_points` (ruling c).
- **State:** Exists for total points. Needs: one slam value in the engine (`SLAM=33` to tuning, ruling c), an HCP form or a policy that HCP sites read total points (many sites say `hcp>=13`), and the BBA counts (`bba_*`, 28 sites) as a profile's valuation feeding the same band.
- **Modules:** stayman 160, responder-rebids 147, rebids 92, notrump-base 43, weak-two-responses 42, jacoby-transfers 32, two-nt-responses 30, transfer-walsh 30, preempts 29, texas-transfers 28 ...
- **Examples:**
  - `conventions/bidding_conventions/stayman/stayman.bid:57` after `named`: 2C "Stayman: asks for a 4-card major", `hcp>=24-partner.hcp.max`
  - `rules/base/responder-rebids.bid:107` after `1M (P) 1y (P) 1N (P)`: 3M "Invitational: 3 {M}", `tp(M)+partner.hcp.min<=24`
  - `rules/base/rebids.bid:191` after `1x (P) 1M (P)`: 4M "Game raise: 4+ {M}, 19+", `tp(M)>=19`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| game | my cut + partner's shown min | `hcp` | floor | 163 | 114 | 23 | 18 | 96 | 10: 2, 13: 2, 14: 3, 16: 8, 17: 3, 18: 3, 19: 14, 20: 15, 21: 15, 22: 14, 23: 18, 24: 9, 25: 6, 26: 1, 29: 1 |
| game | my cut + partner's shown min | `pts` | floor | 144 | 81 | 23 | 26 | 55 | 13: 2, 18: 1, 19: 2, 20: 3, 21: 4, 22: 14, 23: 26, 24: 9, 25: 13, 26: 4, 28: 1, 30: 2 |
| slam | combined literal | `pts` | floor | 67 | 67 | 33 | 32 | 35 | 29: 2, 30: 2, 32: 30, 33: 32, 34: 1 |
| stops (range not placed) | my cut + partner's shown min | `hcp` | top | 61 | 0 | None | 0 | 0 |  |
| stops (range not placed) | my cut + partner's shown min | `pts` | top | 45 | 0 | None | 0 | 0 |  |
| stops below slam | combined literal | `pts` | top | 43 | 43 | 33 | 23 | 20 | 29: 1, 31: 3, 32: 14, 33: 23, 34: 1, 35: 1 |
| stops below game | my cut + partner's shown min | `hcp` | top | 38 | 38 | 23 | 9 | 29 | 14: 2, 17: 1, 18: 4, 19: 1, 20: 2, 21: 4, 22: 7, 23: 9, 24: 4, 25: 1, 26: 1, 28: 2 |
| slam_invite | combined literal | `pts` | floor | 33 | 31 | 31 | 17 | 14 | 25: 4, 28: 1, 31: 17, 32: 1, 33: 8 |
| game | combined literal | `hcp` | floor | 29 | 22 | 25 | 8 | 14 | 22: 2, 23: 5, 24: 5, 25: 8, 26: 2 |
| invite | combined literal | `hcp` | floor | 28 | 4 | 22 | 1 | 3 | 22: 1, 23: 1, 24: 1, 25: 1 |
| game | combined literal | `pts` | floor | 28 | 28 | 25 | 24 | 4 | 23: 1, 24: 3, 25: 24 |
| stops (range not placed) | combined literal | `hcp` | top | 24 | 0 | None | 0 | 0 |  |
| slam | combined literal | `hcp` | floor | 23 | 23 | 31 | 7 | 16 | 29: 1, 30: 5, 31: 7, 33: 6, 34: 4 |
| stops below game | my cut + partner's shown min | `pts` | top | 21 | 21 | 23 | 5 | 16 | 15: 1, 19: 1, 20: 1, 21: 2, 22: 1, 23: 5, 24: 3, 25: 3, 26: 2, 28: 2 |
| stops below game | combined literal | `hcp` | top | 21 | 21 | 25 | 9 | 12 | 22: 2, 23: 2, 24: 6, 25: 9, 26: 2 |
| slam_invite | my cut + partner's shown min | `pts` | floor | 16 | 15 | 25 | 4 | 11 | 21: 1, 23: 2, 24: 2, 25: 4, 26: 2, 27: 2, 29: 1, 30: 1 |
| slam_invite | combined literal | `hcp` | floor | 16 | 13 | 31 | 6 | 7 | 27: 2, 30: 1, 31: 6, 32: 3, 33: 1 |
| slam | my cut + partner's shown min | `hcp` | floor | 16 | 3 | 16 | 1 | 2 | 16: 1, 32: 1, 33: 1 |
| invite | combined literal | `pts` | floor | 15 | 4 | 23 | 4 | 0 | 23: 4 |
| stops below game | combined literal | `pts` | top | 11 | 11 | 25 | 6 | 5 | 23: 1, 24: 4, 25: 6 |
| other | combined literal | `hcp` | floor | 7 | 5 | 25 | 3 | 2 | 25: 3, 30: 1, 33: 1 |
| invite | my cut + partner's shown min | `pts` | floor | 7 | 0 | None | 0 | 0 |  |
| stops (range not placed) | combined literal | `pts` | top | 7 | 0 | None | 0 | 0 |  |
| stops below slam | combined literal | `hcp` | top | 5 | 5 | 33 | 4 | 1 | 32: 1, 33: 4 |
| slam_invite | my cut + partner's shown min | `hcp` | floor | 4 | 3 | 26 | 1 | 2 | 21: 1, 22: 1, 26: 1 |
| grand | combined literal | `hcp` | floor | 4 | 4 | 37 | 2 | 2 | 33: 2, 37: 2 |
| other | combined literal | `pts` | floor | 2 | 2 | 25 | 1 | 1 | 25: 1, 31: 1 |
| compete | combined literal | `pts` | floor | 2 | 2 | 31 | 2 | 0 | 31: 2 |
| grand | combined literal | `pts` | floor | 2 | 2 | 37 | 1 | 1 | 35: 1, 37: 1 |
| signoff floor (the next band) | my cut + partner's shown min | `hcp` | floor | 2 | 2 | 10 | 1 | 1 | 10: 1, 20: 1 |
| slam | my cut + partner's shown min | `pts` | floor | 1 | 1 | 32 | 1 | 0 | 32: 1 |
| stops below slam | my cut + partner's shown min | `pts` | top | 1 | 1 | 30 | 1 | 0 | 30: 1 |
| stops below slam | my cut + partner's shown min | `hcp` | top | 1 | 1 | 29 | 1 | 0 | 29: 1 |
| stops below grand | combined literal | `hcp` | top | 1 | 1 | 37 | 1 | 0 | 37: 1 |

<details><summary>349 outliers (file:line, value against the common value)</summary>

- `gambling-3nt.bid:44` 4H `hcp>=10`: 10 (common 23; game, my cut 10 + partner's shown min 0)
- `gambling-3nt.bid:45` 4S `hcp>=10`: 10 (common 23; game, my cut 10 + partner's shown min 0)
- `jacoby-transfers.bid:285` 4H `points>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `jacoby-transfers.bid:287` 4S `points>=23-partner.hcp.min`: 23 (common 25; game, combined vs partner's min)
- `stayman.bid:173` 4H `hcp>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `stayman.bid:173` 4H `hcp>=26-partner.hcp.min`: 26 (common 25; game, combined vs partner's min)
- `stayman.bid:177` 4H `hcp>=22-partner.hcp.min`: 22 (common 25; game, combined vs partner's min)
- `stayman.bid:177` 4H `hcp>=23-partner.hcp.min`: 23 (common 25; game, combined vs partner's min)
- `stayman.bid:177` 4H `hcp>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `stayman.bid:192` 4S `hcp>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `stayman.bid:192` 4S `hcp>=26-partner.hcp.min`: 26 (common 25; game, combined vs partner's min)
- `stayman.bid:196` 4S `hcp>=22-partner.hcp.min`: 22 (common 25; game, combined vs partner's min)
- `stayman.bid:196` 4S `hcp>=23-partner.hcp.min`: 23 (common 25; game, combined vs partner's min)
- `stayman.bid:196` 4S `hcp>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `preempts.bid:358` 4H `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:358` 4H `tp(H)>=9`: 13 (common 23; game, my cut 9 + partner's shown min 4)
- `preempts.bid:360` 4S `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:360` 4S `tp(S)>=9`: 13 (common 23; game, my cut 9 + partner's shown min 4)
- `preempts.bid:363` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `preempts.bid:365` 4H `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:367` 4S `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:369` 5C `hcp>=17`: 21 (common 23; game, my cut 17 + partner's shown min 4)
- `preempts.bid:371` 5C `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:371` 5C `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:376` 5C `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:376` 5C `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:383` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `preempts.bid:385` 4H `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:387` 4S `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:389` 5D `hcp>=17`: 21 (common 23; game, my cut 17 + partner's shown min 4)
- `preempts.bid:391` 5D `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:391` 5D `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:396` 5D `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:396` 5D `hcp>=12`: 16 (common 23; game, my cut 12 + partner's shown min 4)
- `preempts.bid:432` 3N `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:434` 4S `hcp>=13`: 17 (common 23; game, my cut 13 + partner's shown min 4)
- `preempts.bid:437` 3N `hcp>=15`: 19 (common 23; game, my cut 15 + partner's shown min 4)
- `preempts.bid:439` 4H `hcp>=13`: 17 (common 23; game, my cut 13 + partner's shown min 4)
- `preempts.bid:483` 5x `hcp>=17`: 21 (common 23; game, my cut 17 + partner's shown min 4)
- `preempts.bid:491` 4H `hcp>=13`: 13 (common 23; game, my cut 13 + partner's shown min 0)
- `preempts.bid:492` 4S `hcp>=13`: 13 (common 23; game, my cut 13 + partner's shown min 0)
- `preempts.bid:493` 5x `hcp>=14`: 14 (common 23; game, my cut 14 + partner's shown min 0)
- `preempts.bid:493` 5x `hcp>=17`: 17 (common 23; game, my cut 17 + partner's shown min 0)
- `rebids.bid:191` 4M `tp(M)>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:195` 4M `hcp>=18`: 24 (common 23; game, my cut 18 + partner's shown min 6)
- `rebids.bid:195` 4M `tp(M)>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:345` 3N `hcp>=18`: 24 (common 23; game, my cut 18 + partner's shown min 6)
- `rebids.bid:366` 4H `hcp>=16`: 22 (common 23; game, my cut 16 + partner's shown min 6)
- `rebids.bid:409` 3N `hcp>=18`: 24 (common 23; game, my cut 18 + partner's shown min 6)
- `rebids.bid:445` 4M `hcp+length_points>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:448` 4M `hcp>=13`: 19 (common 23; game, my cut 13 + partner's shown min 6)
- `rebids.bid:448` 4M `hcp>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:455` 3N `hcp>=18`: 24 (common 23; game, my cut 18 + partner's shown min 6)
- `rebids.bid:489` 4M `hcp+length_points>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:492` 4M `hcp>=13`: 19 (common 23; game, my cut 13 + partner's shown min 6)
- `rebids.bid:492` 4M `hcp>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:578` 4M `hcp=16`: 22 (common 23; game, my cut 16 + partner's shown min 6)
- `rebids.bid:601` 3N `hcp>=14`: 19 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 5)
- `rebids.bid:602` 5m `hcp>=14`: 19 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 5)
- `rebids.bid:772` 4H `suit_points>=14`: 26 (common 23; game, my cut 14 + partner's shown min 12)
- `rebids.bid:842` 4x `suit_points>=19`: 26 (common 23; game, my cut 19 + partner's shown min 7)
- `rebids.bid:844` 5x `suit_points>=20`: 26 (common 23; game, my cut 20 + partner's shown min 6)
- `rebids.bid:846` 3N `hcp>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:858` 3N `hcp>=16`: 22 (common 23; game, my cut 16 + partner's shown min 6)
- `rebids.bid:867` 3N `hcp>=14`: 18 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:868` 4y `suit_points>=14`: 18 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:871` 4x `hcp>=14`: 18 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:878` 4x `hcp>=14`: 18 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:898` 4M `tp(M)>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:960` 4M `points>=24-partner.points.min`: 24 (common 25; game, combined vs partner's min)
- `rebids.bid:1175` 3N `hcp>=19`: 21 (common 23; game, my cut 19 + partner's shown min 2)
- `rebids.bid:1207` 3N `hcp>=19`: 25 (common 23; game, my cut 19 + partner's shown min 6)
- `rebids.bid:1339` 3N `hcp>=17`: 19 (common 23; game, my cut 17 + partner's shown min 2)
- `rebids.bid:1406` 3N `hcp>=16`: 19 (common 23; game, my cut 16 + partner's shown min 3)
- `rebids.bid:1410` 4x `hcp+length_points>=17`: 20 (common 23; game, my cut 17 + partner's shown min 3)
- `rebids.bid:1412` 5x `hcp>=18`: 21 (common 23; game, my cut 18 + partner's shown min 3)
- `rebids.bid:1900` 5D `points>=15`: 25 (common 23; game, accepts from a wide range (10-15): my cut 15 + partner's shown min 10)
- `rebids.bid:1931` 3N `points>=18`: 24 (common 23; game, my cut 18 + partner's shown min 6)
- `responder-rebids.bid:164` 3N `points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:205` 4M `tp(M)>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:207` 3N `points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:231` 4y `points>=13`: 30 (common 23; game, my cut 13 + partner's shown min 17)
- `responder-rebids.bid:245` 3N `points>=13`: 30 (common 23; game, my cut 13 + partner's shown min 17)
- `responder-rebids.bid:247` 3N `points>=11`: 28 (common 23; game, my cut 11 + partner's shown min 17)
- `responder-rebids.bid:266` 4M `points>=8`: 22 (common 23; game, my cut 8 + partner's shown min 14)
- `responder-rebids.bid:270` 3N `points>=8`: 19 (common 23; game, my cut 8 + partner's shown min 11)
- `responder-rebids.bid:273` 4M `points>=9`: 20 (common 23; game, my cut 9 + partner's shown min 11)
- `responder-rebids.bid:293` 3N `points>=7`: 25 (common 23; game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:295` 4M `points>=7`: 25 (common 23; game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:297` 4M `tp(M)>=7`: 25 (common 23; game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:461` 4M `points>=8`: 22 (common 23; game, my cut 8 + partner's shown min 14)
- `responder-rebids.bid:465` 3N `points>=7`: 25 (common 23; game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:561` 3N `hcp>=15`: 26 (common 23; game, my cut 15 + partner's shown min 11)
- `responder-rebids.bid:599` 4x `suit_points>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:602` 3N `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:614` cheapest(C) `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:620` cheapest(D) `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:626` cheapest(H) `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:632` cheapest(S) `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:638` cheapest(y) `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:642` 5x `points>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:647` 4M `tp(M)>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:649` 3N `points>=10`: 20 (common 23; game, my cut 10 + partner's shown min 10)
- `responder-rebids.bid:656` 4M `tp(M)>=11`: 26 (common 23; game, accepts from a wide range (12-25): my cut 11 + partner's shown min 15)
- `responder-rebids.bid:666` 3N `points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:669` 4y `points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:672` 4x `points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:690` 3N `points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:726` 4M `points>=11`: 25 (common 23; game, my cut 11 + partner's shown min 14)
- `responder-rebids.bid:813` 3N `hcp+length_points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:841` 3N `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:843` 4x `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:1058` 3N `hcp>=7`: 25 (common 23; game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:1091` 3N `points>=7`: 24 (common 23; game, my cut 7 + partner's shown min 17)
- `responder-rebids.bid:1095` 4z `points>=7`: 24 (common 23; game, my cut 7 + partner's shown min 17)
- `responder-rebids.bid:1289` 3N `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:1311` 3N `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:1334` 3N `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:1372` 3N `hcp>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:1434` 4S `tp(S)>=8`: 19 (common 23; game, my cut 8 + partner's shown min 11)
- `responder-rebids.bid:1440` 3N `hcp>=9`: 20 (common 23; game, my cut 9 + partner's shown min 11)
- `responder-rebids.bid:1530` 4y `tp(y)>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:1532` 3N `points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responder-rebids.bid:1537` 3N `points>=13`: 25 (common 23; game, my cut 13 + partner's shown min 12)
- `responder-rebids.bid:1540` 4y `points>=13`: 25 (common 23; game, my cut 13 + partner's shown min 12)
- `responder-rebids.bid:1613` 4x `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responder-rebids.bid:1617` 5x `hcp>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `responses.bid:249` 2C `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responses.bid:249` 2C `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responses.bid:257` 2D `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responses.bid:257` 2D `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responses.bid:315` 2C `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responses.bid:315` 2C `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responses.bid:323` 2D `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responses.bid:323` 2D `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `responses.bid:331` 2H `hcp>=12`: 22 (common 23; game, my cut 12 + partner's shown min 10)
- `responses.bid:331` 2H `hcp>=11`: 21 (common 23; game, my cut 11 + partner's shown min 10)
- `strong-openings.bid:153` 3N `hcp>=24`: 24 (common 23; game, my cut 24 + partner's shown min 0)
- `strong-openings.bid:384` 3N `hcp>=3`: 22 (common 23; game, my cut 3 + partner's shown min 19)
- `weak-two-responses.bid:89` 4x `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:89` 4x `hcp>=18`: 22 (common 23; game, my cut 18 + partner's shown min 4)
- `weak-two-responses.bid:98` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:146` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:149` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:152` 4H `hcp>=10`: 14 (common 23; game, my cut 10 + partner's shown min 4)
- `weak-two-responses.bid:155` 4S `hcp>=10`: 14 (common 23; game, my cut 10 + partner's shown min 4)
- `weak-two-responses.bid:175` 4x `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:177` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:182` 5y `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:200` 4y `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:203` 4x `hcp>=20`: 24 (common 23; game, my cut 20 + partner's shown min 4)
- `weak-two-responses.bid:205` 3N `hcp>=20`: 24 (common 23; game, my cut 20 + partner's shown min 4)
- `weak-two-responses.bid:255` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:300` 4x `tp(x)>=18`: 22 (common 23; game, my cut 18 + partner's shown min 4)
- `weak-two-responses.bid:303` 3N `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:342` 4y `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:346` 4y `hcp>=16`: 20 (common 23; game, my cut 16 + partner's shown min 4)
- `weak-two-responses.bid:348` 4x `hcp>=17`: 21 (common 23; game, my cut 17 + partner's shown min 4)
- `weak-two-responses.bid:350` 3N `hcp>=17`: 21 (common 23; game, my cut 17 + partner's shown min 4)
- `advances.bid:404` 4y `hcp+length_points>=10`: 21 (common 23; game, accepts from a wide range (0-11): my cut 10 + partner's shown min 11)
- `after-interference.bid:885` 4x `hcp+length_points>=14`: 21 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 7)
- `after-interference.bid:891` 3N `hcp>=14`: 21 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 7)
- `two-suited-overcalls.bid:825` 3N `hcp>=13`: 29 (common 23; game, accepts from a wide range (6-14): my cut 13 + partner's shown min 16)
- `two-suited-overcalls.bid:998` 3N `hcp>=14`: 25 (common 23; game, accepts from a wide range (10-21): my cut 14 + partner's shown min 11)
- `one-nt.bid:228` 3N `hcp>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `one-nt.bid:228` 3N `points>=24-partner.hcp.min`: 24 (common 25; game, combined vs partner's min)
- `reverse-flannery.bid:74` 4S `hcp+partner.hcp.min>=23`: 23 (common 25; game, combined vs partner's min)
- `reverse-flannery.bid:76` 4H `hcp+partner.hcp.min>=23`: 23 (common 25; game, combined vs partner's min)
- `reverse-flannery.bid:78` 3N `hcp+partner.hcp.min>=23`: 23 (common 25; game, combined vs partner's min)
- `blackwood.bid:210` 7trump `hcp+partner.hcp.min>=33`: 33 (common 37; grand, combined vs partner's min)
- `gerber.bid:191` 7N `points+partner.hcp.min>=35`: 35 (common 37; grand, combined vs partner's min)
- `rkcb-1430.bid:320` 7t `hcp+partner.hcp.min>=33`: 33 (common 37; grand, combined vs partner's min)
- `jacoby-transfers.bid:293` 4H `hcp>=25-partner.hcp.max`: 24 (common 22; invite, combined vs partner's max, width 1)
- `jacoby-transfers.bid:296` 4S `hcp>=25-partner.hcp.max`: 25 (common 22; invite, combined vs partner's max, width 0)
- `stayman.bid:119` 2S `hcp>=23-partner.hcp.min`: 23 (common 22; invite, combined vs partner's min)
- `jacoby-transfers.bid:224`  `points>=31-partner.suit_points.min`: 31 (common 25; other, combined vs partner's min)
- `rkcb-1430.bid:357`  `hcp+partner.hcp.min>=33`: 33 (common 25; other, combined vs partner's min)
- `slam-entry.bid:249`  `hcp+partner.hcp.min>=30`: 30 (common 25; other, combined vs partner's min)
- `responder-rebids.bid:870` P `hcp>=8`: 20 (common 10; signoff floor (the next band), my cut 8 + partner's shown min 12)
- `blackwood.bid:113` 4N `hcp+partner.hcp.min>=30`: 30 (common 31; slam, combined vs partner's min)
- `blackwood.bid:119` 4N `hcp+partner.hcp.min>=30`: 30 (common 31; slam, combined vs partner's min)
- `gerber.bid:55` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `gerber.bid:77` 4C `hcp>=29-partner.hcp.min`: 29 (common 31; slam, combined vs partner's min)
- `gerber.bid:110` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `gerber.bid:123` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `gerber.bid:141` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `gerber.bid:150` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `jacoby-transfers.bid:171` 6M `points>=32-partner.points.min`: 32 (common 33; slam, combined vs partner's min)
- `jacoby-transfers.bid:174` 6M `points>=32-partner.points.min`: 32 (common 33; slam, combined vs partner's min)
- `jacoby-transfers.bid:177` 6M `tp(M)>=32-partner.points.min`: 32 (common 33; slam, combined vs partner's min)
- `jacoby-transfers.bid:178` 6N `points>=32-partner.points.min`: 32 (common 33; slam, combined vs partner's min)
- `jacoby-transfers.bid:201` 6N `points+partner.hcp.min>=34`: 34 (common 33; slam, combined vs partner's min)
- `minor-suit-stayman.bid:111` 6N `hcp>=33-partner.hcp.min`: 33 (common 31; slam, combined vs partner's min)
- `pick-a-slam.bid:25` 5N `hcp+partner.hcp.min>=30`: 30 (common 31; slam, combined vs partner's min)
- `smolen.bid:71` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `stayman.bid:211` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `stayman.bid:279` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `rebids.bid:1816` 4N `tp(w)+partner.hcp.min>=29`: 29 (common 33; slam, combined vs partner's min)
- `rebids.bid:1822` 4N `points+partner.hcp.min>=30`: 30 (common 33; slam, combined vs partner's min)
- `rebids.bid:1848` 4N `tp(w)+partner.hcp.min>=29`: 29 (common 33; slam, combined vs partner's min)
- `rebids.bid:1854` 4N `points+partner.hcp.min>=30`: 30 (common 33; slam, combined vs partner's min)
- `responder-rebids.bid:703` 6N `hcp>=21`: 32 (common 16; slam, my cut 21 + partner's shown min 11)
- `responder-rebids.bid:1190` 4N `hcp+partner.points.min>=32`: 32 (common 33; slam, combined vs partner's min)
- `responder-rebids.bid:1196` 4N `hcp+partner.points.min>=32`: 32 (common 33; slam, combined vs partner's min)
- `responder-rebids.bid:1236` 4N `hcp+partner.points.min>=32`: 32 (common 33; slam, combined vs partner's min)
- `responder-rebids.bid:1242` 4N `hcp+partner.points.min>=32`: 32 (common 33; slam, combined vs partner's min)
- `responder-rebids.bid:1668` 6N `hcp+partner.hcp.min>=34`: 34 (common 31; slam, combined vs partner's min)
- `strong-openings.bid:309` 6N `hcp+partner.hcp.min>=33`: 33 (common 31; slam, combined vs partner's min)
- `strong-openings.bid:337` 6N `hcp>=25`: 33 (common 16; slam, my cut 25 + partner's shown min 8)
- `weak-two-responses.bid:530` 6N `hcp+partner.hcp.min>=33`: 33 (common 31; slam, combined vs partner's min)
- `one-nt.bid:147` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `one-nt.bid:386` 6N `points>=32-partner.points.min`: 32 (common 33; slam, combined vs partner's min)
- `one-nt.bid:392` 6N `hcp>=33-partner.hcp.min`: 33 (common 31; slam, combined vs partner's min)
- `two-nt-minors.bid:81` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-minors.bid:85` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-minors.bid:86` 6C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-minors.bid:87` 6D `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:108` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:222` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:258` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:270` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:280` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:284` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:294` 4C `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `two-nt-responses.bid:298` 6N `points>=32-partner.hcp.min`: 32 (common 33; slam, combined vs partner's min)
- `over-3nt.bid:46` 6N `hcp+partner.hcp.min>=34`: 34 (common 31; slam, combined vs partner's min)
- `over-3nt.bid:94` 6N `hcp+partner.hcp.min>=34`: 34 (common 31; slam, combined vs partner's min)
- `over-3nt.bid:109` 6N `hcp+partner.hcp.min>=34`: 34 (common 31; slam, combined vs partner's min)
- `over-3nt.bid:159` 6N `hcp+partner.hcp.min>=33`: 33 (common 31; slam, combined vs partner's min)
- `rkcb-1430.bid:129` 4N `hcp+partner.hcp.min>=30`: 30 (common 31; slam, combined vs partner's min)
- `rkcb-1430.bid:135` 4N `hcp+partner.hcp.min>=30`: 30 (common 31; slam, combined vs partner's min)
- `slam-entry.bid:397` 6N `hcp+partner.hcp.min>=33`: 33 (common 31; slam, combined vs partner's min)
- `jacoby-transfers.bid:204` 4N `points+partner.hcp.min>=32`: 32 (common 31; slam_invite, combined vs partner's min)
- `splinters.bid:79` 4x `tp(M)>=13`: 23 (common 25; slam_invite, my cut 13 + partner's shown min 10)
- `splinters.bid:86` 4x `tp(M)>=13`: 23 (common 25; slam_invite, my cut 13 + partner's shown min 10)
- `splinters.bid:158` 4H `hcp+length_points-wasted_hcp>=14`: 24 (common 25; slam_invite, my cut 14 + partner's shown min 10)
- `splinters.bid:200` 4M `hcp+length_points-wasted_hcp>=14`: 24 (common 25; slam_invite, my cut 14 + partner's shown min 10)
- `splinters.bid:246` 4H `tp(H)-wasted_hcp>=11`: 27 (common 25; slam_invite, my cut 11 + partner's shown min 16)
- `splinters.bid:288` 4M `tp(M)-wasted_hcp>=11`: 27 (common 25; slam_invite, my cut 11 + partner's shown min 16)
- `splinters.bid:359` 4H `hcp+length_points-wasted_hcp>=16`: 30 (common 25; slam_invite, my cut 16 + partner's shown min 14)
- `splinters.bid:413` 4y `tp(M)>=18`: 29 (common 25; slam_invite, my cut 18 + partner's shown min 11)
- `splinters.bid:420` 4H `tp(H)-wasted_hcp>=15`: 26 (common 25; slam_invite, my cut 15 + partner's shown min 11)
- `splinters.bid:462` 4M `tp(M)-wasted_hcp>=15`: 26 (common 25; slam_invite, my cut 15 + partner's shown min 11)
- `splinters.bid:510` 4y `hcp=11`: 21 (common 26; slam_invite, my cut 11 + partner's shown min 10)
- `splinters.bid:510` 4y `hcp>=12`: 22 (common 26; slam_invite, my cut 12 + partner's shown min 10)
- `texas-transfers.bid:80` 4D `points>=25-partner.points.min`: 25 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:85` 4D `suit_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:90` 4D `hcp+length_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:95` 4H `points>=25-partner.points.min`: 25 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:100` 4H `suit_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:105` 4H `hcp+length_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:125` 4C `points>=25-partner.points.min`: 25 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:130` 4C `suit_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:135` 4C `hcp+length_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:140` 4D `points>=25-partner.points.min`: 25 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:145` 4D `suit_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `texas-transfers.bid:150` 4D `hcp+length_points>=33-partner.points.min`: 33 (common 31; slam_invite, combined vs partner's min)
- `fit.bid:53`  `hcp+partner.hcp.min>=32`: 32 (common 31; slam_invite, combined vs partner's min)
- `responder-rebids.bid:590` 4M `tp(M)>=11`: 21 (common 25; slam_invite, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:1672` 4N `hcp+partner.hcp.min>=32`: 32 (common 31; slam_invite, combined vs partner's min)
- `strong-openings.bid:307` 4N `hcp+partner.hcp.min>=30`: 30 (common 31; slam_invite, combined vs partner's min)
- `two-way-nmf.bid:35` 3y `points+partner.hcp.min>=28`: 28 (common 31; slam_invite, combined vs partner's min)
- `weak-two-responses.bid:434`  `hcp+partner.hcp.min>=33`: 33 (common 31; slam_invite, combined vs partner's min)
- `weak-two-responses.bid:475` 3S `hcp+partner.hcp.min>=27`: 27 (common 31; slam_invite, combined vs partner's min)
- `weak-two-responses.bid:479` 3H `hcp+partner.hcp.min>=27`: 27 (common 31; slam_invite, combined vs partner's min)
- `over-3nt.bid:50` 4N `hcp+partner.hcp.min>=32`: 32 (common 31; slam_invite, combined vs partner's min)
- `inverted-minors.bid:72` 3C `hcp<=10`: 22 (common 23; stops below game, accepts from a wide range (10-22): my cut 11 + partner's shown min 11)
- `inverted-minors.bid:73` P `hcp<=10`: 22 (common 23; stops below game, accepts from a wide range (10-22): my cut 11 + partner's shown min 11)
- `inverted-minors.bid:128` 3D `hcp<=10`: 22 (common 23; stops below game, accepts from a wide range (10-22): my cut 11 + partner's shown min 11)
- `inverted-minors.bid:129` P `hcp<=10`: 22 (common 23; stops below game, accepts from a wide range (10-22): my cut 11 + partner's shown min 11)
- `jacoby-transfers.bid:286` 3H `points<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `jacoby-transfers.bid:288` 3S `points<=22-partner.hcp.min`: 23 (common 25; stops below game, combined vs partner's min)
- `jacoby-transfers.bid:294` P `hcp<=24-partner.hcp.max`: 24 (common 25; stops below game, combined vs partner's max, width 1)
- `splinters.bid:510` 4y `hcp<=15`: 26 (common 23; stops below game, my cut 16 + partner's shown min 10)
- `stayman.bid:181` 3H `hcp<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:181` 3H `hcp<=25-partner.hcp.min`: 26 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:185` 3H `hcp<=21-partner.hcp.min`: 22 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:185` 3H `hcp<=22-partner.hcp.min`: 23 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:185` 3H `hcp<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:200` 3S `hcp<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:200` 3S `hcp<=25-partner.hcp.min`: 26 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:204` 3S `hcp<=21-partner.hcp.min`: 22 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:204` 3S `hcp<=22-partner.hcp.min`: 23 (common 25; stops below game, combined vs partner's min)
- `stayman.bid:204` 3S `hcp<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `rebids.bid:322` P `suit_points<=15`: 22 (common 23; stops below game, accepts from a wide range (10-21): my cut 16 + partner's shown min 6)
- `rebids.bid:325` P `hcp<=17`: 24 (common 23; stops below game, my cut 18 + partner's shown min 6)
- `rebids.bid:409` 3N `hcp<=21`: 28 (common 23; stops below game, my cut 22 + partner's shown min 6)
- `rebids.bid:455` 3N `hcp<=21`: 28 (common 23; stops below game, my cut 22 + partner's shown min 6)
- `rebids.bid:569` P `hcp<=15`: 22 (common 23; stops below game, accepts from a wide range (10-21): my cut 16 + partner's shown min 6)
- `rebids.bid:569` P `hcp<=13`: 20 (common 23; stops below game, accepts from a wide range (10-21): my cut 14 + partner's shown min 6)
- `rebids.bid:604` P `hcp<=13`: 19 (common 23; stops below game, accepts from a wide range (10-21): my cut 14 + partner's shown min 5)
- `rebids.bid:848` P `suit_points<=19`: 26 (common 23; stops below game, accepts from a wide range (15-21): my cut 20 + partner's shown min 6)
- `rebids.bid:862` P `hcp<=13`: 18 (common 23; stops below game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:886` 3x `hcp<=13`: 18 (common 23; stops below game, accepts from a wide range (10-21): my cut 14 + partner's shown min 4)
- `rebids.bid:962` 3M `points<=23-partner.points.min`: 24 (common 25; stops below game, combined vs partner's min)
- `rebids.bid:963` P `points<=23-partner.points.min`: 24 (common 25; stops below game, combined vs partner's min)
- `responder-rebids.bid:219` P `points<=10`: 28 (common 23; stops below game, my cut 11 + partner's shown min 17)
- `responder-rebids.bid:268` P `points<=8`: 20 (common 23; stops below game, my cut 9 + partner's shown min 11)
- `responder-rebids.bid:291` P `points<=6`: 25 (common 23; stops below game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:409` 2D `hcp<=10`: 21 (common 23; stops below game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:415` 2H `hcp<=10`: 21 (common 23; stops below game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:421` 2H `hcp<=9`: 20 (common 23; stops below game, my cut 10 + partner's shown min 10)
- `responder-rebids.bid:446` P `hcp<=10`: 22 (common 23; stops below game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:463` P `points<=6`: 25 (common 23; stops below game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:494` P `points<=6`: 25 (common 23; stops below game, accepts from a wide range (6-12): my cut 7 + partner's shown min 18)
- `responder-rebids.bid:575` P `suit_points<=12`: 24 (common 23; stops below game, accepts from a wide range (15-29): my cut 13 + partner's shown min 11)
- `responder-rebids.bid:590` 4M `tp(M)<=15`: 26 (common 23; stops below game, my cut 16 + partner's shown min 10)
- `responder-rebids.bid:656` 4M `points<=12`: 28 (common 23; stops below game, accepts from a wide range (12-25): my cut 13 + partner's shown min 15)
- `responder-rebids.bid:1059` P `hcp<=6`: 25 (common 23; stops below game, my cut 7 + partner's shown min 18)
- `responder-rebids.bid:1089` P `points<=6`: 24 (common 23; stops below game, my cut 7 + partner's shown min 17)
- `responder-rebids.bid:1302` P `hcp<=10`: 21 (common 23; stops below game, my cut 11 + partner's shown min 10)
- `responder-rebids.bid:1394` P `hcp<=10`: 22 (common 23; stops below game, my cut 11 + partner's shown min 11)
- `responder-rebids.bid:1573` P `points<=10`: 21 (common 23; stops below game, accepts from a wide range (2-7): my cut 11 + partner's shown min 10)
- `weak-two-responses.bid:115` P `hcp<=19`: 24 (common 23; stops below game, my cut 20 + partner's shown min 4)
- `weak-two-responses.bid:115` P `hcp+length_points<=14`: 19 (common 23; stops below game, my cut 15 + partner's shown min 4)
- `weak-two-responses.bid:117` P `hcp<=19`: 24 (common 23; stops below game, my cut 20 + partner's shown min 4)
- `weak-two-responses.bid:152` 4H `hcp<=13`: 18 (common 23; stops below game, my cut 14 + partner's shown min 4)
- `weak-two-responses.bid:155` 4S `hcp<=13`: 18 (common 23; stops below game, my cut 14 + partner's shown min 4)
- `weak-two-responses.bid:207` P `hcp<=19`: 24 (common 23; stops below game, my cut 20 + partner's shown min 4)
- `advances.bid:400` P `hcp+length_points<=14`: 15 (common 23; stops below game, accepts from a wide range (7-16): my cut 15 + partner's shown min 0)
- `after-interference.bid:903` cheapest(x) `hcp+length_points<=13`: 21 (common 23; stops below game, accepts from a wide range (10-21): my cut 14 + partner's shown min 7)
- `after-interference.bid:903` cheapest(x) `hcp+length_points<=16`: 24 (common 23; stops below game, accepts from a wide range (10-21): my cut 17 + partner's shown min 7)
- `balancing.bid:236` P `hcp<=13`: 14 (common 23; stops below game, accepts from a wide range (7-30): my cut 14 + partner's shown min 0)
- `balancing.bid:268` P `hcp<=13`: 14 (common 23; stops below game, accepts from a wide range (7-30): my cut 14 + partner's shown min 0)
- `vs-preempts.bid:467` P `hcp<=16`: 17 (common 23; stops below game, accepts from a wide range (11-36): my cut 17 + partner's shown min 0)
- `jacoby-2nt.bid:29` 4M `hcp<=14`: 21 (common 23; stops below game, accepts from a wide range (10-21): my cut 15 + partner's shown min 6)
- `one-nt.bid:237` 2N `hcp<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `one-nt.bid:237` 2N `points<=23-partner.hcp.min`: 24 (common 25; stops below game, combined vs partner's min)
- `gerber.bid:194` 5C `points+partner.hcp.min<=34`: 35 (common 33; stops below slam, combined vs partner's min)
- `jacoby-transfers.bid:177` 6M `points<=31-partner.points.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `jacoby-transfers.bid:179` P `points<=31-partner.points.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `jacoby-transfers.bid:204` 4N `points+partner.hcp.min<=33`: 34 (common 33; stops below slam, combined vs partner's min)
- `stayman.bid:214` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `stayman.bid:282` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `rebids.bid:636` 3N `points+partner.points.min<=30`: 31 (common 33; stops below slam, combined vs partner's min)
- `rebids.bid:661` 3M `points+partner.points.min<=30`: 31 (common 33; stops below slam, combined vs partner's min)
- `responder-rebids.bid:293` 3N `hcp+partner.hcp.min<=31`: 32 (common 33; stops below slam, combined vs partner's min)
- `one-nt.bid:150` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `one-nt.bid:209` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `one-nt.bid:388` P `points<=31-partner.points.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-minors.bid:88` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:105` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:225` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:259` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:271` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:285` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `two-nt-responses.bid:299` 4N `points<=31-partner.hcp.min`: 32 (common 33; stops below slam, combined vs partner's min)
- `over-3nt.bid:135` 4N `points+partner.points.max<=36`: 29 (common 33; stops below slam, combined vs partner's max, width 8)
- `over-3nt.bid:145` 4N `points+partner.points.max<=36`: 31 (common 33; stops below slam, combined vs partner's max, width 6)

</details>

### P3g. Contested game: the strength band after interference: 188 bounds

- **Replaces the literals with:** The same band as P1, read with partner's range as the contested auction has shown it (`strength>=game` after they bid).
- **State:** No new term: P1 once knowledge reads contested auctions well enough (heard meanings, free bids).
- **Modules:** two-suited-overcalls 60, after-interference 29, rubensohl 21, nt-interference 20, vs-preempts 16, transfers-after-double 8, advances 7, vs-1nt 7, takeout-double 7, balancing 4 ...
- **Examples:**
  - `rules/competitive/two-suited-overcalls.bid:318` after `(1m) P (2m) 3m (P)`: 4H "Game in hearts: four-card support, or three and 10+", `hcp>=10`
  - `rules/competitive/after-interference.bid:204` after `1x (1y)`: 3N "13+ total points, balanced, a stopper in {y}", `hcp+length_points>=13`
  - `rules/competitive/rubensohl.bid:80` after `1N (2D)`: 3N "Game with a stopper in diamonds", `hcp>=10`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| game | my cut + partner's shown min | `hcp` | floor | 116 | 63 | 23 | 15 | 48 | 13: 1, 15: 2, 16: 4, 17: 3, 18: 11, 19: 5, 20: 1, 22: 3, 23: 15, 24: 9, 25: 9 |
| game | my cut + partner's shown min | `pts` | floor | 52 | 38 | 23 | 10 | 28 | 15: 1, 17: 2, 18: 4, 19: 2, 20: 2, 22: 3, 23: 10, 24: 9, 25: 4, 26: 1 |
| stops (range not placed) | my cut + partner's shown min | `hcp` | top | 9 | 0 | None | 0 | 0 |  |
| stops below game | my cut + partner's shown min | `pts` | top | 4 | 4 | 5 | 2 | 2 | 5: 2, 25: 2 |
| stops (range not placed) | my cut + partner's shown min | `pts` | top | 3 | 0 | None | 0 | 0 |  |
| stops below game | my cut + partner's shown min | `hcp` | top | 2 | 2 | 26 | 1 | 1 | 24: 1, 26: 1 |
| slam_invite | my cut + partner's shown min | `hcp` | floor | 1 | 0 | None | 0 | 0 |  |
| invite | my cut + partner's shown min | `pts` | floor | 1 | 0 | None | 0 | 0 |  |

<details><summary>79 outliers (file:line, value against the common value)</summary>

- `advances.bid:250` 4y `hcp+length_points>=11`: 15 (common 23; game, my cut 11 + partner's shown min 4)
- `advances.bid:266` 4y `hcp+length_points>=13`: 17 (common 23; game, my cut 13 + partner's shown min 4)
- `advances.bid:278` 3N `hcp+length_points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `advances.bid:395` 4y `hcp+length_points>=17`: 17 (common 23; game, my cut 17 + partner's shown min 0)
- `advances.bid:409` 4y `hcp+length_points>=15`: 18 (common 23; game, my cut 15 + partner's shown min 3)
- `advances.bid:412` 4y `hcp+length_points>=18`: 18 (common 23; game, my cut 18 + partner's shown min 0)
- `after-interference.bid:235` 3N `hcp+length_points>=13`: 25 (common 23; game, my cut 13 + partner's shown min 12)
- `after-interference.bid:237` 5x `hcp+length_points>=14`: 26 (common 23; game, my cut 14 + partner's shown min 12)
- `after-interference.bid:625` 4H `hcp>=8`: 18 (common 23; game, my cut 8 + partner's shown min 10)
- `after-interference.bid:629` 4S `hcp>=8`: 18 (common 23; game, my cut 8 + partner's shown min 10)
- `after-interference.bid:633` 5C `hcp>=8`: 18 (common 23; game, my cut 8 + partner's shown min 10)
- `after-interference.bid:637` 5D `hcp>=8`: 18 (common 23; game, my cut 8 + partner's shown min 10)
- `after-interference.bid:826` 4S `tp(S)>=19`: 24 (common 23; game, my cut 19 + partner's shown min 5)
- `after-interference.bid:829` 4H `tp(H)>=19`: 24 (common 23; game, my cut 19 + partner's shown min 5)
- `after-interference.bid:863` 3N `hcp>=17`: 22 (common 23; game, my cut 17 + partner's shown min 5)
- `after-interference.bid:912` 5x `hcp+length_points>=14`: 24 (common 23; game, my cut 14 + partner's shown min 10)
- `after-interference.bid:957` 4S `tp(S)>=19`: 24 (common 23; game, my cut 19 + partner's shown min 5)
- `after-interference.bid:961` 4H `tp(H)>=19`: 24 (common 23; game, my cut 19 + partner's shown min 5)
- `after-interference.bid:1047` 3N `hcp>=18`: 18 (common 23; game, my cut 18 + partner's shown min 0)
- `balancing.bid:210` 3N `hcp>=15`: 22 (common 23; game, my cut 15 + partner's shown min 7)
- `balancing.bid:243` 4y `hcp+length_points>=19`: 19 (common 23; game, my cut 19 + partner's shown min 0)
- `balancing.bid:312` 3N `hcp>=13`: 13 (common 23; game, my cut 13 + partner's shown min 0)
- `balancing.bid:439` 3N `hcp>=14`: 22 (common 23; game, my cut 14 + partner's shown min 8)
- `overcalls.bid:145` 3N `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `overcalls.bid:159` 3N `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `takeout-double.bid:225` 4H `hcp+length_points>=18`: 18 (common 23; game, my cut 18 + partner's shown min 0)
- `takeout-double.bid:230` 4S `hcp+length_points>=18`: 18 (common 23; game, my cut 18 + partner's shown min 0)
- `takeout-double.bid:749` 4S `hcp+length_points>=11`: 24 (common 23; game, my cut 11 + partner's shown min 13)
- `takeout-double.bid:753` 4H `hcp+length_points>=11`: 24 (common 23; game, my cut 11 + partner's shown min 13)
- `takeout-double.bid:757` 3N `hcp>=11`: 24 (common 23; game, my cut 11 + partner's shown min 13)
- `their-1nt-overcall.bid:111` 5z `hcp>=19`: 20 (common 23; game, my cut 19 + partner's shown min 1)
- `two-suited-overcalls.bid:318` 4H `hcp>=10`: 15 (common 23; game, my cut 10 + partner's shown min 5)
- `two-suited-overcalls.bid:320` 4S `hcp>=10`: 15 (common 23; game, my cut 10 + partner's shown min 5)
- `two-suited-overcalls.bid:322` 3N `hcp>=13`: 18 (common 23; game, my cut 13 + partner's shown min 5)
- `two-suited-overcalls.bid:335` 4y `hcp>=16`: 16 (common 23; game, my cut 16 + partner's shown min 0)
- `two-suited-overcalls.bid:346` 5C `hcp>=12`: 18 (common 23; game, my cut 12 + partner's shown min 6)
- `two-suited-overcalls.bid:347` 5D `hcp>=12`: 18 (common 23; game, my cut 12 + partner's shown min 6)
- `two-suited-overcalls.bid:354` 4H `hcp>=10`: 16 (common 23; game, my cut 10 + partner's shown min 6)
- `two-suited-overcalls.bid:361` 4H `hcp>=10`: 16 (common 23; game, my cut 10 + partner's shown min 6)
- `two-suited-overcalls.bid:368` 4y `hcp>=16`: 16 (common 23; game, my cut 16 + partner's shown min 0)
- `two-suited-overcalls.bid:702` 5C `hcp>=12`: 18 (common 23; game, my cut 12 + partner's shown min 6)
- `two-suited-overcalls.bid:703` 5D `hcp>=12`: 18 (common 23; game, my cut 12 + partner's shown min 6)
- `two-suited-overcalls.bid:704` 3N `hcp>=13`: 19 (common 23; game, my cut 13 + partner's shown min 6)
- `two-suited-overcalls.bid:718` 3N `hcp>=13`: 19 (common 23; game, my cut 13 + partner's shown min 6)
- `two-suited-overcalls.bid:732` 3N `hcp>=13`: 19 (common 23; game, my cut 13 + partner's shown min 6)
- `two-suited-overcalls.bid:994` 4M `hcp+length_points>=17`: 19 (common 23; game, my cut 17 + partner's shown min 2)
- `two-suited-overcalls.bid:1373` 4H `hcp>=8`: 17 (common 23; game, my cut 8 + partner's shown min 9)
- `two-suited-overcalls.bid:1378` 4S `hcp>=8`: 17 (common 23; game, my cut 8 + partner's shown min 9)
- `two-suited-overcalls.bid:1383` 3N `hcp>=10`: 19 (common 23; game, my cut 10 + partner's shown min 9)
- `vs-preempts.bid:439` 3N `hcp+length_points>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `vs-preempts.bid:439` 3N `hcp+length_points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `vs-preempts.bid:469` 4y `hcp>=17`: 17 (common 23; game, my cut 17 + partner's shown min 0)
- `vs-preempts.bid:473` 3N `hcp>=18`: 18 (common 23; game, my cut 18 + partner's shown min 0)
- `vs-preempts.bid:513` 3N `hcp>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `vs-preempts.bid:534` 4S `hcp+length_points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `vs-preempts.bid:538` 4H `hcp+length_points>=11`: 22 (common 23; game, my cut 11 + partner's shown min 11)
- `vs-preempts.bid:553` 3N `hcp>=19`: 19 (common 23; game, my cut 19 + partner's shown min 0)
- `vs-preempts.bid:575` 3N `hcp>=13`: 24 (common 23; game, my cut 13 + partner's shown min 11)
- `vs-preempts.bid:595` 4y `hcp+length_points>=12`: 20 (common 23; game, my cut 12 + partner's shown min 8)
- `vs-preempts.bid:598` 3N `hcp+length_points>=12`: 20 (common 23; game, my cut 12 + partner's shown min 8)
- `vs-preempts.bid:672` 3N `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `nt-interference.bid:127` 4H `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:130` 4S `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:136` 3N `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:162` 4M `points>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:165` 3N `points>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:172` 3N `points>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:322` 3N `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:327` 3N `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:371` 3N `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:381` 4H `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:384` 4S `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:387` 3N `hcp>=10`: 25 (common 23; game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:405` 3N `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `nt-interference.bid:406` 4H `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `nt-interference.bid:408` 4S `hcp>=9`: 24 (common 23; game, my cut 9 + partner's shown min 15)
- `vs-preempts.bid:677` P `hcp<=8`: 24 (common 26; stops below game, my cut 9 + partner's shown min 15)
- `nt-interference.bid:166` P `points<=9`: 25 (common 5; stops below game, my cut 10 + partner's shown min 15)
- `nt-interference.bid:173` P `points<=9`: 25 (common 5; stops below game, my cut 10 + partner's shown min 15)

</details>

### P2. Position in my own shown range: minimum / maximum: 130 bounds

- **Replaces the literals with:** `minimum` / `maximum` on my shown range (Rick 2026-12-09 d: the top two points, the top one for a three-point range). Accepting or declining partner's try, super-accepts, cooperating.
- **State:** New term. 9 rules disagree with the default today (`*.maximum_top_points` in judgment-audit.md): a behaviour change, listed for the rewrite.
- **Modules:** stayman 19, two-suited-overcalls 11, superaccept-doubleton 11, rebids 11, nt-interference 9, responder-rebids 8, bergen 5, advances 4, rubensohl 4, drury 4 ...
- **Examples:**
  - `conventions/bidding_conventions/stayman/stayman.bid:583` after `1N (P) 2C (P) 2H (P) 3S (P)`: 4H "Minimum: no slam interest", `hcp<=shown.hcp.min+1`
  - `rules/competitive/two-suited-overcalls.bid:684` after `named 2M (any) 2N (any) 3m (any) 4m (any)`: 5m "Accepts: 14+, or 12+ with six of the minor", `hcp>=14`
  - `rules/notrump/superaccept-doubleton.bid:16` after `named 2D (P)`: 2S "Super-accept: 4+ hearts, maximum, doubleton spade", `hcp>=16`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| maximum |  | `hcp` |  | 117 | 8 | default (2; 1 for a 3-point range) | 2 | 6 |  |
| minimum |  | `hcp` |  | 13 | 3 | default (2; 1 for a 3-point range) | 1 | 2 |  |

<details><summary>8 outliers (file:line, value against the common value)</summary>

- `rebids.bid:672` 5m `hcp>=17`: 1 (common 2; maximum, top 1 of my shown 14-17)
- `responder-rebids.bid:718` 4M `hcp>=10`: 1 (common 2; maximum, top 1 of my shown 6-10)
- `nt-interference.bid:169` 4M `hcp>=16`: 2 (common 1; maximum, top 2 of my shown 15-17)
- `nt-interference.bid:170` P `hcp<=15`: 2 (common 1; maximum, top 2 of my shown 15-17)
- `over-3nt.bid:170` 6N `hcp>=16`: 2 (common 1; maximum, top 2 of my shown 15-17)
- `over-3nt.bid:172` P `hcp<=15`: 2 (common 1; maximum, top 2 of my shown 15-17)
- `stayman.bid:583` 4H `hcp<=shown.hcp.min+1`: 2 (common 1; minimum, relative to my shown range)
- `stayman.bid:593` 4S `hcp<=shown.hcp.min+1`: 2 (common 1; minimum, relative to my shown range)

</details>

### P3. Fit-based competing level (LoTT, we.compete): 122 bounds

- **Replaces the literals with:** `we.compete(x)`: compete to `safe_level(x)` (exists: LoTT from our known fit) when the strength band allows, pass otherwise; free bids and passes after interference.
- **State:** `safe_level(x)` exists; `we.compete` is new (agent 3). The HCP floors in competing rules become the band against partner's range at that level.
- **Modules:** advances 24, two-suited-overcalls 24, lebensohl 11, nt-interference 11, vs-preempts 8, overcalls 7, rubensohl 7, total-tricks 7, after-interference 6, takeout-double 5 ...
- **Examples:**
  - `rules/competitive/advances.bid:117` after `(1x) 1y (P)`: P "Not enough to advance", `hcp+length_points<=11`
  - `rules/competitive/two-suited-overcalls.bid:502` after `named 2m (any)`: cheapest(H) "Competes: three or more hearts, more than spades", `hcp<=12`
  - `conventions/competitive_bidding/lebensohl/lebensohl.bid:82` after `1N (2y)`: 2N "Lebensohl: relays to 3♣, to play three of a long minor", `hcp>=4`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| stops below game | my cut + partner's shown min | `pts` | top | 30 | 30 | 25 | 9 | 21 | 14: 1, 15: 1, 18: 1, 19: 7, 20: 8, 21: 3, 25: 9 |
| compete | my cut + partner's shown min | `hcp` | floor | 21 | 11 | 10 | 4 | 7 | 10: 4, 12: 4, 14: 1, 19: 2 |
| stops (range not placed) | my cut + partner's shown min | `hcp` | top | 21 | 0 | None | 0 | 0 |  |
| compete | my cut + partner's shown min | `pts` | floor | 13 | 13 | 16 | 5 | 8 | 13: 1, 14: 1, 15: 3, 16: 5, 17: 3 |
| signoff floor (the next band) | my cut + partner's shown min | `hcp` | floor | 10 | 9 | 22 | 3 | 6 | 15: 2, 17: 1, 18: 1, 21: 2, 22: 3 |
| stops (range not placed) | my cut + partner's shown min | `pts` | top | 9 | 0 | None | 0 | 0 |  |
| stops below game | my cut + partner's shown min | `hcp` | top | 9 | 9 | 24 | 5 | 4 | 20: 4, 24: 5 |
| other | my cut + partner's shown min | `hcp` | floor | 7 | 4 | 19 | 4 | 0 | 19: 4 |
| game | my cut + partner's shown min | `hcp` | floor | 1 | 0 | None | 0 | 0 |  |
| stops below slam | my cut + partner's shown min | `pts` | top | 1 | 1 | 33 | 1 | 0 | 33: 1 |

<details><summary>46 outliers (file:line, value against the common value)</summary>

- `advances.bid:166` 2y `hcp+length_points>=8`: 15 (common 16; compete, my cut 8 + partner's shown min 7)
- `advances.bid:179` 2y `hcp+length_points>=8`: 15 (common 16; compete, my cut 8 + partner's shown min 7)
- `advances.bid:218` 2y `hcp+length_points>=7`: 14 (common 16; compete, my cut 7 + partner's shown min 7)
- `advances.bid:220` 3y `hcp+length_points>=8`: 15 (common 16; compete, my cut 8 + partner's shown min 7)
- `advances.bid:438` cheapest(H) `hcp>=12`: 12 (common 10; compete, my cut 12 + partner's shown min 0)
- `advances.bid:441` cheapest(D) `hcp>=12`: 12 (common 10; compete, my cut 12 + partner's shown min 0)
- `advances.bid:444` cheapest(C) `hcp>=12`: 12 (common 10; compete, my cut 12 + partner's shown min 0)
- `advances.bid:457` cheapest(y) `hcp>=14`: 14 (common 10; compete, my cut 14 + partner's shown min 0)
- `advances.bid:489` cheapest(z) `hcp+length_points>=6`: 13 (common 16; compete, my cut 6 + partner's shown min 7)
- `after-interference.bid:406` cheapest(x) `hcp+length_points>=7`: 17 (common 16; compete, my cut 7 + partner's shown min 10)
- `after-interference.bid:410` cheapest(x) `hcp+length_points>=7`: 17 (common 16; compete, my cut 7 + partner's shown min 10)
- `two-suited-overcalls.bid:929` 3M `hcp+length_points>=7`: 17 (common 16; compete, my cut 7 + partner's shown min 10)
- `vs-preempts.bid:605` 3y `hcp>=12`: 12 (common 10; compete, my cut 12 + partner's shown min 0)
- `nt-interference.bid:115` 2H `hcp>=4`: 19 (common 10; compete, my cut 4 + partner's shown min 15)
- `nt-interference.bid:117` 2S `hcp>=4`: 19 (common 10; compete, my cut 4 + partner's shown min 15)
- `advances.bid:605` P `hcp>=9`: 21 (common 22; signoff floor (the next band), my cut 9 + partner's shown min 12)
- `after-interference.bid:109` P `hcp>=8`: 18 (common 22; signoff floor (the next band), my cut 8 + partner's shown min 10)
- `overcalls.bid:146` P `hcp>=0`: 15 (common 22; signoff floor (the next band), my cut 0 + partner's shown min 15)
- `overcalls.bid:160` P `hcp>=0`: 15 (common 22; signoff floor (the next band), my cut 0 + partner's shown min 15)
- `takeout-double.bid:315` P `hcp>=5`: 17 (common 22; signoff floor (the next band), my cut 5 + partner's shown min 12)
- `vs-preempts.bid:415` P `hcp>=10`: 21 (common 22; signoff floor (the next band), my cut 10 + partner's shown min 11)
- `advances.bid:117` P `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:166` 2y `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:173` P `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:179` 2y `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:218` 2y `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:220` 3y `hcp+length_points<=6`: 14 (common 25; stops below game, my cut 7 + partner's shown min 7)
- `advances.bid:220` 3y `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:222` P `hcp+length_points<=11`: 19 (common 25; stops below game, my cut 12 + partner's shown min 7)
- `advances.bid:235` P `hcp+length_points<=10`: 15 (common 25; stops below game, my cut 11 + partner's shown min 4)
- `after-interference.bid:406` cheapest(x) `hcp+length_points<=10`: 21 (common 25; stops below game, my cut 11 + partner's shown min 10)
- `after-interference.bid:410` cheapest(x) `hcp+length_points<=10`: 21 (common 25; stops below game, my cut 11 + partner's shown min 10)
- `after-interference.bid:613` P `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `takeout-double.bid:453` P `hcp+length_points<=17`: 18 (common 25; stops below game, my cut 18 + partner's shown min 0)
- `takeout-double.bid:486` P `hcp+length_points<=19`: 20 (common 25; stops below game, my cut 20 + partner's shown min 0)
- `their-1nt-overcall.bid:88` P `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `two-suited-overcalls.bid:849` 3H `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `two-suited-overcalls.bid:868` 3S `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `two-suited-overcalls.bid:887` 3m `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `two-suited-overcalls.bid:929` 3M `hcp+length_points<=10`: 21 (common 25; stops below game, my cut 11 + partner's shown min 10)
- `two-suited-overcalls.bid:970` 3C `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `two-suited-overcalls.bid:983` 3D `hcp+length_points<=9`: 20 (common 25; stops below game, my cut 10 + partner's shown min 10)
- `vs-preempts.bid:543` P `hcp<=8`: 20 (common 24; stops below game, my cut 9 + partner's shown min 11)
- `vs-preempts.bid:561` P `hcp<=8`: 20 (common 24; stops below game, my cut 9 + partner's shown min 11)
- `vs-preempts.bid:563` cheapest(D) `hcp<=8`: 20 (common 24; stops below game, my cut 9 + partner's shown min 11)
- `vs-preempts.bid:566` cheapest(H) `hcp<=8`: 20 (common 24; stops below game, my cut 9 + partner's shown min 11)

</details>

### P7. Agreement ranges that belong on the card: 90 bounds

- **Replaces the literals with:** Card fields: the strength splits between two responses (1M vs 2/1 at 11-13, 2/1 floors), rebid ranges after interference (15-18 doubles), competitive raises' tops.
- **State:** Not judgment: Phase A's agreement work missed them because they sit in `when` gates or on rebids. Card fields (or Phase A tuning keys).
- **Modules:** responses 34, rebids 20, responder-rebids 10, weak-two-responses 6, fit-showing-jumps 4, raptor 4, transfer-walsh 4, bergen 3, advances 2, after-interference 2 ...
- **Examples:**
  - `rules/base/responses.bid:126` after `1D (P)`: 1H "4+ hearts, {resp_min}+ HCP", `hcp<=10`
  - `rules/base/rebids.bid:1235` after `1x (X) 1z (1y)`: X "Strong hand: 18+", `hcp>=18`
  - `rules/base/responder-rebids.bid:943` after `1x (any) 1z (any) P (P)`: cheapest(z) "Competes: six or more {z}", `points>=8`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| responses |  | `hcp` | floor | 17 | 17 | 11 | 6 | 11 | 10: 1, 11: 6, 12: 5, 13: 5 |
| rebids |  | `hcp` | floor | 11 | 11 | 15 | 6 | 5 | 14: 2, 15: 6, 17: 2, 18: 1 |
| rebids |  | `hcp` | top | 9 | 9 | 19 | 7 | 2 | 17: 2, 19: 7 |
| responses |  | `hcp` | top | 7 | 7 | 11 | 3 | 4 | 11: 3, 12: 3, 13: 1 |
| weak-two-responses |  | `hcp` | floor | 6 | 6 | 14 | 3 | 3 | 14: 3, 15: 1, 18: 1, 20: 1 |
| responder-rebids |  | `hcp` | top | 5 | 5 | 10 | 2 | 3 | 10: 2, 11: 1, 12: 1, 13: 1 |
| fit-showing-jumps |  | `hcp` | top | 4 | 4 | 12 | 4 | 0 | 12: 4 |
| raptor |  | `hcp` | floor | 4 | 4 | 10 | 4 | 0 | 10: 4 |
| responder-rebids |  | `points` | floor | 4 | 4 | 11 | 2 | 2 | 8: 1, 10: 1, 11: 2 |
| responses |  | `tp(H)` | floor | 4 | 4 | 13 | 3 | 1 | 11: 1, 13: 3 |
| responses |  | `points` | top | 3 | 3 | 13 | 3 | 0 | 13: 3 |
| responses |  | `tp(S)` | floor | 3 | 3 | 13 | 3 | 0 | 13: 3 |
| advances |  | `hcp` | floor | 2 | 2 | 10 | 1 | 1 | 10: 1, 13: 1 |
| after-interference |  | `hcp` | floor | 2 | 2 | 12 | 2 | 0 | 12: 2 |
| bergen |  | `hcp` | floor | 2 | 2 | 8 | 2 | 0 | 8: 2 |
| transfer-walsh |  | `points` | top | 2 | 2 | 11 | 2 | 0 | 11: 2 |
| transfer-walsh |  | `points` | floor | 2 | 2 | 8 | 2 | 0 | 8: 2 |
| bergen |  | `hcp` | top | 1 | 1 | 4 | 1 | 0 | 4: 1 |
| jump-raises |  | `hcp` | top | 1 | 1 | 4 | 1 | 0 | 4: 1 |
| responder-rebids |  | `hcp` | floor | 1 | 1 | 7 | 1 | 0 | 7: 1 |

<details><summary>32 outliers (file:line, value against the common value)</summary>

- `advances.bid:665`  `hcp>=13`: 13 (common 10; advances, the literal's cut)
- `rebids.bid:1235` X `hcp>=18`: 18 (common 15; rebids, the literal's cut)
- `rebids.bid:1643` X `hcp>=17`: 17 (common 15; rebids, the literal's cut)
- `rebids.bid:1684` X `hcp>=14`: 14 (common 15; rebids, the literal's cut)
- `rebids.bid:1691` X `hcp>=17`: 17 (common 15; rebids, the literal's cut)
- `rebids.bid:1696` X `hcp>=14`: 14 (common 15; rebids, the literal's cut)
- `rebids.bid:1752` cheapest(D) `hcp<=16`: 17 (common 19; rebids, the literal's cut)
- `rebids.bid:1754` cheapest(D) `hcp<=16`: 17 (common 19; rebids, the literal's cut)
- `responder-rebids.bid:943` cheapest(z) `points>=8`: 8 (common 11; responder-rebids, the literal's cut)
- `responder-rebids.bid:946` cheapest(x) `points>=10`: 10 (common 11; responder-rebids, the literal's cut)
- `responder-rebids.bid:1125` cheapest(M) `hcp<=11`: 12 (common 10; responder-rebids, the literal's cut)
- `responder-rebids.bid:1309` 4C `hcp<=10`: 11 (common 10; responder-rebids, the literal's cut)
- `responder-rebids.bid:1410` 3S `hcp<=12`: 13 (common 10; responder-rebids, the literal's cut)
- `responses.bid:126` 1H `hcp<=11`: 12 (common 11; responses, the literal's cut)
- `responses.bid:129` 1S `hcp<=11`: 12 (common 11; responses, the literal's cut)
- `responses.bid:203` 1S `hcp<=12`: 13 (common 11; responses, the literal's cut)
- `responses.bid:203` 1S `hcp<=11`: 12 (common 11; responses, the literal's cut)
- `responses.bid:203` 1S `hcp>=10`: 10 (common 11; responses, the literal's cut)
- `responses.bid:203` 1S `tp(H)>=11`: 11 (common 13; responses, the literal's cut)
- `responses.bid:241` 2C `hcp>=13`: 13 (common 11; responses, the literal's cut)
- `responses.bid:244` 2C `hcp>=12`: 12 (common 11; responses, the literal's cut)
- `responses.bid:251` 2D `hcp>=13`: 13 (common 11; responses, the literal's cut)
- `responses.bid:253` 2D `hcp>=12`: 12 (common 11; responses, the literal's cut)
- `responses.bid:310` 2C `hcp>=13`: 13 (common 11; responses, the literal's cut)
- `responses.bid:310` 2C `hcp>=12`: 12 (common 11; responses, the literal's cut)
- `responses.bid:319` 2D `hcp>=13`: 13 (common 11; responses, the literal's cut)
- `responses.bid:319` 2D `hcp>=12`: 12 (common 11; responses, the literal's cut)
- `responses.bid:327` 2H `hcp>=13`: 13 (common 11; responses, the literal's cut)
- `responses.bid:327` 2H `hcp>=12`: 12 (common 11; responses, the literal's cut)
- `weak-two-responses.bid:77` 2N `hcp>=20`: 20 (common 14; weak-two-responses, the literal's cut)
- `weak-two-responses.bid:77` 2N `hcp>=15`: 15 (common 14; weak-two-responses, the literal's cut)
- `weak-two-responses.bid:77` 2N `hcp>=18`: 18 (common 14; weak-two-responses, the literal's cut)

</details>

### P5. Penalty doubles, sacrifices, defence: 79 bounds

- **Replaces the literals with:** Defensive tricks: my `quick_tricks` (exists) plus partner's shown defence (`partner.quick_tricks` not tracked) and the balance of strength (`we.hcp`); trump tricks over their suit.
- **State:** Rick 12-05: double thresholds come from DD feature studies, so the residue here is a handful of named, measured values (balance of strength 19-22, defence floors), not 79 literals.
- **Modules:** penalty-doubles 40, vs-preempts 12, two-suited-overcalls 9, after-interference 3, weak-two-responses 3, texas-transfers 2, namyats 2, rebids 2, cappelletti 1, their-1nt-overcall 1 ...
- **Examples:**
  - `rules/competitive/penalty-doubles.bid:119`: X "Penalty double of their notrump", `we.hcp.min>=21`
  - `rules/competitive/vs-preempts.bid:304` after `(4x)`: X "Values: 17+, for penalty", `hcp>=17`
  - `rules/competitive/two-suited-overcalls.bid:1008` after `1x (2x) 3x (any)`: X "Penalty: 15+ HCP", `hcp>=15`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| defence |  | `hcp` | floor | 25 | 25 | 15 | 7 | 18 | 7: 1, 8: 2, 9: 2, 10: 2, 12: 7, 13: 1, 15: 7, 17: 2, 18: 1 |
| defence |  | `we.hcp` | floor | 14 | 14 | 20 | 4 | 10 | 16: 1, 17: 1, 19: 1, 20: 4, 21: 4, 22: 3 |
| defence |  | `quick_tricks` | floor | 12 | 12 | 2 | 6 | 6 | 1: 1, 2: 6, 3: 4, 4: 1 |
| defence |  | `rho.hcp.max` | top | 11 | 11 | 13 | 11 | 0 | 13: 11 |
| defence |  | `lho.hcp.max` | top | 7 | 7 | 13 | 7 | 0 | 13: 7 |
| defence |  | `hcp+length_points` | floor | 3 | 3 | 14 | 2 | 1 | 10: 1, 14: 2 |
| defence |  | `quick_tricks` | top | 2 | 2 | 3 | 2 | 0 | 3: 2 |
| defence |  | `hcp+partner.hcp.min` | floor | 2 | 2 | 21 | 2 | 0 | 21: 2 |
| defence |  | `rho.hcp.min` | floor | 1 | 1 | 17 | 1 | 0 | 17: 1 |
| defence |  | `lho.hcp` | top | 1 | 1 | 15 | 1 | 0 | 15: 1 |
| defence |  | `rho.hcp` | top | 1 | 1 | 15 | 1 | 0 | 15: 1 |

<details><summary>35 outliers (file:line, value against the common value)</summary>

- `gambling-3nt.bid:43` 6C `quick_tricks>=4`: 4 (common 2; defence, the literal's cut)
- `namyats.bid:50` 4D `quick_tricks>=3`: 3 (common 2; defence, the literal's cut)
- `namyats.bid:57` 4H `quick_tricks>=3`: 3 (common 2; defence, the literal's cut)
- `strong-openings.bid:179` X `hcp>=7`: 7 (common 15; defence, the literal's cut)
- `weak-two-responses.bid:317` X `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `after-interference.bid:549` X `hcp>=13`: 13 (common 15; defence, the literal's cut)
- `after-interference.bid:560`  `quick_tricks>=3`: 3 (common 2; defence, the literal's cut)
- `penalty-doubles.bid:37`  `hcp>=17`: 17 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:50`  `we.hcp.min>=17`: 17 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:50`  `we.hcp.min>=21`: 21 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:50`  `we.hcp.min>=22`: 22 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:91`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:91`  `we.hcp.min>=22`: 22 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:119` X `we.hcp.min>=21`: 21 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:129`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:164`  `hcp>=10`: 10 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:164`  `we.hcp.min>=21`: 21 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:175`  `hcp>=10`: 10 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:244`  `we.hcp.min>=21`: 21 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:270`  `hcp>=8`: 8 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:357`  `quick_tricks>=1`: 1 (common 2; defence, the literal's cut)
- `penalty-doubles.bid:366`  `we.hcp.min>=16`: 16 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:368`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:373`  `quick_tricks>=3`: 3 (common 2; defence, the literal's cut)
- `penalty-doubles.bid:376` X `hcp>=18`: 18 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:428`  `hcp>=8`: 8 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:473`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:473`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:473`  `hcp>=9`: 9 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:473`  `hcp>=12`: 12 (common 15; defence, the literal's cut)
- `penalty-doubles.bid:514`  `we.hcp.min>=19`: 19 (common 20; defence, the literal's cut)
- `penalty-doubles.bid:514`  `we.hcp.min>=22`: 22 (common 20; defence, the literal's cut)
- `their-1nt-overcall.bid:36` X `hcp+length_points>=10`: 10 (common 14; defence, the literal's cut)
- `vs-preempts.bid:304` X `hcp>=17`: 17 (common 15; defence, the literal's cut)
- `nt-interference.bid:79` X `hcp>=9`: 9 (common 15; defence, the literal's cut)

</details>

### P4. Opening, preempt and overcall style by seat and vulnerability: 71 bounds

- **Replaces the literals with:** Card fields per seat × vulnerability (preempt and overcall strength), suit quality (`quality(x)` exists), losers for the two-suited jump overcalls.
- **State:** Not judgment in the strict sense: these are agreements on the card (Rick 12-05 parked the seat×vul table for 1NT). Residue as card fields, not tuning.
- **Modules:** vs-preempts 28, two-suited-overcalls 21, overcalls 8, base 5, balancing 4, preempts 4, takeout-double 1
- **Examples:**
  - `rules/competitive/vs-preempts.bid:116` after `(2x)`: cheapest(S) "Overcall: five or more spades, {t_overcall_points_min}-16", `hcp+length_points>=13`
  - `rules/competitive/two-suited-overcalls.bid:1143` after `(2x)`: 4N "Unusual 4NT: both minors, five-five, strong", `losers<=4`
  - `rules/competitive/overcalls.bid:76` after `(1x)`: 1S "Overcall: five spades, {one_min}-{one_max} total points", `hcp+length_points>=12`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| vs-preempts c-level |  | `hcp+length_points` | floor | 26 | 26 | 13 | 12 | 14 | 11: 4, 13: 12, 14: 8, 18: 2 |
| two-suited-overcalls 4-level |  | `losers` | top | 21 | 21 | 6 | 15 | 6 | 5: 6, 6: 15 |
| overcalls 1-level |  | `hcp+length_points` | floor | 5 | 5 | 12 | 5 | 0 | 12: 5 |
| balancing 2-level |  | `hcp+length_points` | floor | 4 | 4 | 9 | 4 | 0 | 9: 4 |
| preempts 3-level |  | `hcp` | floor | 4 | 4 | 6 | 4 | 0 | 6: 4 |
| overcalls P-level |  | `hcp+length_points` | top | 3 | 3 | 21 | 2 | 1 | 19: 1, 21: 2 |
| vs-preempts P-level |  | `hcp+length_points` | top | 2 | 2 | 19 | 1 | 1 | 19: 1, 21: 1 |
| base any-level |  | `hcp` | floor | 2 | 2 | 10 | 2 | 0 | 10: 2 |
| base any-level |  | `controls` | floor | 2 | 2 | 2 | 1 | 1 | 2: 1, 3: 1 |
| takeout-double X-level |  | `hcp+length_points` | floor | 1 | 1 | 15 | 1 | 0 | 15: 1 |
| base any-level |  | `hcp+S` | floor | 1 | 1 | 15 | 1 | 0 | 15: 1 |

<details><summary>23 outliers (file:line, value against the common value)</summary>

- `base.bid:82`  `controls>=3`: 3 (common 2; base any-level, the literal's cut)
- `overcalls.bid:402` P `hcp+length_points<=18`: 19 (common 21; overcalls P-level, the literal's cut)
- `two-suited-overcalls.bid:1143` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `two-suited-overcalls.bid:1148` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `two-suited-overcalls.bid:1153` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `two-suited-overcalls.bid:1175` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `two-suited-overcalls.bid:1180` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `two-suited-overcalls.bid:1185` 4N `losers<=4`: 5 (common 6; two-suited-overcalls 4-level, the literal's cut)
- `vs-preempts.bid:252` P `hcp+length_points<=20`: 21 (common 19; vs-preempts P-level, the literal's cut)
- `vs-preempts.bid:175` cheapest(S) `hcp+length_points>=11`: 11 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:179` cheapest(H) `hcp+length_points>=11`: 11 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:183` cheapest(D) `hcp+length_points>=11`: 11 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:187` cheapest(C) `hcp+length_points>=11`: 11 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:224` cheapest(S) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:224` cheapest(S) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:229` cheapest(H) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:229` cheapest(H) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:234` cheapest(D) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:234` cheapest(D) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:239` cheapest(C) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:239` cheapest(C) `hcp+length_points>=14`: 14 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:378` cheapest(S) `hcp+length_points>=18`: 18 (common 13; vs-preempts c-level, the literal's cut)
- `vs-preempts.bid:383` cheapest(H) `hcp+length_points>=18`: 18 (common 13; vs-preempts c-level, the literal's cut)

</details>

### P6. Controls, keycards, losers for slam: 14 bounds

- **Replaces the literals with:** Knowledge from answers: `partner.controls` / `keycards` tracked from cue bids and answers (planned 2027-01); `we.controls`.
- **State:** Planned primitive. The slam-entry counts (`count_*(t)+controls>=35`) are one threshold inside the slam primitive.
- **Modules:** slam-entry 8, namyats 2, responses 2, two-suited-overcalls 1, benjamin 1
- **Examples:**
  - `conventions/bidding_conventions/namyats/namyats.bid:50` after `4C (P)`: 4D "Relay: slam interest in hearts", `controls>=5`
  - `rules/base/responses.bid:396` after `1M (P)`: 3M "Limit raise: 3+ {M}, invitational", `controls<=3`
  - `rules/competitive/two-suited-overcalls.bid:1552` after `(1M)`: 3M "Jump cue bid: a solid seven-card suit, asks for a {M} stopper", `controls>=6`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| controls |  | `controls` | floor | 4 | 4 | 5 | 2 | 2 | 4: 1, 5: 2, 6: 1 |
| controls |  | `losers` | top | 2 | 2 | 5 | 2 | 0 | 5: 2 |
| controls |  | `losers` | floor | 1 | 1 | 3 | 1 | 0 | 3: 1 |
| controls |  | `controls` | top | 1 | 1 | 4 | 1 | 0 | 4: 1 |
| controls |  | `count_equal(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |
| controls |  | `count_equal_p(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |
| controls |  | `count_long(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |
| controls |  | `count_long_p(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |
| controls |  | `count_short(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |
| controls |  | `count_short_l(t)+controls` | floor | 1 | 1 | 35 | 1 | 0 | 35: 1 |

<details><summary>2 outliers (file:line, value against the common value)</summary>

- `responses.bid:401` 4M `controls>=4`: 4 (common 5; controls, the literal's cut)
- `two-suited-overcalls.bid:1552` 3M `controls>=6`: 6 (common 5; controls, the literal's cut)

</details>

### P8. Captaincy: the limited hand: 3 bounds

- **Replaces the literals with:** `captain` (exists: partner's shown range at most four points wide, or partner answered my question).
- **State:** Exists; the three literal widths (4, 4, 3) read it or a tuning width.
- **Modules:** slam-entry 2, rkcb-1430 1
- **Examples:**
  - `rules/slam/rkcb-1430.bid:81`: 4N "Keycard ask in {trump}", `shown.hcp.max-shown.hcp.min<=4`

Common values (Rick 2026-12-09: the primitive follows the common value; the outliers are listed). *placed*: bounds whose value could be computed (the engine placed the rule's auction where partner's or my range was needed).

| decision | basis | measure | side | bounds | placed | common | agree | outliers | values seen |
|---|---|---|---|---:|---:|---|---:|---:|---|
| captain width |  | `hcp.max-hcp.min` | top | 3 | 3 | 5 | 2 | 1 | 4: 1, 5: 2 |

<details><summary>1 outliers (file:line, value against the common value)</summary>

- `slam-entry.bid:202`  `shown.hcp.max-shown.hcp.min<=3`: 4 (common 5; captain width, the literal's cut)

</details>

## The residue that needs a named value

Numbers that stay after the primitives, and why:

1. **Inside the primitives (engine tuning, a handful):** game and invite points by scoring and vulnerability (`valuation.game_points.*`, `invite_points.*`, exist); one slam value (`valuation.slam_points`, ruling c) and a grand value; the maximum's width (two points, one for three-point ranges, ruling d); the captain's width (exists in the engine as 4); the slam-entry count floor (35). About ten values, none in a `.bid` file.
2. **Measured doubling values (P5, 79 bounds today):** the balance of strength for a penalty double or a sacrifice double (`we.hcp.min` 19-22 in penalty-doubles' defines), the defence floors. Rick 12-05: thresholds on doubles come from DD feature studies, so they stay numbers, named, about six to eight of them, once the defensive-tricks primitive reads partner's defence.
3. **Agreements, not judgment (P4 71 + P7 90):** they belong on the card (seat and vulnerability style, response splits, competitive ranges). They are numbers by nature, but card fields, chosen by the partnership, not tuned.
4. **BBA's own counts** (`bba_*` terms, 28 bounds in P1): the BBA profile's valuation. They can feed the strength band as that profile's count (the band then has no number in the rule); until then they stay as they are.

## Caveats

- The split between P1c and P7 is the weakest: a `when hcp>=13` gate on a response is a card agreement (2/1 floor) when it separates two calls by strength, a band when it places the contract. The rules sort on the call and its meaning (game, to play, invite, stopper → band).
- P3 vs P3g: a game call or a meaning naming game or slam after interference is P3g; competing, passing, raising below game is P3.
- Accept / decline / maximum / minimum in the meaning puts a bound in P2 even when the rule also names game.
- Counts are bounds (a range `a..b` is two).
