# Raises over their takeout double (`vs-takeout-double.bid`): notes

Jordan (Truscott) 2NT and BROMAD, written on the fast lane (CLAUDE.md
"Pace", 2026-10-05). The rest of responder's calls over the double are in
after-interference.bid; opener's answer to the limit raise is the shared
`when asked limit_raise(t)` in two-suited-overcalls.bid (game in a major
with 14+ support points, else the cheapest bid in the suit).

## What we play

- **Jordan 2NT** (`competitive.jordan_2nt.play`, on in every PBS 21GF
  card): 1M (X) 2NT is a limit raise or better with four or more trumps
  (10+ support points), above the redouble. A passed hand that plays
  Drury over the double (`major_openings.drury.in_comp`) bids Drury
  instead. Responder bids game after opener's sign-off with 13+.
- **The jump to 3M** is preemptive with four trumps and **up to 7**
  support points. Bridge Bum says 5-9; BBA (all 1M (X) auctions in the
  corpus) raises to 2M with four trumps and 6-9 HCP (450 boards) and
  jumps or passes with less, and our first version with 9 took ~35 of
  BBA's 2M raises. 7 is the compromise; four trumps and 8-9 raise to 2M.
- **BROMAD** (`competitive.bromad.play`; 21GF-GIB-Bergen, SPECIALS2,
  PolishTwoSuiters, WJS-MSS, Precision): Bridge Bum's table, with the
  constructive raises 7-9 (Bridge Bum: 7-10, overlapping the limit
  raise's 10). Every card with BROMAD also plays Jordan, and BBA bid
  Jordan's 2NT on the one such board in the corpus (Exclusion_After_1M,
  21GF-GIB-Bergen), so with both on 2NT stays Jordan (four-card limit
  raise or better) and BROMAD's 3♦ and weak-minors 2NT are dropped.
  Opener over 2♣: 2M, 3M inviting with 15-16, 4M with 17+; over 3♣ 4M
  with 15+. 2♦ and 3♦ are answered as limit raises.

## Corpus (compare --limit 50, 2026-10-05)

- Jordan_2N: call agreement 86.8% after (it was the redouble at the
  first call on 28 of 50 boards before). Remaining at our calls: opener
  accepts with 14 support points where BBA signs off in 3M on some
  (3 boards), and BBA jumps to 4M with five trumps and 6-9 HCP where our
  support points reach 10 and we bid 2NT (4 boards).
- Elsewhere the tripwire moved Fit_Jumps_after_1M_Double +50 agreeing
  calls, Xfer_after_1M_X +10, Gavin_4-Card_Limit_Raise +9,
  Responsive_Double -5, Transfers_after_1M_X -2.

## Gaps and open questions

- No preemptive 4M with five trumps (BBA: 157 boards with 6-9 HCP);
  after-interference.bid has no rule for it either. For Rick: add one
  (five trumps, under 10 HCP) above Jordan?
- Opener's splinters and game tries after 2NT (BBA bids 4♣/4♦ splinters
  and 3♣ as a try) are not written.
- BROMAD's 2NT (both minors) is unreachable with Jordan on, which is
  every PBS card; for Rick: is that the intended combination?
- The convention-card field `vs_to_double.two_nt_raise_majors.*` (limit
  or weak) is not read; Jordan's field is.

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

Jordan 2NT with three trumps too (Brill "TruscottMajor, 10+ hcp":
`(suitpoints('S') > 12 or hcp >= 10) and S >= 3`); it ranks above the
redouble, as ours does.

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): 0% -> 100% of 703 boards.

## The long hand counts its own points (Rick, 2026-11-25)

Rick (2026-11-25): support points (HCP plus shortness) belong to the hand with the shorter trumps, the one raising; the hand with the long trumps counts its own points, HCP plus length (`hcp+length_points`, the engine's "decl"). The long trump hand counting support points "isn't normally done" (engine repo docs/BIDDING-MODEL.md, 3.3).

Opener after BROMAD's constructive raises counts HCP plus length (17 / 15-16
opposite 2♣, 15 opposite 3♣); the numbers stayed. Responder's calls keep
support points.

## Phase A: card fields read (2026-12-05)

Jordan 2NT's floor reads `vs_to_double.two_nt_raise_majors.range_min` (10).

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 2 cuts under a context several auctions reach with different partner floors (the audit could not place one): a band would move with the floor, which the fixed cut does not.

## Partner's likely floor for the game cuts: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 1): the own-hand game cuts that read the card's nominal opening floor (`strength(X, hcp, min_open)`, band groups 3 and 4) were tried on partner's likely floor (the two-argument form) and on his honest floor (`strength(X, hcp, 0)`), measured on bottom-review 53732c0 with rbb 26ce817, the actor's contract errors p-weighted. A one-level opening's likely floor sits at 10-11, not 12, so both make the cuts stricter and miss games. Not adopted; the nominal floor stays.

- Here (4M over the Jordan 2NT's 3M, 1 site): likely floor, the 100k offset 1 -100.7 IMPs on 18 boards (halves -48.7 / -52.0, agree), c50 -22.0 on 4: 4M -> 3M on game hands.

## Sources

- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- **Bridge Bum**, "Jordan 2NT" (<https://www.bridgebum.com/jordan_2nt.php>):
  2NT limit raise or better with four trumps, the redouble for a
  balanced 10-12, the jump to 3M weak (5-9), opener's sign-off in 3M.
  We differ: the jump stops at 7 (BBA).
- **Bridge Bum**, "BROMAD" (<https://www.bridgebum.com/bromad.php>): the
  responses table. We differ: constructive raises 7-9, and with Jordan
  on, 2NT is Jordan.
- **Practice-Bidding-Scenarios** `btn/Jordan_2N.btn`: "After 1M (X), 2N
  shows 4+ card support and 10+ TP".
- **BBA corpus** (2026-10-05): responder's calls after 1M (X) by trump
  length and HCP, all scenarios; "Jordan Truscott 2NT" notes.
- **Rick, 2026-11-25**: the long-trump hand counts HCP plus length, never support points (engine repo docs/BIDDING-MODEL.md 3.3); GIB's bidding tree (`probes/tools/gib_tree.py show`, engine repo) for the ranges it states.
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
