# slam-entry: the conditions the slam modules share

A module of named conditions (`define`) and no rules yet. It was made in
the judgment layer's Phase 0 (docs/JUDGMENT-LAYER.md, 2026-09-30) to name
what `rkcb-1430.bid`, `blackwood.bid` and `control-bids.bid` spelled out
in full, and it is where Phase 1 (slam entry: *whether* slam is worth
looking for, one definition read by every module that decides *how*) will
put its rules.

## The conditions

| name | meaning | used by |
|---|---|---|
| `slam_values` | facing a game force: the count on partner's floor (`slam_count`: declarer points for the long-trump hand, support points for the other; 32 with equal length, 31 for the short hand, 30 for the long; 2026-10-01), or 18 of my own | keycard asks (rkcb, blackwood), opening control bids |
| `slam_values_limited` | facing a limited hand: the count on partner's maximum (`slam_count_max`: 33 / 32 / 31), four losers or fewer | the asks and control bids over a limit raise |
| `raise_slam_try` | facing a raise after 1x-1M: the count on partner's maximum, five losers or fewer (2026-12-14, control-bids.notes.md) | responder's slam try after 1x-1M-2M/3M |
| `direct_slam_values`, `direct_count(t)` | no ask on the card: the count 28 on partner's floor, 35 with my controls | the direct six, agreed or not |
| `controlled(x)` | ace or void; with `first_or_second_round`, also king or singleton; shortness only when partner has not shown four of x | control bids, the ask in a control dialogue |
| `first_round(x)` | ace or void (past game) | control bids past game |
| `side_suit_uncontrolled` | a side suit I cannot control on my own | what sends a hand to control bids |
| `two_bare_suits` | two side suits of 2+ cards without ace or king | Rick's rule: no keycard ask with two |
| `denials_promised`, `denials_promised_first` | every suit partner denied is trump, not denied, or controlled by me | going on in the dialogue |
| `all_covered`, `all_covered_by_us` | every side suit covered for the ask | the ask after a control dialogue |

Each replaced its written-out form exactly: on the full corpus our calls
did not change (170,633 boards, 2026-09-30).

`style` in `controlled(x)` is this module's own parameter
(`slam.cue_bids.style`, default `first_or_second_round`): a definition
reads its own module's card parameters wherever it is used.

## Open

- Phase 1 replaces these thresholds with one slam-entry definition
  (slam values 33+ on partner's floor, slam interest 31+ on his maximum),
  calibrated from the double-dummy tables (docs/JUDGMENT-LAYER.md §2(c)).
- `bare_suits <= 1` could replace `!two_bare_suits`; it adds a denial
  when the ask is not made, so it is a measured change.

## Phase 1: where slams are missed (2026-09-30)

Measured on **random deals** (20,000 Pavlicek deals bid by BBA with the
21GF cards, `probes/tools/rpdd_sample.py`), because the scenario corpus
is dealt for its conventions and overweights rare positions (Rick,
2026-09-30: "slam after partner preempts is pretty rare"). Among the
richer side's boards with an eight-card fit, par is a slam 85% of the
time at 31 HCP, 93% at 32 and 100% from 33; BBA bid those slams on
69/118, 67/81, 55/61 and 30/30 boards (31-34 HCP), we on 26, 21, 17 and
**4 of 30**. The missing slams did not come from missed keycard asks
(BBA's 4NT at our first divergence is worth about 400 IMPs there) but
from sequence rules that bid game with no top: opener's jump to 4M over
a game force, responder's "game with support" / "game, no fit" after a
two-over-one, 3NT after a jump shift or a reverse, the 2NT ladder over
a strong 2C.

### Built

- **A fit known but not agreed** (rkcb-1430.bid, blackwood.bid): with no
  trump set and the fit public (`shown_fit(x)`: eight shown between us,
  or partner's six-card suit), 4NT agrees the major and asks, on
  `fit_slam_values(x)`: 33 on partner's floor, or 33 on his top with four
  losers or fewer when he has limited his hand to seven points (a
  preempt). Uncontested and majors only: in competition the first
  version asked on the wrong side and cost; the minor sign-offs after an
  answer are not ready.
- **Fast arrival**: in a game force with an eight-card fit in partner's
  major and no trump set, the cheapest bid in it agrees it and shows
  `slam_interest(x)` (31 on partner's floor); the jump to game is then
  the minimum. The public guard `partner.x.min >= 3` matters: without it
  the rule matched any cheapest heart bid publicly and 2C-2D-2H was read
  as agreeing hearts (-102 on random deals).
- rebids.bid: no jump to 4M with 19+ over a game-forcing response.

| step | random (20k) | corpus |
|---|---:|---:|
| knowledge: partnership sums narrow ranges | +28 | +2,120 |
| fit ask + fast arrival + no 4M jump over a game force | +179 | +3,364 |

(IMPs vs BBA, double-dummy par as the yardstick.)

### Next

- Responder's game bids after a two-over-one ("Game with support",
  "Game, no fit": no top), and 3NT with a minor fit after a reverse or
  a jump rebid.
- 2C-2D-2NT: the ladder bids 3NT with 33 between us; no quantitative
  4NT or 6NT over 2NT.
- Minor fits: the ask and the sign-offs.
- Calibrate `slam_interest` (31) and the fit ask on a second, disjoint
  sample (`rpdd_sample.py --offset`), 100,000 deals.

## Calibration of the slam thresholds (2026-09-30)

Rick approved calibrating on two random samples. **Tuning set**: 100,000
Pavlicek deals (`rpdd_sample.py --count 100000 --offset 1`), bid by BBA
with 21GF-DEFAULT / 21GF-GIB. **Confirmation set**: the earlier 20,000
(offset 0, disjoint). The corpus as a third. Matchpoint-scored deals,
IMPs vs BBA with double-dummy par as the yardstick.

Double dummy, random deals (20k), P(small slam makes) by the side's HCP:
with an eight-card fit 68% at 30, 80% at 31, 92% at 32, 100% at 33;
without one, 6NT 55% at 31, 73% at 32, 93% at 33. In total points
(length counted) about two points higher (8-card fit: 51% at 31, 67% at
32, 86% at 33): the textbook 33 is right when it is the real total, but
our rules count it on partner's *floor*.

| variant (vs base) | tuning 100k | corpus | confirmation 20k |
|---|---:|---:|---:|
| slam values 33 -> 31 on partner's floor | +687 | +1,408 | -45 |
| slam values 33 -> 32 | +408 | +1,118 | |
| slam values 33 -> 30 | +232 | | |
| slam interest 31 -> 30 | +211 | -14 | +2 |
| over 3NT one point lower (6NT 33, 4NT 31) | -1,797 | | |
| responder after opener's new suit one lower | +52 | | |
| responder's 2/1 slam-interest splits one lower | +15 | | |
| midpoint of partner's range (values / interest) | +38 / +2 | | |

Where the change bites (tuning set, new slams by the side's real HCP):
at 31, 218 new slams at 29 HCP or less make 59% double dummy (likely
below break-even at the table), 75 at 30-31 make 85%; at 32, 74 at 29 or
less make 65%, 40 at 30-31 make 83%.

**Adopted: slam values 32 on partner's floor** (`slam_values`,
`fit_slam_values`): both larger sets agree, and it keeps most new slams
in sound territory; 31 scores more but is carried by double-dummy-lucky
slams, and the 20k set (noise about +-260) does not support it. Slam
interest stays 31, over-3NT stays (lower is clearly worse), the rest are
within noise.

Two control-bid gaps surfaced at 32 (control-bids.test "partner stopped
in game over my control bid"): after I bypassed a suit and partner
signed off in game, neither a control bid past game nor the general
game-force keycard ask may go on. Both now stop.

Final (32 plus the two fixes): tuning +412, corpus +1,121,
confirmation -13; no new "no rule" or broken-force boards.

## Phase A: what BBA's slam decision turns on (2026-09-30)

Rick (2026-09-30): "for slam bidding, probe BBA to see what it's using —
this may be more than HCP or total points." Measured on the **vanilla
SAYC random set** (95,558 Pavlicek deals bid by BBA with a bare SAYC
card that plays no Blackwood, so 4NT is natural), where boards with a
slam par cost -21,800 of our -36,678 IMPs vs BBA.

### Where BBA goes past game (the vanilla set)

BBA's first slam-going call (4NT, 5M, 5NT, a six or a seven), on the
5,214 boards that have one, and what those boards cost us:

| BBA's call | boards | IMPs vs BBA | we reached slam |
|---|---:|---:|---:|
| a direct six of a suit | 3,329 | -9,611 | 185 |
| 6NT | 581 | -1,674 | 182 |
| 5M | 696 | -761 | 7 |
| 4NT | 548 | -429 | 17 |
| a seven | 55 | -385 | 12 |

So BBA **jumps to slam** ("calculated bid" in its meanings); it almost
never asks. 3,449 of the boards are uncontested (-9,934). By opening:
a one-level suit opening, opener's side -9,418 (3,477 boards); 2♣
-1,834 (524); responder's side after a suit opening -911; 2NT -286;
1NT -41 (our notrump ladders already agree). The single positions are
small (the largest: `1S P 2D P 3C P 3S P -> 6S` 16 boards, -133;
`1S P 2D P 2S P 3S P 4S P -> 6S` 21, -116; `2C P 2H P 3H P -> 6H` 28,
-94; `2N P 3D P 3H P -> 6H` 22, -79): the loss is spread over hundreds
of positions, so it needs a general rule, not patterns.

Where *our* auction stopped, on the boards where BBA bid a slam and our
uncontested auction did not: **base.bid's "Game reached: nothing more
to say" passed on 2,917 boards (-10,007 IMPs)**, everything else under
60 boards. The commonest of our auctions there: partner's 3NT after a
new-suit rebid (`1H P 1S P 2C P 3N`, `1D P 1S P 2C P 3N`), partner's
4M in an agreed fit (`1H P 2D P 2H P 3H P 4H`, `1S P 2D P 2S P 3S P
4S`, `1S P 2C P 4S`, `1D P 1S P 4S`, `1D P 1H P 4H`), 2♣ auctions
ending in 3NT, and responder's 3NT over opener's 2NT rebid
(`1C P 1D P 2N P 3N`).

### What decides it: made hands

Six positions with a fit, 800 random hands each for the player who
decides (probes below), MP and IMP. Partner's floor is BBA's own
meaning of partner's last call (from `bba_alert` one round earlier, in
BBA's "total points"):

| position (decider) | partner's call per BBA | BBA slam | ours |
|---|---|---:|---:|
| `1NT 3S 4S` (responder) | 15-17, three spades | 29% | 27% |
| `1S 2S` (opener) | 7-9 | 4% | 0 |
| `1D 1H 4H` (responder) | 16-21, four hearts | 25% | 0 |
| `2C 2H 3H` (responder, 2H a positive) | 21-37 | 82% | 0 |
| `1H 2D 3H` (responder) | 14-20, six hearts | 22% | 0 |
| `1S 2D 3C 3S` (opener) | 13-29, three spades | 31% | 0 (we pass 3S) |

Which measure of the decider's hand carries BBA's decision
(`probes/tools/slam_measures.py`, logistic fit with one intercept per
position, log-likelihood per decision, null -0.493; higher is better):

| measure | LL |
|---|---:|
| losers (LTC) | -0.369 |
| controls (A 2, K 1) | -0.358 |
| HCP | -0.335 |
| HCP and losers | -0.304 |
| points (HCP + length) | -0.311 |
| **tp(trump)** (HCP + shortness 5/3/1, capped by trumps) | **-0.288** |
| tp + controls | -0.277 |
| tp, controls and losers (three weights) | -0.272 |
| free card values (A, K, Q, J, shortness, length, bare suits) | -0.269 |

**BBA counts support points, not HCP.** Shortness is most of the gain
over HCP (-0.335 to -0.288); controls add a little (-0.277), losers on
top of that almost nothing. The free fit values the cards, in HCP with a
king = 3, at A 4.5, K 3.0, Q 1.6, J 0.6, shortness +0.7 a point, length
+0.6 a card, a bare side suit -0.5: aces and kings count a little more
than 4-3-2-1, queens and jacks less (one ace is worth about a point
more than four HCP of queens and jacks).

**The threshold is the one we already use.** Pooled over the six
positions, BBA's slam rate by my tp plus partner's floor:

| tp + partner's floor | 28 | 29 | 30 | 31 | 32 | 33 | 34 | 35 | 36 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BBA bids slam | 3% | 12% | 20% | 41% | 57% | 75% | 84% | 90% | 96% |

The 50% point is 31-32 in every position (my tp at BBA's switch,
partner's floor: 17+15, 24+7, 15+16, 10+21, 17+14, 19+13). Our
`slam_values` is 32 on partner's floor. Counted in HCP instead, the curve
is wider (50% at 29, LL -0.341 against -0.311 pooled without
intercepts). Controls at a fixed count move the rate by about one point
of count per five or six controls, which is within the noise of a rule.

Scoring and vulnerability: IMPs bid slightly more slams than matchpoints
(23 more of 800 hands in `1NT 3S 4S`, 17 in `1D 1H 4H`, 7 or fewer
elsewhere); vulnerability changed nothing (`1D 1H 4H` at IMPs, none vs
both vulnerable: identical).

**Without a fit** (6NT): HCP is the measure. Over `1C 1D 2NT` (opener
18-19) BBA bids 6NT from 15 HCP (30/37) and often at 13-14 (47/117),
i.e. 31-33 combined, and bids a suit rather than 6NT with an unbalanced
hand; **we bid 3NT on all 800 hands**. Over a 2NT opening (20-21) we
already agree (6NT at 12-17 on balanced hands, a point more eager than
BBA).

So what we lack is not the count but **a place where the count is
asked**: with no ask convention on the card, nothing past game reads
`slam_values` (the keycard asks are card-gated), and responder's 3NT
over a 2NT rebid never looks at slam.

### Other findings

- **4NT on this card** is natural: over `2C P 2D P` "balanced, 28-30
  total points" (then 6NT or pass), over `1D P 1H P 3N P 4D P` "calculated
  bid, 18-21" (a sign-off below 6D). It is never an ask.
- **`1S 2D 3C 3S`**: BBA reads responder's 3S as **13-29 with three
  spades** (forcing, slam-interested; 4S would be 11-12) and opener never
  passes it (4S 447, 6S 228, 3NT 106 of 800). We pass it on every hand.
- **`1H 3H`**: BBA's bare SAYC never makes this jump raise on the vanilla
  set, and over a forced 1H-3H it passed with 13-21 (658 of 800): it
  reads 3H as weak, unlike our vanilla card (Rick's ruling: limit raise).
  No slam probe there.
- **The 2♣ opening** (`probes/slam-open-2c.toml`, 600 hands of 18-24
  HCP with a five-card suit): BBA opens 2♣ on every 22+; with 18-21 it
  opens 2♣ mostly with a six-card suit, on half the hands with 22 total
  points (HCP + length; 11 of 23, 10 of 22 with four losers or fewer)
  and on 9 of 11 with 23, rarely with 5-4 or 5-5 below 23. We require 23
  total points and four losers (strong-openings.bid), so BBA opens 2♣ a
  point lighter with a six-card suit: `KQT875.A.AKQ.Q82` (20 HCP, 22
  total) is one of those. strong-openings.notes.md measured 23 as better
  on the corpus; not changed here.

Probes (card `bare:sayc` for BBA; `our` = the vanilla settings), all
made with `probes/gen_hands.py ... --card bare:sayc --max-major 13
--min-len 0 --max-len 13 --scoring MP IMP --partner-any-shape` and the
arguments in each header: `probes/slam-1N-3S-4S-resp.toml`,
`slam-1S-2S-opener.toml`, `slam-1D-1H-4H-resp.toml`,
`slam-2C-2H-3H-resp.toml`, `slam-1H-2D-3H-resp.toml`,
`slam-1S-2D-3C-3S-opener.toml`, `slam-2N-resp.toml`,
`slam-1C-1D-2N-resp.toml`, `slam-open-2c.toml`. The measures:
`probes/tools/slam_measures.py slam-1N-3S-4S-resp:S:15
slam-1S-2S-opener:S:7 slam-1D-1H-4H-resp:H:16 slam-2C-2H-3H-resp:H:21
slam-1H-2D-3H-resp:H:14 slam-1S-2D-3C-3S-opener:S:13`.

## Phase B: slam without an ask (2026-09-30)

**Direct slam in an agreed suit** (`direct_slam_values`, slam-entry.bid):
on a card with no Blackwood and no RKCB (`no_ask`), with a suit agreed
and the opponents silent, bid six when our support points on partner's
floor plus my controls make 35, with 29 or more in support points. It
ranks below every descriptive call and above base.bid's "Game reached"
pass. Cards that ask are untouched: the corpus (-91,712) and the 21GF
random set (-43,518) are identical before and after.

Calibration on the vanilla set (IMPs vs BBA, double-dummy par; base
-36,678; even/odd boards as a check):

| variant | IMPs | even / odd |
|---|---:|---:|
| tp on floor >= 31 | +1,413 | |
| tp >= 32 | +1,494 | +794 / +700 |
| tp >= 33 | +1,203 | |
| tp >= 32 and no two bare suits | +1,459 | |
| tp >= 31, tp + controls >= 38 | +1,541 | |
| tp >= 30, tp + controls >= 37 | +1,962 | |
| tp >= 30, + controls >= 36 | +2,124 | |
| tp >= 30, + controls >= 35 | +2,101 | |
| tp >= 29, + controls >= 36 | +2,240 | |
| **tp >= 29, + controls >= 35** | **+2,325** | +1,454 / +871 |
| tp >= 28, + controls >= 35 | +2,340 | |
| tp >= 29, + controls >= 34 | +1,652 | |

Controls carry more in our rule than in BBA's choice (Phase A), because
the count is on partner's *floor*: a hand with aces and kings is the one
that can afford to count partner at his minimum. The bare-suit guard
cost a little.

| class (vanilla) | before | after |
|---|---:|---:|
| all boards | -36,678 (-0.38/bd) | -34,353 (-0.36/bd) |
| uncontested, slam par (4,7xx boards) | -15,456 (-3.26/bd) | -11,398 (-2.42/bd) |
| competitive, slam par (2,6xx) | -6,367 (-2.41/bd) | -5,890 (-2.21/bd) |
| our slams (make double dummy) | 593 (81%) | 1,396 (75%) |

BBA bids 4,228 slams (71%). The biggest gains: `1S 2C 2D 3S -> 6S` (36
boards, +204), `2C 2N 3H 4H -> 6H` (+154), `1D 1S 4S -> 6S` (+137),
`1H 2D 2H 3H -> 6H` (+124), `1D 1H 4H -> 6H` (+120); the worst,
`1S 2H 2S 3S -> 6S` (30, -15). No new problems, no new misread calls.

## How well a count predicts BBA (2026-09-30)

Rick asked how often support points plus controls predict BBA's slam
call. On the six Phase A grids (4,800 made hands), scoring each threshold
on hands it was not fitted to (5-fold):

| predictor | agrees with BBA |
|---|---:|
| BBA's usual call in the position, no count | 78.4% |
| `direct_slam_values` as built (tp 29+, +controls 35) | 82.4% |
| tp + partner's floor >= 32, one threshold | 86.2% |
| best threshold per position: HCP / tp / tp + controls | 85.0 / 87.0 / 87.7% |
| Zar points / 5-4-3-2-1 / losing tricks | 87.2 / 84.3 / 82.9% |
| logistic / boosted trees over every card | 88.1 / 89.0% |

No count gets past about 89%. The rule as built agrees less than the
plain 32 threshold, but par prefers it (+2,325 against +1,494): it was
tuned on par, not on agreement.

The rest is not noise. Over 1NT-3S-4S, 77 borderline hands got the same
call from BBA twice, again with a different partner hand, and again after
a spot-card change (0 of 77 changed). Single-card surveys show placement
mattering at the same HCP and shape: AKT765.74.A6.K97 passes, but moving
the ♠A to clubs or the ♠K to diamonds bids 6♠ (a top honour counts for
more outside trumps); a singleton heart bids 6♠ too; AJT54.A4.AJ42.95
bids 6♠ but passes without its fifth spade or any spade honour. A
"controls outside trumps" term did not help across the 4,800 hands, which
points to a suit-by-suit trick count against partner's shown holding
rather than a points formula. Next (Rick, option 3): reconstruct that
valuation with surveys, and test it against our count on par.

## BBA's count, reconstructed (option 3, 2026-09-30)

### What the BBA issues say

The 167 slam issues on github.com/EdwardPiwowar/BBA (public discussion of
behaviour; 128 opened by Thorvald Aagaard, the author Edward Piwowar
answering). Most reports are screenshots, so the text carries the
complaints and Edward's answers. **Edward's statements:**

- **A trick estimate, not a point count**: "BBA conducts a single dummy
  analysis before each bid. For this purpose, it simulates the cards of
  all players and checks likely tricks. Tricks are slightly adjusted
  according to additional criteria. Traditional losers are not counted.
  Keycards are only needed for rules." (#706, 2024-07-16; the opponents'
  bidding shapes their hands too). "Generally, bots count tricks" (#245,
  2024-02-26); "We have 9 HCP in hearts and only 2 tricks" (#638,
  2024-09-12).
- **Deterministic**: "BBA is purely rule-based and does not sample"
  (#297, 2024-03-27); no multiple deals or double dummy, for speed (#608,
  2024-08-23). The "simulation" is a constructed layout: a bug report
  shows it placing honours and lengths in the other hands ("the BOT added
  the king to void. He forgot to lengthen the suit", #178, 2024-01-09).
  Matches our test: partner's cards and spot cards never change the call.
- **A threshold on that estimate**: with a suit agreed the slam is a
  "calculated bid" (#416, 2024-04-28); "S has 11 tricks but he estimates
  that he will earn more, so he bids 6" (#363, 2024-04-17); "BBA will
  calculate 6 for a slightly different or slightly stronger hand" (#644,
  2024-06-25); "E needs 1 small point to slam try" (#839, 2024-09-10).
  Edward accepts borderline errors both ways ("It's impossible to avoid
  missed slams", #363).
- **Other counts**: an internal adjusted HCP and total points exist
  ("AdjustedHCP are not available to the manager", #1226; total points
  "each program counts them differently", #1240, both 2025-04-11); voids
  are counted "in a rather complicated way" (#656, 2024-07-01); honours
  in partner's suits are hard to discount (#1300, 2025-05-09).
- **Notrump and grand slams**: 6NT needs 33 HCP between the hands, on
  partner's maximum ("11HCP+21HCP<33HCP", #1000, 2024-11-12); a grand
  "usually when counts 13 tricks" (#1236, 2025-04-10), or on the odds of
  a missing king (#1163, 2025-03-10).
- **Asking**: the weak hand asks only with a clear slam (#55,
  2023-11-29); no 4NT invitation when the count already says slam (#446,
  2024-05-05). Matchpoints are BBA's default scoring (#225).

**Testers' requests** (not BBA's rules): brakes on minimum hands and on
the limited hand driving to slam (Thorvald #799, #723, #739, #363, #1291);
wasted values opposite a singleton (#1041, after which Edward made BBA
"less optimistic in this situation"); a grand only on 13 counted tricks
(#89); a splinter count with the ace of the short suit at 0.8, its king
0.3, its queen and jack 0 (ThePokerDude, #644).

### Placement surveys

`probes/slam-var-*.toml` (`probes/tools/slam_count.py variants`): in each
of the six Phase A positions, 40 borderline hands (BBA bids slam on
10-90% of the hands with the same count), half bidding slam and half
not, each with every variant that moves one honour to another suit (same
HCP and shape) or one spot card to another suit: 4,982 hands.
`slam_count.py moves` gives how often each move changes BBA's call (+1:
the variant bids slam and the base did not):

| move | effect |
|---|---:|
| an ace or king into or out of trumps, or between side suits | -0.04 to +0.01 |
| the trump queen to a side suit / a side queen into trumps | **-0.21 / +0.08** |
| the trump jack to a side suit | -0.09 |
| a trump to a side suit, leaving four trumps | **-0.19 to -0.43** |
| a side card into five trumps (a doubleton becomes a singleton) | +0.38 |
| a side suit's spot to a singleton (singleton gone) | -0.21 to -0.42 |

So an ace or a king is worth the same in trumps as outside (the
AKT765.74.A6.K97 case above is local, not a rule); the trump queen and
jack are worth more than side ones; trump length and shortness count.

### The count

Fitted on the 4,800 random hands (a logistic on card features plus
partner's floor), in points of partner's floor: an ace 3.9, a king 2.7,
a queen 1.3 and a jack 0.4 outside trumps (in trumps 1.75 and 0.85; a
point of HCP is 0.9), a void 2.1, a singleton 1.3 and a doubleton 0.2 (a
singleton king nothing extra), each side card beyond four 0.8. In the two positions with a
partner's suit, an ace there is worth about 1.8 and a king 1.2, a
singleton there 1.6 (3.9 elsewhere). Rounded to half points:

> HCP, plus half a point for each ace, minus half a point for each queen
> and jack outside trumps; plus 2 for a void, 1 for a singleton other than
> the king, 1 for each card beyond four in a side suit. Slam from 30 with
> partner's floor.

It agrees with BBA a little more than support points do, and the rest is
not reachable by any count (`slam_count.py agree`; 5-fold, one threshold
on count + BBA's floor; the variants never fitted):

| count | random hands | placement variants |
|---|---:|---:|
| `direct_slam_values` (tp 29+, + controls 35) | 82.4% | 65.6% |
| HCP | 85.0% | 67.6% |
| support points (tp) | 86.2% | 71.5% |
| **reconstructed count** | **87.7%** | **72.8%** |
| a free logistic / boosted trees over every card | 88.1-88.5 / 89.0% | |

The ceiling is the construction Edward describes: how my honours combine
with the cards it gives partner is an interaction no per-card count holds.

### On par: the built rule stays

Written in the engine's terms (`keycards(N)` for the aces, conditions as
numbers for the side queens and jacks, shortness and length, in half
points) as an alternative to `direct_slam_values`, on our floor
`partner.tp(trump).min`. Vanilla set, IMPs vs BBA against the built rule
(base -33,895; even / odd boards):

| variant | IMPs | even / odd |
|---|---:|---:|
| reconstructed count, 28 / 29 / 30 / 31 | -3,035 / -946 / **-570** / -808 | (30) -271 / -299 |
| reconstructed 28 or 29, plus controls 35 | -240 / -297 | |
| tp with the card corrections (A +½, side Q/J -½), + controls 35 | -203 | |
| the same, + controls 35½ | -43 | +13 / -56 |
| built, minus a side suit of three small | -4 | |
| built, plus side length | -54 | |
| built, plus the trump queen | -285 | |
| built, shortness in partner's four-card suit not counted | -49 | |

Corpus (-91,400) and the 21GF random set (-43,426): unchanged by the
reconstructed count, as by the rule (no ask on those cards).

**Par prefers the built rule**, so it stays: BBA's count values shortness
less than support points do and controls less than our rule does, and
both cost on par. Agreement with BBA is not what limits us here: on the
grids, our own calls agree with BBA's on 76.0% of the hands with the
built rule and 74.8% with the reconstructed count, because what differs
most is **partner's floor as we read it** (after `1D 1H 4H` we count
opener at 19, BBA at 16; after `2C 2H 3H` 17 against 21) and **where no
suit is agreed** (`1H 2D 3H`, `1S 2D 3C 3S`: the direct slam never
applies in our auction).

### Open (for Rick)

- Partner's floor: should `partner.tp` after a jump to game over a
  one-level response (19) and after 2C-2H-3H (17) move toward BBA's 16
  and 21? It moves every slam decision in those auctions, not only this
  rule. *2026-10-01:* 2C-2H-3H now shows 22+ (Rick); after 1D-1H-4H our
  19 is right in dummy points, and the combined count was what double
  counted ("Declarer points and support points" below).
- A direct slam where the fit is shown but not agreed (`1H 2D 3H`, opener's
  six-card suit): `shown_fit(x)` as the 4NT ask already uses. *Built
  2026-10-01* on the role count (below).
- The construction itself (partner's expected cards from his shown
  ranges, then a trick count) is beyond the rule language; worth it only
  if a measured position shows the count is what loses.

## Declarer points and support points (2026-10-01)

Rick (2026-10-01): "construct a hand for partner" is the expert method;
we will not reproduce BBA's construction, but count properly. Refined the
same day: "point count for any auction is normally declarer points for
the hand with longer trumps, and support points for the other hand. With
4-4 fits both hands can use support points." `we.tp(t)` (my `tp(t)`
plus `partner.tp(t)`) counted shortness in both hands. The controller's
probe (`slam3/open-1D-1H.toml` in the session scratchpad, grid
`open-1D-1H`): after 1D-1H BBA's 4H starts at 18-19 dummy points (HCP +
shortness), as ours does (tp 19+); its alert "16-21" is HCP. So our
reading of opener's 4H was right; the combined count was the problem.

### The count (slam-entry.bid, "The count")

- **Who is long** is decided from the lengths alone, the same in every
  auction: my trumps against what partner has shown (`partner.t.min`).
  More: I am the long hand and count declarer points (HCP + one a card
  beyond four in every suit, `hcp + length_points`), partner support
  points. Fewer: I count support points (`tp(t)`, shortness capped by my
  trumps), partner declarer points. Equal: both support points (4-4,
  5-5). A raiser shows the length he raised with, so the raiser is the
  support hand unless I hold no more trumps than he showed. Partner may
  hold more than he showed (a 1H response with five), and then I take
  the long role wrongly.
- **Partner's floor** in each role is the best of the floors his calls
  give: as the long hand, his shown points, or his HCP floor plus the
  length he has shown; as the short hand (or equal), his support points
  when a raise showed them, else his shown points. The last matters
  because a call that shows total points leaves his HCP floor, and so
  `partner.tp`, near zero (1S-2D-3C-3S, 13+ points: opener never bid
  slam after it; now 171 of BBA's 228 slams agree,
  `probes/slam-1S-2D-3C-3S-opener.toml`).
- `longer(t)` / `shorter(t)` compare `t` with `partner.t.min`. Until
  2026-10-01 they were written suit by suit, because the engine judged
  `trump > partner.trump.min` as public when it read the call for another
  seat, which ruled the call out (a keycard 4NT read as "no rule",
  rkcb-1430.test `1C P 2C P 4NT`). The engine now treats a bare `trump`
  in a comparison as the caller's own length, as it does a suit letter
  (Rick asked for the fix). No change on the vanilla set, the corpus or
  21GF.

### Thresholds, by role

| count | equal length | short hand | long hand |
|---|---:|---:|---:|
| `slam_count` (slam values, on partner's floor) | 32 | 31 | 30 |
| `slam_count_max` (facing a limited hand, on his top) | 33 | 32 | 31 |
| `slam_count_interest` (fast arrival) | 31 | 31 | 29 |
| `direct_count` (no ask: the count, and with my controls) | 28 / 35 | 28 / 35 | 28 / 35 |

Equal length keeps the old numbers (it is the old count). The long hand,
which no longer counts its shortness, needs two less; the short hand,
whose partner now counts length, one less. At the old thresholds the
role count cost -2,311 on the corpus and -371 on the 21GF set (the long
hand stopped asking: 1S-2S and 1S-3S with 6-5 hands, blackwood.test).
Calibration (IMPs vs BBA, double-dummy par; even / odd boards):

| ask cards: long / short (slam, max, interest) | corpus | 21GF random |
|---|---:|---:|
| old thresholds everywhere | -2,311 | -371 |
| long 30/32/30 | -425 | |
| long 30/31/29 | -210 | -157 |
| long 29/30/28 | -925 | |
| long 30/31/29, short 33/34/32 | -488 | |
| long 30/31/29, short 30/31/29 | +406 | -17 |
| long 30/31/29, short 31/32/30 | +237 | +95 |
| **long 30/31/29, short 31/32/31** | **+146** (+132 / +14) | **+115** (+100 / +15) |

For the direct slam (vanilla) a uniform 28 / 35 was best: +31 over the
old count at 29 / 35 (+12 / +19); separate long-hand thresholds (27/33
to 29/34) and short-hand ones (28/35 to 31/37) all scored -50 to -580.
So **par scores the role count about level with the double-counted
one** for the direct slam, and a little better for the asks once
recalibrated. Double dummy rewards ruffing values in both hands, which
is likely why the old count did not lose.

### 2C-2H-3H: the raise is 22+ (strong-openings.bid)

Rick (2026-10-01): opener's raise is the balanced 22-24 that was going
to rebid 2NT; with a long suit and fewer HCP opener shows his suit. BBA
(`probes/slam-2C-2H-opener.toml`, 600 hands with three hearts, 18-26
HCP): every 22+ raises to 3H (272/272, alert "21+ total points"), even
75.AKQ.AKQ95.AT9 with five diamonds; 18-21 bids 3H or 4H (4H "19-20",
fast arrival), never its own suit. We bid our own suit on a third of the
22+ hands and read the raise at the 2C floor of 17. Now the raise
outranks the own suit and shows 22+; lighter hands show their suit or
agree hearts by fast arrival (slam-entry's rule). Responder after
2C-2H-3H (`probes/slam-2C-2H-3H-resp.toml`): we now bid a slam on 601 of
800 hands (BBA 654), none before.

### A fit known but not agreed: the direct slam

Rick (2026-10-01): 1H-2D-3H (6+ hearts, 16-18; BBA 15-17) does not set
trump in standard, but a fit is implied for responder with 2+ hearts (in
2/1 GF it sets trump). And (1S-2D-3C-3H and alike) when a new suit shows
a fit, the hand that sees it revalues and may jump to slam. Built: with
no trump set and an eight-card fit I know (`we.fit(x).min >= 8`), bid six
on `direct_count(x)`. It reworks the held-back rule of branch
`slam-fit-not-agreed` (19b81a7: `shown_fit` and 36 with controls on my
support points plus partner's points), which counted every hand the
short hand's way. Not when my own range is four points or less (1NT,
2NT, a jump rebid: partner is captain), +54.

**Priority.** At -10 (only once game is reached) it was +809 on the
vanilla set; at 1, above the descriptive calls, +3,122: the slams come
from jumping at once, BBA's "calculated bid", where describing ended in
game. The agreed-suit direct slam moved to 1 as well: another +596. The
largest single gains: `1H P -> 6H` (67 boards, +211), `1C 1S 2C -> 6C`
(+145), `1D 1H 2H -> 6H` (+113), `1D 1S 3S -> 6S` (+107); the largest
losses `1H 1S 1NT -> 6H` (15 boards, -101), `1N 2C 2H -> 6H` (26, -96),
`1N 3S 4S -> 6S` (13, -61; one-nt.test's 14-count with six controls now
bids 6S). Excluding a balanced, limited partner (1NT, 2NT) cost 411, so
the rule keeps those. Both halves of the set agree throughout.

### 1S-2D-3C: responder's 3S (responder-rebids.bid)

BBA (`probes/slam-1S-2D-3C-resp.toml`, 500 hands with three spades): 3S
with 13+ total points (forcing), 4S with 11-12. We had only 4S, 3NT and
pass. Now 3M agrees and forces with 13+ points, 4M is the minimum; a
six-card suit short in opener's major rebids at the three level
(1S-2H-3C-3H), forcing, and opener with two sees the fit and counts as
the short hand. Small: vanilla +17, corpus +124, 21GF +56.

### Measurements

IMPs vs BBA with double-dummy par. Each step on the one before:

| step (commit) | vanilla | corpus | 21GF random |
|---|---:|---:|---:|
| role count, direct slam (ef30037) | +31 | 0 | 0 |
| role count, ask cards (a3a418a) | -4 | +146 | +115 |
| 2C-2H-3H shows 22+ (6f07ef3) | +60 | +97 | +40 |
| unagreed direct slam, both direct slams at priority 1 (df78f4d) | +3,718 | 0 | 0 |
| 1S-2D-3C: 3S, the six-card rebid (767fae5) | +17 | +124 | +56 |
| partner's shown points as a floor (0ea7f12) | +587 | +200 | +63 |
| **total** (even / odd) | **+4,409** (+2,272 / +2,137) | **+567** (+306 / +261) | **+274** (+198 / +76) |

| class: boards, IMPs (per board) | vanilla before | vanilla after |
|---|---:|---:|
| all boards | 95,558, -33,895 (-0.35) | -29,486 (-0.31) |
| uncontested, slam par | 4,687, -10,922 (-2.33) | 4,547, -1,319 (-0.29) |
| competitive, slam par | 2,662, -5,875 (-2.21) | 2,649, -4,635 (-1.75) |
| uncontested, below slam par | 44,631, -1,612 (-0.04) | -3,706 (-0.08) |
| competitive, below slam par | 43,143, -15,591 (-0.36) | -16,198 (-0.38) |

| class | corpus before | corpus after | 21GF before | 21GF after |
|---|---:|---:|---:|---:|
| all boards | -91,400 (-0.54) | -90,833 (-0.53) | -43,426 (-0.43) | -43,152 (-0.43) |
| uncontested, slam par | 17,790, -52,367 (-2.94) | 17,762, -51,117 (-2.88) | 5,148, -11,774 (-2.29) | 5,119, -11,138 (-2.18) |
| competitive, slam par | 6,718, -18,446 (-2.75) | 6,710, -18,387 (-2.74) | 3,380, -7,871 (-2.33) | 3,379, -7,766 (-2.30) |

(Slam par: |par| 920 or more; the class is by BBA's auction, so its
board count moves a little.) On the vanilla set we reach a six or seven
on 3,617 boards (1,473 before); the slams that fail cost 2,700 on the
boards whose par is below slam, against 10,843 won where it is a slam.
The competitive yardstick (`probes/tools/sideimps.py`, vanilla, main to
this branch): +6,759 IMPs to the side that changed its call, so the two
agree (the direct slams are uncontested; jumping at once also keeps the
opponents out).

### Open

- **Tricks rather than points** (Rick, 2026-10-01, recorded, not built):
  the point count has exceptions, especially for slams. Opener bids 1♠;
  responder has three spades and AKQJxxx in clubs. He expects seven club
  tricks once trumps are drawn, so the hand is valued by counting tricks,
  not by summing points. The trigger is a long running side suit. "For
  now let's focus on the point counts."
- On cards with no ask (vanilla SAYC) the direct slam outranks every
  descriptive call: par likes it by a wide margin and it is how BBA bids
  (a calculated six). **Rick, 2026-10-01: keep it.**
- The jump to slam facing a balanced, limited partner (`1N 2C 2H -> 6H`,
  `1H 1S 1N -> 6H`) loses where it fires, but excluding it costs more
  than it saves; a narrower guard (equal length facing 1NT?) is open.
- The long hand's thresholds are two lower: a 6-5 two-loser hand
  opposite a raise asks again (blackwood.test) because 30 / 31 is low
  enough, not because its length is valued as tricks (the first item).

## My own 18 only while my range is open (2026-10-05)

`slam_values`' fallback "18 of my own" now holds only while my shown
HCP range is wider than four points. An 18-19 2NT rebid (or a 15-17
1NT) has already told partner; his game bid after it is a sign-off.
Reported by another agent (1x-1M-2NT-3m NMF ...-4M asked with every
18-19 opener). Tripwire (--limit 50, all scenarios): 33 boards stop in
game instead, contract errors 246 -> 159.

## The card's quantitative 4NT (2026-10-05)

The quantitative 4NT rules here read `slam.quantitative_4nt.play`
(default on; every PBS card has it on): with it off, 4NT is not bid
quantitatively and the hand passes or bids on as the other rules say.
Since the slam-tools batch (2026-10-05) the quantitative 4NTs in
notrump/ (one-nt, stayman, jacoby-transfers, two-nt-responses) and
base/ (rebids, responder-rebids, strong-openings) are gated too, each
with one condition, `when quant_4nt` (the define here, reading this
module's `q4n`). No stock card turns it off, so nothing changes on the
corpus; slam-entry.test checks 1NT and 2NT with it off (3NT instead).

## Fast arrival stands aside where systems are on (2026-10-05)

The fast-arrival agreement (`cheapest(x)` "Agrees x: slam interest")
claimed 3♥ after 2♣–2♠–2NT, where opener's 2NT showed three or four
hearts: since systems are on there (one-nt.notes.md) 3♥ is a transfer,
and the reading took the agreement. Its context now has
`!we.systems_on` (partner's last call is our system's notrump).

## Working values opposite a shown shortness (2026-11-07)

Rick, 2026-11-07 (bridge-classroom-bug-artifacts #83/#84, modified
Jacoby 2NT):

> "keycard should be the stronger hand. the idea of the relays is it
> will allow us to find low HCP slams when there is a good fit. one of
> the hands had 4-5 weak spades in responder's hand, and opener had a
> spade void, i think, which means all the combined HCP are 'working',
> which is the goal of this system (and the standard jacoby 2nt, and
> splinter bids). this may be a concept we haven't introduced yet."

The concept is now the engine's: `wasted_hcp` (my K 3, Q 2, J 1 in a
suit partner has shown at most one card in, `partner.x.max <= 1`; the
ace 4 too opposite a shown void, `partner.x.max = 0`; an ace opposite a
singleton works), `working_hcp` (`hcp - wasted_hcp`), and
`we.working_hcp` (mine plus `partner.working_hcp`: his HCP shown, less
what he might waste opposite a shortness I have shown). Defines here:

- `shown_short`, `shown_void`: partner has shown a singleton or void
  (a void) in some suit.
- `working_count(t)`: `tp(t) - wasted_hcp + partner.points.min`, my
  support points less the waste, plus partner's floor. It leaves out
  partner's shortness, which opposite small cards is the point.
- `working_slam(t)`: 23 or more opposite a void, 27 opposite a singleton.
- `stronger_hand`: my HCP at least partner's shown floor (Rick: "keycard
  should be the stronger hand").

**Calibration** (compare `--par-all` on Jacoby_2N, Jacoby_2N_Leveled,
Jacoby_2N_4x_void(_Leveled), Splinters, Splinters_By_Opener,
Splinters_after_Minor, Slam_After_Major_Fit, Gavin_Strong/Weak_Splinter,
500 boards each, 5,000 boards; verdict the bidding side's contract
errors, `errors_diff.py`, both halves agreeing), with modified Jacoby on
(`major_openings.jacoby_2nt.modified=true`), void / singleton:
26/26 −8 (halves differ), 26/28 +83, 26/29 +81, 26/27 +116, 25/28
+171, 25/27 +204, 24/27 +238, **23/27 +287**, 22/27 +290; a single
threshold 28-32 lost 60-130. Opposite a void nearly every hand without
honours there asks, and keycard stops when two are missing. On the
standard card (Jacoby's 3x shortness): 23/27 +99 (halves +46/+53), 26/28
+76. A flat 26 opposite a singleton was the costly mistake: a 14-count
opposite a minimum's singleton queen went down in six.

Tripwire (all scenarios, `--limit 50`, 17,100 boards, PR #81's rules
against these): 33 boards changed, every one a Jacoby 2NT auction after
opener's 3x shortness (Jacoby_2N*, Splinters, Gavin_Strong_Splinter,
DOPI_ROPI, Soloway, Tislevoll, ...); the bidding side's contract errors
+24 (halves +7 / +17, agree), distance from par +16.

## The notrump opener does not ask (Rick, 2026-11-28)

`nt_opener_limited`: I opened, I have bid notrump naturally, and my
shown HCP span three points or less, 21 at most (the 1NT and 2NT
openings, the 1NT and 2NT rebids; not the 2C-2NT rebid). It is public,
and it guards the general asks: rkcb-1430.bid's four 4NT blocks that
choose (not the read-only one in competition), minorwood.bid and
kickback.bid. Rick: "normally NT opener doesn't ask for keycards - their
hand is so limited and responder's is not, so opener can cue bid but
normally won't ask for keycards." It refines the 2026-11-24 ruling
("the stronger hand asks"): with a limited opener, responder is the
captain (2026-11-25). "Balanced" is not the test, because a 1NT opening
may hold 5-4-2-2. Left alone: strong-openings.bid:222, a BBA-style rule
for the 2C opener's 4NT after 2C-2M-2NT-3M, outside the definition.

## The 2C opener's notrump rebids (Rick, 2026-11-28)

Rick extended `nt_opener_limited` to the 2C opener's limited notrump
rebids. The 21 HCP cap is gone, so the test is: I opened, bid notrump
naturally, and my range spans three points or less. That covers
2C-2D-2NT (22-23), 2C-2D-3NT (24-27 on 21GF, 24-25 on Brill) and
2C-2NT-3NT (22). After a positive response (2C-2H-2NT, 2C-2S-2NT,
2C-3C-3NT) opener's notrump reads 22-32, unlimited, so he may still ask.
The 2C-2M-2NT-3M BBA-style 4NT (strong-openings.bid:222) is left as BBA
plays it, under `general.style=bba` only.

The 4NT asks inside the control dialogue (rkcb-1430.bid `asked
control`, `answered control`) and Kickback's are guarded too, so
responder asks.

Measured on 100,000 random deals against the combined bottom-review
(83c9b2b): the acting side's contract errors are -79 IMPs over 52
boards (halves -70 / -9, agree), distance from par -72. The loss is
opener's 4NT given up: 7 boards where opener now passes partner's 4S
(-24), others where he signs off instead of asking. Kept as Rick's
ruling; the follow-up (responder's asks after opener's control bids,
and opener's moves above game) goes to the higher-level work.

Tried and dropped: letting the notrump opener open the control-bid
dialogue with every side suit covered (instead of 4NT). It cost another
37 IMPs (-116 over 83 boards with it).

## Rebalance step 4: slam entry (2026-12-03)

Where our slams went missing on the 100k random deals (tools in
`bcc-worktrees/rebal-slam-runs/tools/`): with 33-34 HCP between us we
bid slam 58-65% of the time when we ended in notrump (BBA 87-97%), and
2,033 boards where BBA bid a slam we did not cost 24,417 IMPs against
600 / 6,768 the other way. The leaks were missing routes, not counts:

- **Four of partner's minor agrees it** (the fast-arrival block): after
  a jump shift or a 2/1 (1D-2H-3C, 1D-2H-3D) responder had no raise
  below game and bid 3NT on slam values. On the slam count itself
  (30/31/32), not the interest one, since it passes 3NT; not opposite a
  notrump range of four points or less (the systems decide there).
  **+710 IMPs** in the acting side's contract errors (halves agree),
  par +721, about 175 boards.
- **6NT / 7NT on 33 / 37 HCP between us** (mine and partner's floor),
  no suit agreed or shown, no five-card major either side, not opposite
  a narrow notrump range, not for the 2C opener: +13 on 17 boards. A
  first version at 32 and without the exclusions jumped over Stayman,
  the transfers, Gerber and the strong 2C (40 test failures); the
  narrow version is kept as a catch, the size of the leak is in the
  routes above.

## Backlink from honours to HCP: rejected (Rick, 2026-12-10)

An engine change (local commit `backlink-honours`, not merged) tied the
honour knowledge back into the HCP range and the lengths: the honours
left bound the HCP (at least the poorest holding, at most the richest
plus four for the jacks), so three keycards with no queen read as 12+
HCP. Measured against today's engine:

- 100,000 random deals, offset 1: -7.9 IMPs on 4 changed boards; the
  halves disagree (0 / -7.9).
- Offset 2: 0 IMPs on 1 changed board.
- BEN paired match: 0 of 10,000 boards changed.
- bid test: two cases change, both for the worse. gerber.test:21
  (KQ3.KQ2.KQ84.KJ3, `1NT P 4C P 4D P`: 5C to 7NT) and
  weak-two-responses.test:124 (KQJT3.AK8.6.AKQJ, `2D P 2NT P 3NT P`:
  Pass to 4NT).

Rick rejected it. The higher floor feeds cuts set on the old floor (the
Gerber grand cut, the weak-two 4NT band; notes there), which would need
re-setting first, and nothing gained. Data: bcc-worktrees/bl-runs/ on
Rick's machine.

## The slam bands on partner's total points (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 2): group 1 moved this module's combined-value literals onto the HCP form of the band, `strength(X, hcp)`, partner's likely HCP floor. Here they read his likely total points, `strength(X, points)`: a long suit or shortness of his counts toward slam. Measured family by family with one batch of all 17 group 1 files (bottom-review 53732c0, rbb 26ce817), the changed boards attributed by the rule at the first differing call, the actor's contract errors p-weighted (errors_diff, p default):

- The 100k, offset 1: +79.0 IMPs on 57 boards (halves +50.0 / +29.0); offset 2: +75.8 on 53 (+50.8 / +25.0); c50 +36 on 15. The 6NT entry on 33 between us (slam-entry.bid, "Small slam in notrump").

The three slam families landed together on bottom-review d62e558 (pack #184), confirmed against that base: the 100k offset 1 +297.0 IMPs on 114 boards (halves +132.0 / +165.0, agree), offset 2 +262.8 on 109 (+170.8 / +92.0, agree), c50 +228.0 on 40 (+90.0 / +138.0); bid test 4113/4113. The other group 1 families stay on HCP: new-minor-forcing loses on total points (-25.6 / -20.5, as the NMF pilot did) and more with the vulnerable game (IMPs, -35.6 / -27.8, halves agree); responder-rebids -5 / -6 on one board; the rest change no random board.

### The BEN match check (Rick 2026-12-10)

The BEN match (10,000 Pavlicek deals from 5,000,000, 21GF-GIB with meanings) was first read as #184 losing about 67 IMPs on 9 boards. It gains. `match.py --paired` then printed RUN2's A minus RUN1's, RUN2 being the `--paired` argument, and the pairings were run as `--run NEW --paired OLD`, so a negative sum there meant the new rules won (rusty-bidding-bot's fix of 2026-12-10 makes it print RUN minus PAIRED, so `--run NEW --paired OLD` now reads NEW minus OLD directly). Per board, A's IMPs with #184 minus without, identical in both pairings (prim-runs/ben-pbase vs ben-nto25, and the floor agent's .rbb-cache/match/base3d62e558 vs tpslam8b5d970; totals -11589 and -11555): **+34 IMPs on 9 boards**. The nto25 pairing's -50 on 11 is +50 by the same sign, the 2 extra boards being #187's 1NT-overcall advances (+16). The first differing calls replay on bottom-review 2d228f7 with rbb 0.22.0 (`call --batch`, `--rules-at f996bab^1` for the before state).

- slam-entry 6NT, "Small slam in notrump: 33 between us" (slam-entry.bid:396): 5705 +11 (31 HCP and a seven-card diamond suit, 6NT made 13 over 3NT), 8015 +14 (33 HCP, over 2D inverted), 8874 +13 (34 HCP and a void, over 1H), 756 0 (34 HCP, 6NT down one where the old auction's 6H also went down one), 3346 -12 (2C-2D-3C, responder's 11 HCP and the opener's 22: 33 HCP exactly, the rule's own textbook count, but 10 tricks in notrump; par 6S on a 4-4 fit).
- over-3nt 4D, "Slam try: six or more diamonds" (over-3nt.bid:58): 2999 0, 7430 0, 3850 -3. Partner answered 4NT "No fit" (over-3nt.bid:107) every time and the trier passed. 3850 lost 3 by the extra undertrick in 4NT, played from the wrong side (12 tricks by South, 8 by North); 2999 and 7430 stopped in 4NT with 6NT and 7NT cold.
- rkcb-1430 7S, "Grand slam" (rkcb-1430.bid:389): 6203 +11 (7S made).

No guard: the one real loss (3346) is a deal with 33 real HCP that would fail by any count, and the guards proposed (total points only with a known fit, HCP for a notrump slam, no 6NT with a four-card major) would remove 5705, 8015 or 8874 (+38) to save it. Held, nothing changed. A follow-up for the slam try: after "No fit" the trier's 6NT counts `hcp + partner.hcp.min >= 34` (over-3nt.bid:109), so his long suit's tricks are not counted (2999: 32 HCP and seven diamonds; 7430: 34 HCP, the trier's floor reading of partner too low); not measured.

## The unlimited responder's notrump slam (2026-12-14)

Weak jump shifts became the 2/1 card's default (Rick 2026-12-14, pack #310): every strong responder starts at the one level. On the unbiased sets of strong one-level responders (S-SOLN, 667 deals, responder 15-16; S-SOLU, 1,333 deals, 17-24; Pavlicek, dealer N, opener 12-19), bottom-review 7717321 lost about 400 IMPs against the old strong 15+ jump shift (the actor's contract errors, p default; halves agree). By what the old arm reached and we did not: minor-suit slams about 390 IMPs gross (3NT or five of the minor where six of it made), a major fit where responder bid game with no try 181, a major fit never agreed (3NT) 104, notrump slams with 33 HCP and no fit 93, opener's game passed by an unlimited responder 91, contested 94; against that, slams we bid and the old arm did not, -457.

The notrump part is the first fix. Responder is captain once opener has limited his hand, but his notrump calls had no slam route above game: the quantitative 4NT here is for reading only (priority -60), and the 6NT on the count leaves out a partner whose range is four points or less (the captain's very position) and every five-card major. The new block (`responder_named` ...): 6NT on 33 HCP on partner's floor, a quantitative 4NT on 33 on his top where we have bid notrump and 4NT is safe on his floor (28), both semibalanced with no fit responder can see and no major partner may still fit; not opposite a 2C, a notrump opener or his strong notrump rebid, and the 4NT not over his major (there it is the new minor keycard ask).

- The strength bands (`strength(hcp, hcp) = slam_invite`) were tried first: on partner's likely range they invite only from 20-21 opposite a 1NT rebid. HCP on his shown range instead.
- Without the 4NT safety, 15-16 invited opposite the wide answers to the fourth suit and went down in 4NT: the all-strengths pool -94 IMPs (halves agree).
- The final rule, against 7717321 (`compare --par-all`, errors_diff, p default): S-SOLU **+88.9 IMPs on 30 boards (halves +50.9 / +37.9, agree)**; S-SOLN 0 (no board changes); S-OL12 (2,400 Pavlicek deals, opener 12-19 not a 15-17 notrump, responder 12+, all strengths) -2.1 on 16 (halves +29.9 / -32.0, differ). Tripwire, `compare --limit 50` of every scenario: +113.9 on 37 boards (halves +61.9 / +52.0, agree), all in slam scenarios (Gerber_By_Responder 7, the Soloway sets 13, Minor_Suit_Opener_Balanced_Response 3, Reverse_After_Two_Over_One 3); bid test 4855/4855.

A second prototype, the minor agreement in a game force on the slam layer's verdict as well as the count (`we.worth_yes` / `we.worth_ask`), was neutral (S-SOLN -5, S-SOLU -6, S-OL12 +17, halves differ) and is not in this change: with the verdict in `shows`, opener read responder's 4m as weaker and signed off in five where he used to ask. At responder's last decision on the 83 minor slams missed, the layer said "yes" 65 times (+265 IMPs) and "no" twice (-26): the verdict is right, the route needs the asker to be responder or the reading kept.

## Responder captain opposite a narrow range; partner's long-major game (2026-12-14)

Two follow-ups to the one-level classification above, both about who decides:

- **Narrow-range exclusions only opposite a notrump opener.** The 6NT / 7NT on the count and the minor agreement in a game force left out any partner whose range was four points or less, written for his 1NT, 2NT and 2C-2D-2NT where the notrump systems decide. That also left out a 1NT rebid, a minimum suit rebid and a jump rebid, where responder is captain (BIDDING-MODEL 2). Now `partner_nt_opener` (he opened, named notrump and no suit, range four or less) and his strong notrump rebid (2NT/3NT two points wide, which has its own calls) are the exclusions; the 6NT / 7NT also need no major fit I can see (1NT-2C-2S: 6S, stayman.test).
- **Keycard over partner's limited game in his long major** (rkcb-1430.bid): 1H-1S-4H (19+ with six hearts) was passed with 17-18 and 7NT cold. With no eight-card fit, responder asks in his suit when the slam layer says the slam is worth asking for (`we.worth_ask` / `we.worth_yes`; it reads his six trumps and my shortness).

Measured against #312 (958c32d), the actor's contract errors, p default: S-SOLN +7.0 on 5 boards (halves +4.0 / +3.0), S-SOLU **+135.0 on 22 (+55.0 / +80.0)**, S-OL12 **+92.0 on 16 (+42.0 / +50.0)**, tripwire `compare --limit 50` +56.9 on 16 (+21.0 / +35.9); all halves agree. bid test 4855/4855 before the three new cases.

## Minor fit: the hand that sees it asks (2026-12-14)

The largest group of the one-level loss: minor-suit slams the strong jump shift reached and we did not (about 390 IMPs gross; 3NT or five of the minor). At responder's last decision on 83 of them the slam layer said "yes" 65 times (+265) and "no" twice (-26). Putting the verdict into the 4m agreement's `shows` (trial V3) was neutral: opener read the agreement as weaker and signed off. Now responder, who sees the fit, asks himself (rkcb-1430.bid, "Keycard ask in ♦/♣, the fit I see", `minor_layer` in slam-entry.bid), priority 1 above the game calls:

- the public part is the fallback minor asks' (`kc_open`, no major fit shown), so partner reads the ask the same way; the verdict is a private `when`;
- responder only, on the one-level route after opener's rebid (not after a 2/1: there it turned 6NT into 6m, -41 on S-SOLU; not opposite a notrump opener, a weak two or a preempt), no major fit I can see, `kc_safe`; no blind six;
- the agreed-minor ask in a game force (4m agreed, then 5m stood) also takes the verdict, for responder;
- not after our notrump (4NT is quantitative there: the 1NT rebid stays with #312's notrump rules); covers the jump rebid (1D-1H-3D) and responder's own minor raised.

Against #313 (4db2831), the actor's contract errors, p default: S-SOLN **+19.0 on 7 (halves +6.0 / +13.0)**, S-SOLU **+69.0 on 24 (+22.0 / +47.0)**, both halves agree; S-OL12 -14.1 on 13 (-32.1 / +18.0, differ; six boards where 3NT over opener's 3D became a failing ask, -43); tripwire +4.0 on 11 (-6.0 / +10.0, differ). bid test 4861/4861.

### Design note: a notrump slam primitive (not built; 2026-12-14)

The responder's notrump block keeps three numbers: 33 HCP (`slam_sure_nt`, `slam_possible_nt`), 28 for a safe 4NT (`four_nt_safe`), and `partner.hcp.min <= 19` to leave out a 2C opener. Rick's rule (no named numbers; judgment in primitives) asks for a notrump twin of `we.slam` / `we.worth_*`:

- **Inputs.** My hand: HCP, tens, the longest suit's length and quality (A-K-Q count), semibalanced or not. Partner: the shown HCP range and its likely ends (the sample `likely_hcp` reads), shown lengths, balanced or not. The fits either hand can see (the primitive answers "no" with a known eight-card fit: the suit primitive owns those). Scoring and vulnerability.
- **Layer 1, `we.slam(N)` / `we.game(N)`.** The chance of 12 tricks (and of 10, for the 4NT invitation's floor) in notrump over the hands partner may hold, from a double-dummy table of the 10M Pavlicek index aggregates keyed by combined HCP (24-40), the longest suit of the pair (length 5-7, quality 0-3), and the shape class (both semibalanced, one not). The same table at his likely top gives the invitation's odds.
- **Layer 2, `we.worth_yes(6, N, c)` / `we.worth_try(6, N, c)`.** Yes: 6NT now (the break-even p* of 6NT over 3NT at the scoring and vulnerability). Try: invite (quantitative 4NT) when the slam pays at his likely top and 4NT is no worse than 3NT on his floor (the 10-trick chance replaces 28). No otherwise.
- **The 2C exclusion** becomes captaincy: no slam move when partner is captain (his range wide, mine limited) or his own range alone reaches the slam level. That needs the captain side state (BIDDING-MODEL 2), not a number.
- **Tests,** as for the suit primitive: calibration curves with halves on slam-zone index deals (combined 28+ HCP, no eight-card major fit), EV of 6NT / 4NT / 3NT by scoring, then the rule sites read the words. The over-3nt and responder-rebids notrump counts (`hcp + partner.hcp.min >= 33/34`) move to it in the same pass.

## Captaincy from the engine (2026-12-14)

Rick (2026-12-14): captaincy is a fundamental attribute of an auction.
The engine keeps it as state (rbb `we.captain`, rule language 8): the
captain is the partner of the first of us to limit his hand; while neither
has, it is uncertain. A call limits its bidder when it is a pass he was
free to make (a passed hand), a sign-off (`sets ask=signoff`), or a bid
that leaves his HCP, total points or support points in our suit within six
values (1NT, a single or limit raise, a jump raise, a weak two).

The rules read it in `may_start_slam` / `may_ask_keycards` (slam-entry.bid):
the limited hand never starts a keycard ask or a control bid outside a game
force; once the captain has started control bidding, the limited hand may
go on to the keycard ask (the captain's control bid promised the values).
Inside a game force the gates are left off: there the honest ranges narrow
as the dialogue goes on, and gating every game-force ask on the first
narrow range lost -35.6 IMPs on the `compare --limit 50` tripwire (50
boards, halves -19.5 / -16.1), mostly a limited hand cooperating with the
captain's slam try that was not a control bid (1NT-2C-2S-3H-4D, a 2/1 with
opener's minimum rebid).

Measured (one binary from rbb `captaincy`, bottom-review dafae06 as base,
actor's contract errors, p default):

| set | changed | verdict (halves) |
|---|---|---|
| tripwire `compare --limit 50` | 4 | 0.0 |
| S-LR (2,000 deals reaching 1M-3M) | 0 | 0 |
| S-RST (1x-1M-2M/3M) | 6 | 0.0 (slams on them 3 bid, 2 made -> 0) |
| S-OST (1M-2M/3M, opener 15+) | 0 | 0 |
| language 8 alone (no rule change) | 0 | 0 |

The Stayman and relay boards where the earlier proxy ("partner opened and
my support points span four or less") cost -95 (Slam_after_Stayman 12,
GIB_1N-P-2C 34, Vics_2C_Relay 12, Lebensohl2 1, ...) are unchanged; the
game-force version changed eight of them (GIB_1N-P-2C 34 -12, Lebensohl2
1 -11, Slam_after_Stayman 27 +11, Two_NT_in_Fourth_Seat 39 -4).
The S-RST changes are 1x-1M-3M-4M-4NT by the jump raiser, now a pass.

**Width and preempts (Rick, 2026-12-14, later the same day).** A limiting
range is about four points: the engine's `LIMIT_WIDTH` is 4 (high less
low), read at the likely ends of HCP and total points where the honest top
is the likely one (so a strong 2C's 22+ stays open), and on support points
in the agreed suit or the suit just bid. 15-17, 6-9, 10-12, 18-19, a single
raise's 6-10 and a minimum rebid (honest 10-15, likely 11-15) limit; a
forcing 1NT's 6-12 does not, and responder's next call does (2M, 2NT, 3M:
rbb interpretation tests). Against the six-value width, on 1,500 tripwire
auctions, the calls that no longer limit are mostly two-level simple
overcalls (12-17 total points), opener's six-card rebid "any strength",
competitive raises over a double, splinters and game-forcing 3NT rebids;
three new ones limit (a weak raise after an overcall, a 1NT overcall's
partner, 1S-1NT-2C-3C).

A preempt limits whatever its range: its rule `sets limit=preempt` and the
engine makes partner captain. Marked (170 rules): weak twos and three- and
four-level preempts (preempts.bid), weak jump shifts (responses.bid,
after-interference.bid), weak jump overcalls and preemptive overcalls
(overcalls.bid, vs-1nt.bid, their-1nt-overcall.bid, vs-preempts.bid,
two-suited-overcalls.bid, including the preemptive jump cue bids),
preemptive raises (advances, after-interference, vs-takeout-double with
BROMAD, Bergen's and the weak jump raise, weak-two-responses, responses'
4M, Polish two-suiters' and two-suited overcalls' raises), Gambling 3NT,
Namyats (a strong preempt, 8-9 tricks), and Precision 2D's preemptive
3H/3S. Left out: openings that may be weak or strong or are artificial
(Multi 2D, Polish two-suiters, mini-Roman, Benjamin 2D, Flannery and the
Precision 2D opening itself, which limit by range where they do). The
weak twos and three-level preempts already limited by range in practice;
the marker makes it hold whatever the card's range.

Re-measured with this engine and the markers against dafae06: tripwire 3
boards changed, 0 IMPs; S-LR 0; S-RST 6 boards, 0 (3 slams bid, 2 made ->
0); S-OST 0. bid test passes.

**Splinters (Rick, 2026-12-14).** Responder's splinter is a limited
raise, so opener is the captain: responder's direct splinters over a
one-level opening (splinters.bid: 1H-3S, 1M-4x, over 1M (2x), 1H (1S)-3S,
1m-3x, 1D-4C) `sets limit=splinter` (rbb #193). Opener's splinters are not
marked: opener is unlimited, and a later splinter by an unlimited
responder (1x-1M-2M-4y, 2/1 auctions) is a slam try, not a limit. Inside a
game force the limited hand still cooperates, but it no longer asks over
the captain's sign-off in game (`captain_signed_off`: 1H-3S-4H passes).
Measured against dafae06: the splinter scenarios (Splinters,
Splinters_after_Minor, Splinters_By_Opener, Gavin strong and weak, 2,500
boards) unchanged; tripwire 5 boards, -7 (halves -3 / -4: 2NT then
4H-4NT by the 2NT opener, and a 2/1 minimum rebid's 4NT); S-LR, S-OST 0;
S-RST 6 boards, 0.

The tripwire's -7.0 (2NT opener over 4H -4; 2/1 opener after a minimum
rebid -3) was accepted by Rick 2026-12-15 as rule-consistent: the limited
hand never asks for keycards.

Open item: revisit at the we.game/slam balance step: may a limited hand
at the top of its range ask?

**The gates restrict our choice, never our reading (2026-12-15).** The
v0.27.0 release check (rules 45) found partner's calls from the limited
hand unread: the gates sat in the public part of each rule's `when` (and
in control-bids.bid's context `when`), and a reader rules a rule out when
a public part fails (LANGUAGE.md section 8). So with BBA (or a robot in
the Brill seat) as the limited partner, his 4NT was "no rule" and we bid
"back to the agreed suit" (7 positions on 21GF-GIB), and his control bid
was "no rule" and we passed a game force (Drury, help-suit and two-way
tries, splinters: most of the release check's "slam move became Pass").
Each gate is now OR-ed with `gate_reader`, a condition on the caller's
hand no hand meets and a reader cannot judge (the `read_only` device of
rkcb-1430.bid): the chooser meets the gate or nothing, the reader keeps
the rule. Re-asking every position where v0.27.0 changed our call from
v0.26.0 (`--limit 20`): 27 of 39 on 21GF-DEFAULT (24 of 36 on 21GF-GIB)
go back to v0.26.0's call, each one a partner's control bid or 4NT that
v0.27.0 left unread. The 12 that keep v0.27.0's call are our own limited
hand not starting (Jacoby_2N_4x_void, Gavin_Strong_Splinter, ...). Tests:
the 7 keycard positions (rkcb-1430.test) and 1H-2H-3H-3S (control-bids.test).

**Superseded (Rick, 2026-12-20).** The limited hand no longer asks for
keycards after the captain's control bids: it tells, the captain asks
(`may_ask_keycards = may_start_slam`). Facing a limited hand the captain
in a major decides by the survey (`captain_slam_pays`, `captain_survey`),
not the count. Rulings, rules and measurements:
control-bids.notes.md, "Captain and limited hand, by role".

## The notrump slam on the count stays out of the notrump systems (2026-12-15)

The conv-priority baseline review (Rick, 2026-12-14: a convention's
follow-ups outrank the generic rules in its auctions) found the "33
between us" 6NT and 7NT applying opposite our 1NT or 2NT opening after
Stayman's answer or a completed transfer: `partner_nt_opener` counts
those answers as a suit he named. The 6NT is the same call as Stayman's
and the transfers' own 6NT, and partner read it by the generic rule
(1NT-2D-2H-6NT: "33 between us, at most four hearts" on a hand that had
shown five). The 6NT now needs `bid_naturally`: a natural call of mine,
or partner has bid no notrump. In the notrump systems the conventions'
6NT makes the call, and partner reads it as theirs. The 7NT stays: the
systems have no grand of their own (gating it too cost 13 IMPs on 1 of
2,000 1NT deals with a 16-22 responder).

Tried and dropped: keeping the 6NT/4NT on partner's floor away from a
six-card suit (to leave FSF's, NMF's and Soloway's "six or more, slam
interest" calls to that hand). It lost -31 IMPs on 2,000 strong
six-card responders (halves agree), mostly the direct 6NT opposite a 2C
or one-level opening. Measured (rbb 0.27.0, base 5c77ec3): the 1NT pools
2,000 deals x 21GF-GIB / 21GF-DEFAULT, 0 calls changed (the change is in
the reading); scenario tripwire `--limit 50`, 2 of 17,205 boards changed,
-4.0 IMPs (two Precision 1C boards, halves differ); BBA replay: no new
"(no rule)" (212 positions, 623 calls, before and after).

## The gate on the notrump slam is the chooser's (2026-12-17)

The rbb v0.28.0 release check (BBA's auctions, read by v0.27.0 and
v0.28.0) found partner's 6NT after 2C-2D-4NT (balanced 28+) read by no rule
on every stock card: `bid_naturally` sat in the 6NT's public `when`, and
after his notrump rebid I have named nothing. The gate now holds for the
reader only where a convention has a 6NT of its own; after partner's
strong notrump that no system follows (`nt_systems_off`: 22 or more, a
range five or more wide) it is OR-ed with `gate_reader`, as the captaincy
gates are. A plain `| gate_reader` gave the generic 6NT (priority 1) the
reading over the transfers' 6NT (priority 0) after 1NT-2D-2H, and the
conv-priority sweep flagged it over Gambling 3NT's follow-ups. Calls we
choose are unchanged. Open: responder with 5-8 after 2C-2D-4NT passes,
because the chooser's gate leaves him no 6NT.

## The slam odds as played: `slam.make`, `slam.make_rate.*` (2026-12-21)

Both sources of the slam odds (the table and the trick counter, `slam.odds`) estimate
double-dummy (DD) tricks, and real declarers fall short of DD near the line. Rick approved a
tuning value for the chance that the slam makes as played, by the DD margin (DD tricks minus
tricks needed): `slam.make` (`dd`, today, or `played`) and the rates `slam.make_rate.m2`
(margin -2 or worse), `.m1` (-1), `.m0` (0) and `.p1` (+1), in percent; two or more over always
makes. The engine applies them where the odds are formed, so `we.slam`, `we.grand`,
`we.worth_*` and the ask's expected value read them under both sources
(rusty-bidding-bot docs/TRICK-COUNTER.md section 18, PRIMITIVES.md 5.3).

- Common file: the experts' rates, 5, 21, 84 and 97. Expert play from an internal deal
  database, double-dummy tricks from bridge-solver, 2026-12-21 (summary rates only; the data is
  not committed).
- `brill` profile: CardBot's, 7, 18 and 81 (97 as the experts'): CardBot played the deals with
  the expert lead and defence until declarer's play diverged (rbb `.rbb-cache/expert-vs-cardbot`,
  2026-12-21; summary rates only). The seat's default card, Brill-GIB-BBO, plays
  `general.system = brill`, which picks this profile.
- Notrump rows (experts 80, CardBot 75 at margin 0) are not read: the odds are for a suit.
- `slam.make` stays `dd` until the A/B is read; the rates are declared so a side can play them
  (`--set tuning.slam.make=played`).

## Counter odds are the default (Rick, 2026-12-21)

`slam.odds` defaults to `counter` (the trick counter, rusty-bidding-bot docs/TRICK-COUNTER.md
section 18); `table` stays selectable. Basis, summary figures only: on the slam benchmark (16,935
cases) the counter's regret is below the table's at the same information in every stratum, both
halves (about 0.28 against 0.63 IMPs a decision; eight-card fits 0.32 against 0.50), and its
square error on P(12+) is a quarter to a fifth of the table's; on 6,000 slam-zone deals of real
auctions, counter against table, the bidding side's contract errors gained +186 IMPs over 105
changed boards (halves +80 and +106). No profile overrides it: `tuning/brill.toml` does not set
`slam.odds`. The WASM build falls back on the table (the counter is native only).

## Make rate: played by default, dd on the Brill card (Rick, 2026-12-22)

`tuning.slam.make = played` is the common default (experts' rates 5/21/84/97). `tuning/brill.toml`
overrides it to `dd`; its CardBot rates (7/18/81/97) stay recorded but unused.

Evidence (captain-survey set, 2,832 boards, counter odds, NS play `played`, errors_diff, p default):
21GF-DEFAULT +120 IMPs (halves +30 / +90; MP +105); Brill-GIB-BBO with the CardBot rates -37 IMPs
(halves +32 / -69; MP -49), fewer small slams bid (711 to 695). The random slam-zone sets were
neutral (too few boards change). Slam odds `counter` also works in WASM (about 125-145 ms a call).

## A void in partner's suit, and no ask with a void (Rick, 2026-12-22)

- `no_void`: a hand with a void rarely asks Blackwood, since the answer
  cannot say whether partner's keycard is the ace wasted in the void
  suit (control bids instead, or Exclusion where the card plays it).
  Narrowed to a void in a suit partner has shown four or more of: over
  a single or limit raise the void hand has no control bid, so any void
  meant game (measurement below and in game-tries.notes.md).
  Used by the captain's ask (rkcb-1430.bid) and the asks after a slam
  help-suit try (game-tries.bid).
- `misfit_cost`, behind `tuning.slam.misfit_void` (off): a void in a
  suit partner has shown four of costs one point of my slam count, five
  or more two, in every `count_*` here and in the slam try's floor
  (game-tries.bid `slam_try_pts`). The idea is Micro Bridge's short-suit
  valuation (Micro Bridge, JCBL, MIT licence: `asmSheval.pas`, the
  SHEVAL routine; cited from rusty-bidding-bot `.rbb-cache/microbridge/judgment-catalogue.md`,
  no code copied). Our counts are already by role (the long-trump hand
  counts HCP plus length), so the discount mostly bites on the short
  hand's support points and on the long hand facing a shown second suit.
  On board 232 (1D-1S-2S) it did not bite while the rules took 1D as three diamonds; since Rick's 2026-12-22 ruling they play it as 4+ (`four_shown`, base.notes.md) and it does: South bids 4S.
- What the survey does with partner's honours opposite a void: under
  `slam.odds = counter` partner's hands are dealt from what he has shown
  and counted card by card, so a diamond K or Q opposite the void wins
  nothing; no point rule is needed for it. On 232 the counter on the
  actual pair gives 11 tricks (P(12+) 0); the survey's optimism came from
  partner's range, not from wasted values.

Measured 2026-12-23 (both switches on over rules 1 and 2, same sets as
game-tries.notes.md): no change on CSel, GT1 or HSel-but-one board
(+11), GT2 -11 on two boards. Too rare to judge here; stays off. The
any-void ask ban cost 257 IMPs on CSel, so `no_void` is narrowed to a
void in a suit partner has shown four or more of (game-tries.notes.md
has the table).

## Sources

- Rick's rulings, as recorded in rkcb-1430.bid ("The ask", the 33-point
  test and no two bare suits, 2026-09-23) and control-bids.bid (the
  control treatment and first-or-second-round controls, 2026-09-25);
  slam-catch.notes.md for the 33 support-point threshold.
- The 18-point fallback facing a game force: rkcb-1430.bid, "The ask".
- Combined 33 points for a small slam: standard practice, not yet cited.
- BBA's slam decision, measured by made hands on the bare SAYC card
  (2026-09-30, "Phase A" above, the `probes/slam-*.toml` specs and
  `probes/tools/slam_measures.py`): support points on partner's floor,
  50% at 31-32; the vanilla random set (95,558 deals) for where it
  matters.
- BBA's method, in its author's words (Edward Piwowar, public issues on
  github.com/EdwardPiwowar/BBA, read 2026-09-30): a deterministic single
  dummy trick estimate over constructed hands (#706, #297, #608, #178),
  slam as a calculated bid on a threshold (#416, #363, #644, #839), 33 HCP
  for 6NT (#1000), a grand on 13 counted tricks (#1236). Testers'
  requests from the same issues (Thorvald Aagaard, ThePokerDude: #799,
  #723, #1041, #89, #644) are marked as theirs above. Behaviour only; no
  BBA code was read.
- The reconstructed count and its agreement with BBA: placement surveys
  `probes/slam-var-*.toml` and `probes/tools/slam_count.py` (2026-09-30);
  par on the vanilla set, the corpus and the 21GF random set (same date).
  Par kept the built rule.
- Rick's guidance, 2026-10-01: declarer points for the long-trump hand,
  support points for the other, both with a 4-4 fit; 2C-2H-3H is the 22+
  hand; 1H-2D-3H implies the fit for responder's 2+ hearts; the hand that
  sees a fit through a new suit revalues; responder's 3S after 1S-2D-3C;
  the tricks-not-points exception (open). Dummy points (HCP + shortness)
  and declarer points (HCP + length) as such: standard practice, not yet
  cited.
- Probes, 2026-10-01, BBA bare SAYC: `probes/slam-2C-2H-opener.toml`,
  `probes/slam-1S-2D-3C-resp.toml`; the controller's `open-1D-1H` grid
  (BBA's 4H over 1D-1H from 18-19 dummy points). Re-run with the new
  rules: `slam-2C-2H-3H-resp`, `slam-1H-2D-3H-resp`,
  `slam-1D-1H-4H-resp`, `slam-1S-2D-3C-3S-opener`.
- Measurements, 2026-10-01: the vanilla SAYC random set (95,558 deals),
  the corpus (170,633 boards) and the 21GF random set (100,000 deals),
  IMPs vs BBA with double-dummy par, even / odd boards, and
  `probes/tools/sideimps.py` on the vanilla set (tables above).
- Working values (2026-11-07): Rick's ruling quoted in "Working values
  opposite a shown shortness"; wasted honours opposite shortness as in
  splinters.notes.md (Wikipedia, "Splinter bid": "Axxx is ideal whereas
  KJ9x is almost worthless"); the thresholds are our corpus calibration.
- **Rick's ruling (2026-11-28):** the notrump opener does not ask for
  keycards.
- Rebalance step 4 measurements: rebalance step 4 (2026-12-03), 100k Random_Pavlicek_21GF against pack 79194a3 (bcc-worktrees/rebal-slam-runs).
- Rick 2026-12-10: the foundation pass item, total points at group 1's HCP-form sites; measured on the two 100k random sets (offsets 1 and 2) and their IMP rescoring, adopted by the adoption rule.
- Rick 2026-12-10: the BEN match check of #184 (prim-runs ben-pbase / ben-nto25 and the floor agent's .rbb-cache/match pairing in rusty-bidding-bot), the first differing calls replayed on bottom-review 2d228f7.
- The unlimited responder's notrump slam (2026-12-14): Rick's ruling of weak jump shifts on the 2/1 card (pack #310) and BIDDING-MODEL 2 (captaincy); the unbiased sets S-SOLN / S-SOLU (bcc-worktrees/sol-unb) and the all-strengths pool S-OL12 (bcc-worktrees/slamj-runs); 6NT on 33 HCP and the quantitative 4NT on the shown range are standard practice, not yet cited; the 28 for a safe 4NT is ours.
- **Captaincy (2026-12-14):** Rick's rulings of 2026-11-25 (captain =
  partner of the first to limit; a limited hand never moves toward slam)
  and 2026-12-14 (engine state; uncertain as a third state; the limited
  hand may keycard once the captain starts control bidding); the
  measurement above.
- **The slam odds as played (2026-12-21):** Rick's approval of the tuning value; make rates by
  DD margin, experts from an internal deal database (bridge-solver, 2026-12-21), CardBot from
  rbb `.rbb-cache/expert-vs-cardbot/2026-12-21` (expert lead and defence until declarer diverges);
  summary rates only, no data.
- **Rick, 2026-12-22:** no keycard ask with a void; the misfit discount
  for a void in partner's suit, approved to be tried behind a switch,
  from Micro Bridge (JCBL, MIT licence), `asmSheval.pas` SHEVAL, as
  described in rusty-bidding-bot `.rbb-cache/microbridge/judgment-catalogue.md`.
- **Rick, 2027-01-01, from Thorvald's report (Brill):** opener's 4NT
  over responder's fourth suit (`1D P 1H P 1S P 2C P 4NT`) is a notrump
  slam invitation, quantitative, not keycard: no suit is agreed (fit vs
  agreement). A read-only rule at the quantitative fallback's priority
  (-60; `when asked fsf(...), we.trump is none, no_shown_eight`) sets
  `ask=quant`, so responder answers with the notrump module's existing
  `when asked quant` (6NT with 32 total points between us, else pass);
  before this every hand passed. Our own choice of 4NT there is
  unchanged. Tests: slam-entry.test (fourth-suit 4NT cases).
