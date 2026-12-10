# over-3nt (`over-3nt.bid`): notes

## Why (2026-09-27)

Slam work, third group. Over the corpus BBA bid slam on 14,834 boards
where we did not (78% make double dummy). After the minor slam tries
over 1NT and 2NT, the largest remaining shapes were suit openings that
reached 3NT: 1a-2b-3NT (876 boards), 1a-1b-2c-3NT (557) and others,
where one partner bid 3NT with 15-18 balanced and the other passed with
15-17 and often a long suit. Nothing looked past partner's 3NT.

## Calibration (all double-dummy tables in the corpus)

P(a small slam makes), by HCP between the hands and longest fit:

| HCP | fit 7 (suit / 6NT) | fit 8 | fit 9 | fit 10+ |
|---|---|---|---|---|
| 29 | 32% / 19% | 55% / 28% | 72% / 37% | 83% / 39% |
| 30 | 53% / 39% | 71% / 47% | 83% / 56% | 89% / 59% |
| 31 | 65% / 59% | 80% / 66% | 90% / 76% | 95% / 80% |
| 32 | 79% / 75% | 89% / 83% | 94% / 89% | 99% / 95% |
| 33 | 91% / 92% | 94% / 92% | 98% / 98% | 99% / 97% |

Double dummy flatters slams; treat these as upper bounds.

## Rules and thresholds

When partner has just bid 3NT, no suit is agreed and they are silent:
6NT, a quantitative 4NT (answered by `when asked quant`), or 4♣/4♦
with six as a slam try (partner bids six with three-card support, else
4NT; then 6NT with the values). My HCP plus partner's shown minimum:

| 6NT / 4NT / minor try | full corpus (par / side) | ours-only slams make |
|---|---|---|
| 33 / 31-32 / 30 | +2,298 / +5,352 | 59% |
| **34 / 32-33 / 31 (kept)** | **+2,516 / +5,193** | 64% |
| 35 / 33-34 / 32 | +2,137 / +4,432 | |

Counting partner at his minimum, one point above the textbook numbers
is best.

## Responder after opener's new suit (2026-09-27)

The biggest group short of slam was responder's 3NT after opener's
second suit: 1a–1b–2c–3NT (772 boards), 1a–1b–1c–3NT (489),
1a–2b–2c–3NT (556). BBA reaches slam on well over half of them. The
same 6NT / quantitative 4NT now apply at responder's second call
after 1x–1y–2z, 1x–1y–1z and 1x–2y–2z (new suits).

It counts **points**, not HCP: a jump shift shows 19+ suit points, which
leaves opener's HCP floor at 10, so an HCP count never saw it. The
first try (34/32 HCP, the numbers used over 3NT) changed 10 boards.

| 6NT / 4NT, in points | full corpus (par / side) | boards |
|---|---|---|
| 34 / 32 | +189 / +515 | 48 |
| **33 / 31 (kept)** | **+504 / +1,133** | 108 |
| 32 / 30 | +993 / +1,892 | 196 |
| 31 / 29 | +1,624 / +2,886 | 342 |

The lower thresholds keep winning, and I do not trust it: the scenarios
are dealt for slam (Soloway, Minor_Game_Or_Slam, Fourth_Suit_Forcing).
On the boards where 6NT fires, at 33 it almost always holds 32+ real
HCP between the hands, and makes double dummy every time; at 31 it
fires on 29-31 HCP, where 6NT makes 17-69%. The textbook 33 stays.
**For Rick:** the rest of the gap is that opener's strength after a
simple new-suit rebid is 12-18, too wide to count on. BBA gets there by
exploring (3m, fourth suit, then 4NT); we have no slam try below 3NT
yet in these auctions.

A first attempt put the rule in one context for every uncontested
position below game. It overrode the notrump auctions' own slam
counting (Stayman, transfers, 1NT–4NT): −11,422 par, −14,314 side. The
contexts are now named auctions.

## A standalone major over partner's 3NT (2026-09-27)

Ticket basic-weak-2-b194 (Rick): 1S 2D 2S 3NT with AKQJ63.32.6.T542
should go back to 4S: the suit needs no help to keep trump control, and
the weak heart doubleton is a risk in notrump. Standalone: six to the
AKQJ or seven to the AKQ; plus a doubleton or shorter without a
stopper. +615 par, +969 side IMPs (420 boards). Without the unguarded
condition: +601 / +942 on 603 boards, so it stays.

## With Blackwood or RKCB, 4NT is keycard here (Rick, 2026-10-03)

> A 4NT with no prior NT bids is normally keycard regardless, and if
> there hasn't been suit agreement, it's for the last bid suit.

The quantitative 4NT after 1x-1y-1z, 1x-1y-2z and 1x-2y-2z (no notrump
bid) now needs `no_ask`: on cards with an ace or keycard ask, 4NT there
is the ask in z (rkcb-1430.notes.md, "The keycard suit"); on cards with
neither (bare SAYC) it stays quantitative. The 6NT beside it is
unchanged. Measured with the rest of that change.

## The card's quantitative 4NT (2026-10-05)

The quantitative 4NT rules here read `slam.quantitative_4nt.play`
(default on; every PBS card has it on): with it off, 4NT is not bid
quantitatively and the hand passes or bids on as the other rules say.
Only the slam/ modules are gated so far; the quantitative 4NTs in
notrump/ (one-nt, stayman, jacoby-transfers, two-nt-responses) and
base/ (rebids, responder-rebids, strong-openings) still ignore the
field (they belong to other work in flight).

## After their overcall of our 2♣ (Rick, 2026-10-31)

2♣ (2♥) P (P) 3NT and 2♣ P 2♦ (2♥) 3NT: the 6NT count and the 4♣/4♦
slam tries as without interference (the main block stops at
`!they.bid`). 4♣ is not a jump over 3NT, so it is the slam try, not
Gerber: Rick, "generally Gerber requires a jump". Not on the Brill card,
where gerber.bid plays Gerber here for Brill partners.

## After 5-4 shown over 1NT (Rick, 2026-11-06)

Bridge-Classroom #85 (1NT–2♥–2♠–3♣–3NT, 16 HCP opposite 17, 6NT
makes): the count here is HCP and missed it. The fix lives in
jacoby-transfers.bid (its notes, "Slam after 5-4 shown"): there
responder counts total points, and that 4NT takes over this one in
that auction. The balanced-hand thresholds here are unchanged.

## Opener over responder's 15-17 3NT after a 2/1 (Rick, 2026-11-07)

Since 2026-11-06 (#91, responder-rebids.notes.md) responder's jump to
3NT after a game-forcing 2/1 and opener's two-level rebid is 15-17
HCP; the 16+ hands used to bid 2NT, where opener counted slam in
points on the 16 floor (rebids.bid). Moved to this module's general
count (34 / 32-33 HCP on partner's minimum), opener lost slams: -50
IMPs on 21 boards (actor contract errors, last round's split). Rick,
asked whether opener should be more aggressive opposite a 15-17 3NT:
"yes".

Now `after 1y (P) 2x (P) 2z (P) 3N (P)` (game force) counts the
**textbook 33 / 31-32 in HCP on responder's minimum**: 18+ bids 6NT,
16-17 a quantitative 4NT. Responder answers the 4NT in HCP: 16-17
accepts, 15 declines. The general count elsewhere is unchanged.

**Measured** (compare `--par-all`, 35 scenarios, 17,500 boards: 2/1,
forcing 1NT, major raises, misfits, slam; errors_diff.py on the item's
own run, the bidding side's contract errors; the auction is rare, so
few boards change):

| opener's count | boards | actor contract errors (halves) | par |
|---|---|---|---|
| points, 33 / 31-32 on the minimum | 181 | -378 (-103 / -275) | -280 |
| points, partner at mid-range (32 / 30-31) | 281 | -666 (-221 / -445) | -542 |
| HCP, partner at mid-range (32 / 30-31) | 14 | +24 (+29 / -5, differ) | +27 |
| HCP, 33 / 31-32, `!shortest<=1` | 5 | +24 (+13 / +11) | |
| HCP, 33 / 31-32, one-nt.bid's answer | 8 | +31 (+26 / +5) | +32 |
| **HCP, 33 / 31-32, answered in HCP (kept)** | 8 | **+18 (+13 / +5)** | +19 |

Points were a disaster: after a 2/1 misfit opener's long suits count
length points his partner cannot use in notrump (6-5 and 6-4 hands
bid 6NT on 30 HCP). one-nt.bid's answer counts points on opener's
floor, and opener here always has a five-card suit, so it accepted
with every 15: the 4NT was a 6NT bid by 16-count. It scored one board
better (Misfit_13-Plus 402, 16 opposite 15 made 6NT) but is the 31-HCP
slam this module's calibration rejects, so the HCP answer is kept.

## Without transfers over 2♣–2♦–3NT (Rick, 2026-11-07)

`notrump.jacoby_transfers.over_2c_3nt` (default on: "default to on") says
whether Texas runs over 2♣–2♦–3NT. Off, 4♦ and 4♥ there are natural:
`texas_3n` reads the field, so the minor tries and the self-sufficient
4♥ come back, and a six-card major with game values below the slam band
bids four of it to play (the hands texas-transfers.bid carries there).
The same natural game bids serve a card with Texas off. Cases in
`notrump/texas-transfers.test`.

## Over the 3NT opening (Rick, 2026-12-07)

The 3NT opening became 25-27 (bottom review, 1c67bcb). Counted by the
general block above (32 on partner's minimum for 4NT, 34 for 6NT), a
6-count passed 3NT, and the 3N scenario lost about 195 IMPs against BBA
on those boards. **Rick's ruling (2026-12-07):** opener always accepts a
quantitative invitation, so responder bids **6NT with 6+ HCP** and there
is no quantitative 4NT over the 3NT opening. These hands are very rare:
kept minimal, with no 5-HCP-plus-long-suit variant and no further study.

Written as a count on the card's 3NT minimum
(`notrump.three_nt.range_min`, 25): 31 between the hands, so it follows
a card that moves the range. Its own block (`after 3N (P)`, priority
-5), off on a Gambling 3NT card; the general 4NT excludes the 3NT
opening (`opened_3n`). Gerber over the 3NT opening is unchanged: the
brill profile's only (priority 1), so the Brill card still asks with
these hands.

The road there (branch `quant-4nt-3nt`, 5842296, merged into
bottom-review and reverted in 800d95b pending Rick): a quantitative 4NT
on 6-7 and 6NT on 8+, opener answering. On the 3N scenario (21GF-GIB,
500 boards) every reading of "accept with a maximum" lost (26-27: -86,
27 only: -320 actor's contract errors), while opener accepting with all
25-27 gained **+437** (halves +298 / +139) against the base; 100k random
deals +19; BEN match identical. Double-dummy 6NT made on 61-100% of the
3N scenario's boards with 31-34 between the hands. Accepting every
invitation reaches the same contracts as bidding 6NT directly on 6+,
which is what Rick adopted.

## The slam bands on partner's total points (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 2): group 1 moved this module's combined-value literals onto the HCP form of the band, `strength(X, hcp)`, partner's likely HCP floor. Here they read his likely total points, `strength(X, points)`: a long suit or shortness of his counts toward slam. Measured family by family with one batch of all 17 group 1 files (bottom-review 53732c0, rbb 26ce817), the changed boards attributed by the rule at the first differing call, the actor's contract errors p-weighted (errors_diff, p default):

- The 100k, offset 1: +44.0 IMPs on 39 boards (halves +15.0 / +29.0); offset 2: +68.0 on 38 (+52.0 / +16.0); the same at IMPs (the sets rescored). Mostly the six-card minor slam try (4NT/4m over 3NT) and the quantitative 4NT made where partner's shape brings the total to a slam try.

The three slam families landed together on bottom-review d62e558 (pack #184), confirmed against that base: the 100k offset 1 +297.0 IMPs on 114 boards (halves +132.0 / +165.0, agree), offset 2 +262.8 on 109 (+170.8 / +92.0, agree), c50 +228.0 on 40 (+90.0 / +138.0); bid test 4113/4113. The other group 1 families stay on HCP: new-minor-forcing loses on total points (-25.6 / -20.5, as the NMF pilot did) and more with the vulnerable game (IMPs, -35.6 / -27.8, halves agree); responder-rebids -5 / -6 on one board; the rest change no random board.

### The BEN match check (Rick 2026-12-10)

The BEN match (10,000 Pavlicek deals from 5,000,000, 21GF-GIB with meanings) was first read as #184 losing about 67 IMPs on 9 boards. It gains. `match.py --paired` then printed RUN2's A minus RUN1's, RUN2 being the `--paired` argument, and the pairings were run as `--run NEW --paired OLD`, so a negative sum there meant the new rules won (rusty-bidding-bot's fix of 2026-12-10 makes it print RUN minus PAIRED, so `--run NEW --paired OLD` now reads NEW minus OLD directly). Per board, A's IMPs with #184 minus without, identical in both pairings (prim-runs/ben-pbase vs ben-nto25, and the floor agent's .rbb-cache/match/base3d62e558 vs tpslam8b5d970; totals -11589 and -11555): **+34 IMPs on 9 boards**. The nto25 pairing's -50 on 11 is +50 by the same sign, the 2 extra boards being #187's 1NT-overcall advances (+16). The first differing calls replay on bottom-review 2d228f7 with rbb 0.22.0 (`call --batch`, `--rules-at f996bab^1` for the before state).

- slam-entry 6NT, "Small slam in notrump: 33 between us" (slam-entry.bid:396): 5705 +11 (31 HCP and a seven-card diamond suit, 6NT made 13 over 3NT), 8015 +14 (33 HCP, over 2D inverted), 8874 +13 (34 HCP and a void, over 1H), 756 0 (34 HCP, 6NT down one where the old auction's 6H also went down one), 3346 -12 (2C-2D-3C, responder's 11 HCP and the opener's 22: 33 HCP exactly, the rule's own textbook count, but 10 tricks in notrump; par 6S on a 4-4 fit).
- over-3nt 4D, "Slam try: six or more diamonds" (over-3nt.bid:58): 2999 0, 7430 0, 3850 -3. Partner answered 4NT "No fit" (over-3nt.bid:107) every time and the trier passed. 3850 lost 3 by the extra undertrick in 4NT, played from the wrong side (12 tricks by South, 8 by North); 2999 and 7430 stopped in 4NT with 6NT and 7NT cold.
- rkcb-1430 7S, "Grand slam" (rkcb-1430.bid:389): 6203 +11 (7S made).

No guard: the one real loss (3346) is a deal with 33 real HCP that would fail by any count, and the guards proposed (total points only with a known fit, HCP for a notrump slam, no 6NT with a four-card major) would remove 5705, 8015 or 8874 (+38) to save it. Held, nothing changed. A follow-up for the slam try: after "No fit" the trier's 6NT counts `hcp + partner.hcp.min >= 34` (over-3nt.bid:109), so his long suit's tricks are not counted (2999: 32 HCP and seven diamonds; 7430: 34 HCP, the trier's floor reading of partner too low); not measured.

## Sources

- **The thresholds:** the textbook combined counts for 6NT and a
  quantitative 4NT (33 HCP for slam) are standard practice, not yet cited
  to a book or article. The numbers in the rules are calibrated on the
  corpus's double-dummy tables ("Calibration"), one point above the
  textbook where partner is counted at his minimum.
- **Rick's rulings:** ticket basic-weak-2-b194 (2026-09-27): a
  standalone major goes back to four of it over partner's 3NT.
- **BBA evidence:** the 14,834 corpus boards where BBA bid slam and we
  did not, and BBA's exploring sequences after a new-suit rebid ("For
  Rick"). No `probes/*.toml` spec yet.
- **Corpus measurements:** the threshold tables (2026-09-27) and the
  rejected single-context version (-11,422 par).
- **Where we differ:** responder's thresholds stay at the textbook 33,
  although lower ones score better on the slam-dealt scenarios.
- **Rick's ruling, 2026-10-03:** 4NT with no notrump bid is keycard
  for the last suit on cards that play an ask.
- Rick, 2026-10-31: Gerber needs a jump; 4♣ over 3NT is a slam try.
- Rick, 2026-11-06 (bridge-classroom-bug-artifacts #85): invite slam
  after 5-4 shown; built in jacoby-transfers.bid.
- **Rick, 2026-11-07** (#91 follow-up): opener should be more
  aggressive about slam opposite responder's 15-17 3NT after a 2/1.
  The textbook 33/31 HCP count there is standard practice, not yet
  cited.
- Rick, 2026-11-07: the `over_2c_3nt` field on the Jacoby Transfer card, default on; off, 4♦/4♥ natural (the field's description).
- **Rick, 2026-12-07:** over the 25-27 3NT opening, opener always
  accepts a quantitative invitation, so responder bids 6NT with 6+ HCP
  and the 4NT invite goes; rare hands, keep it minimal. Measurements
  from branch `quant-4nt-3nt` (5842296; section above). The 31 combined
  HCP for 6NT here is below the textbook 33 by Rick's ruling and the
  double-dummy make rates.
- Rick 2026-12-10: the foundation pass item, total points at group 1's HCP-form sites; measured on the two 100k random sets (offsets 1 and 2) and their IMP rescoring, adopted by the adoption rule.
- Rick 2026-12-10: the BEN match check of #184 (prim-runs ben-pbase / ben-nto25 and the floor agent's .rbb-cache/match pairing in rusty-bidding-bot), the first differing calls replayed on bottom-review 2d228f7.
