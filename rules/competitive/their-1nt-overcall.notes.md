# their-1nt-overcall (`their-1nt-overcall.bid`): notes

Responder when RHO overcalls partner's one-level opening with 1NT.
Cases: `their-1nt-overcall.test`.

## Why it is here and not in `competitive/`

`after-interference.bid` writes every one-level context as
`after 1x (1y)`, and `1y` binds a *suit*, so no rule in it matched a
notrump overcall: responder passed whatever he held. `1D (1N)` and
`1C (1N)` were the two largest no-rule points in the whole corpus
(1,862 and 1,790 boards), and the four `1x (1N)` points together were
5,464 boards of dead auction, 20,461 with everything downstream.

The module sits in `notrump/` because that is the slice this piece of
work owned. **It arguably belongs beside the other contested-auction
rules in `competitive/after-interference.bid`** — it is responder's
first call over interference, which is exactly that module's subject.
Moving it is a copy of one `after` block; nothing here reads a notrump
card field. (For Rick.)

## Guidance

Their 1NT is 15-18 balanced with a stopper. Partner opened, so the deck
is accounted for: with 10+ total points we own the balance of the
strength and double for penalty. Below that it is an ordinary
competitive auction, one level higher than usual.

- **X is penalty, 10+ total points**, and denies a five-card major or a
  six-card minor — with one of those, bid it.
- **A raise of partner's suit is 6-9 support points** with three-card
  support for a major, five for a minor. It comes before naming a suit
  of our own.
- **A new suit at the two level is 9+ total points**, five cards in a
  major, six in a minor.
- **3♣ / 3♦ with seven cards and 5-9** total points: a preempt.
- Everything else passes.

## Evidence

`bba-cli --all-meanings` on `Opps_Overcall_1NT` (NS play 21GF-DEFAULT,
which is the card on 199 of the 342 corpus scenarios), 406 decisions at
`1x (1N)`:

| BBA's call | boards | its stated meaning |
|---|---|---|
| Pass | 287 | |
| 2♠ / 2♥ | 75 | "bidable suit", 7-12 total points, 5+ cards |
| 2♠ / 2♥ in partner's major | (of those) | "calculated bid", 6-9 total points, 3+ cards |
| X | 21 | "penalty", 10-37 total points |
| 2♣ / 2♦ | 12 | "bidable suit", 7-12 total points, **6+** cards |
| 3♣ / 3♦ | 5 | "bidable suit", 5-7 total points, 7+ cards |
| 4♠ / 4♥ / 3♥ / 3♠ | 6 | preemptive |

**The declared range is not the range BBA bids.** The note on the suit
bid says 7-12 total points, but BBA passes most 7s and 8s: a grid search
over the 406 decisions puts the floor at **9**.

| new-suit floor | decisions matched (of 406) |
|---|---|
| 7 (BBA's stated range) | 344 |
| 8 | 363 |
| **9** | **366** |
| 10 | 363 |

The raise band and the double threshold were searched the same way:
raise 6-9 and X at 10+ give 366; a wider raise (4-11) gives 371, two of
which are boards where BBA raises on four points. 6-9 is what BBA
declares and what the rule promises, so that is what is written.
Passing everything, the state before this module, matched 287.

## Accepted differences from BBA

- **BBA sometimes bids a poor five-card suit on 7-8 total points and
  sometimes passes an eleven-count with five spades** (`AQ753.K732.Q.932`
  over 1♦: BBA passes). Nothing in shape, suit quality (top honours) or
  vulnerability separated the two groups in the 406 decisions. The 9-point
  floor is the best single cut; it costs about 12 boards where BBA bids
  and we pass.
- **No preemptive jump raise.** BBA's 4♠ over their 1NT was a shapely
  11-count, not a weak five-card raise, so there is no `4{x}` rule. Three
  boards.

## Measured effect (2026-09-23, whole corpus)

At the `1x (1N)` decision itself: **72.8% → 86.5%** of calls agree
(3,240 → 3,850 of 4,452). Corpus-wide this module plus the 1NT
interference work is +1,991 calls, +186 boards with the same contract,
+209 identical auctions and −4,476 no-rule points; `1x (1N)` alone
accounts for the 5,464 dead second calls, and the whole `1x 1N…`
subtree drops from 20,461 no-rule points to 16,092.

## Gaps and open questions

- **Opener's rebid is now the dead end.** Responder bidding creates a
  new no-rule point one call later: `1H (1N) 2H` +168 boards,
  `1S (1N) 2S` +148, `1D (1N) 2S` +140, `1C (1N) 2S` +126,
  `1D (1N) 2H` +110, `1C (1N) 2H` +109 — about 800 boards in all,
  every one of them opener with nothing written for him. This is the
  same "opener's rebid in a contested auction" gap
  `after-interference.notes.md` already lists as the biggest remaining
  cluster, and it is not ours to write.
- **Their 1NT overcall is not interpreted as 15-18 with a stopper.** We
  have no rule for the opponents' 1NT overcall either, so the engine
  reads it as an unknown call and `partner`/`rho` knowledge stays wide.
  The point counts here are ours alone; a rule for their overcall (in
  `competitive/overcalls.bid`) would let responder count the deck
  properly.
- **A balancing 1NT overcall** (`1x P P 1N`) is a different animal and is
  not covered: the pattern here is only the direct seat.
- **Their 1NT over a two-level or higher opening** is not covered.

## After our penalty double (2026-09-27)

Ticket basic-takeout-double-b160: `1C 1NT X P` had no rule for opener
(nor over advancer's run). Opener now sits, pulling only a minimum with
six of his suit and a singleton; over a run, partner doubled and acts
next, so opener passes. Measured together with systems on over the
doubled 1NT overcall (advances): +149 par, +654 side IMPs (98 boards);
no-rule positions 3,265 → 3,060.

## Tops on the passes (Rick, GIB tree, 2026-11-25)

How a top on a catch-all pass is written (2026-11-25): the pass
that partner reads carries the top in its `shows`, and a second pass
for the same call, one priority lower and with no top, takes any hand
over it that has no other call. Partner reads only the higher rule (a
lower-priority rule for the same call is a fallback and does not widen
the meaning, docs/LANGUAGE.md section 8), so no hand is left without a
call and no call changes; only the reading does. This is the
description narrower than the licence (BIDDING-MODEL 3.6). The cost:
such a pass shows up in compare's "calls read as a higher rule than
chose them".

- 1x (1N) P: 9 total points: 10+ doubles or bids a long suit (GIB: 8-
  HCP). 1,395 call-boards -> 0.

## Call-grid holes (2026-12-02)

Over their 1NT overcall of our major, three of the other major is preemptive (seven cards, 5-9), as the minors were. GIB: 7+, 8- HCP. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## After our penalty double: the runout (2026-12-14, rr-2026-12 board 4)

Thorvald's board 4 ("wait, then double"): `1C 1NT X 2H`, West with
KQJ6 of hearts had no double at all, and East then pulled to 3C by
responder-rebids. Now:

- **Opener doubles the runout with four trumps** (`after 1x (1N) X (2z)`),
  for penalty: both of us own the balance (their 1NT is 15-18, partner
  has 10+, we have an opening hand).
- **The doubler reopens with four trumps** once opener passed the runout
  and it comes back (`after 1x (1N) X (2z) P (P)`).
- **No pass by the doubler, no forcing pass.** A first version also had
  the doubler pass instead of pulling to three of his suit ("nothing to
  say"). On the targeted deals it lost clearly (the pull to 3C, 3D,
  with a doubleton in their suit beat the pass: doubling errors -389
  over 388 boards, side IMPs and distance from par worse too), so the
  pull stays as it was and is left to responder-rebids. A forcing pass
  would need answers both ways; nothing here supports it. Open question
  for Rick.
- **Only of a runout that reads as natural** (Rick, 2026-12-14). The rule
  carries `!rho.last_artificial` / `!lho.last_artificial`: a transfer that
  was announced or alerted is not doubled. An unannounced, unalerted runout
  is natural, since a transfer would have been alerted; the engine reads
  it so when it is told the announcements (rusty-bidding-bot PR
  `natural-runout`: `Meanings::supplied`, `is_runout` in
  `engine/heard.rs`; texts given with a blank for the call). Without that
  engine change, or with no `meanings` at all, our own card's reading
  stands and an unannounced 2H over the double reads as our transfer
  to spades. Board 4 with `--meanings '["...", "", "...", ""]'`: X.

Threshold study (Rick 2026-12-05: thresholds from DD studies, not by
eye). `rbb select --rotate` on the 10.5M index: West 11-17 HCP with 3+
clubs, East 10+, North 15-18 balanced, South up to 7 HCP with five or
six hearts and at most five spades; 5,788 boards. Hearts in the
opener's hand against `tricks(south, hearts) <= 7` (2H down at DD):

| opener's hearts | boards | down 1+ | even / odd half | down 2+ |
|---|---|---|---|---|
| 0 | 218 | 62% | .63 / .61 | 35% |
| 1 | 1,166 | 56% | .55 / .56 | 27% |
| 2 | 2,023 | 51% | .50 / .53 | 23% |
| 3 | 1,615 | 62% | .65 / .59 | 28% |
| 4 | 660 | 85% | .83 / .87 | 53% |
| 5 | 102 | 96% | .96 / .96 | 81% |

With four trumps the contract goes down 85% of the time (halves agree);
with three it is 62%. The honours in the suit move it less than the
length does (with four or more hearts, 71% down holding no heart
honour and 81-96% holding some; with three hearts, 56-73%, rising with
the honours), so the threshold is length: four trumps. Commands:
`rbb select --rotate --where '<W>' --rate 'tricks(south, hearts) <= 7'
--by 'hearts(west)'` with W as above (and `--by 'hcp(west, hearts)'` with
`hearts(west)>=4` or `==3`).

Measured, 2,000 deals from the 10.5M index (`rbb select`, West 11-17
with 4+ clubs, East 10+, North 15-18 balanced, South up to 7 HCP with a
five-card major or diamond suit; dealer West, GIB card both sides),
`--rules-at` base against the branch, `probes/tools/errors_diff.py --judge
doubling` (the side that made the first differing call, p default). The
base is the pack with the setting below and without the doubles, so the
runner's card is the only difference between pools:

| runner | boards changed | VERDICT: doubling errors | halves |
|---|---|---|---|
| plays natural runouts (`nt_overcalls.direct.runout_after_double=natural`) | 85 | +201 IMPs (+2.36 a changed board, +0.10 a population board) | +74 / +127, agree |
| plays transfers (the default), announced as such | 0 | +0 | n/a |

The transfer pool has no change by construction: the engine reads its
own opponents with their card, a transfer is artificial there, and the
rule does not double it. An earlier version without the guard doubled the
transfers and read -99 on 159 boards (halves -30 / -69). A version in
which the doubler passed instead of pulling lost -389 on 388 boards. The
numbers of the first measurement (natural +94 on 137 boards) used the
runner without Jacoby at all.

## Our own runout after our 1NT overcall is doubled (Rick, 2026-12-14)

A card setting, `nt_overcalls.direct.runout_after_double`, `transfers` or
`natural` (settings/nt_overcalls.toml). `transfers` is the old behaviour:
the systems stay on over the double, with Jacoby. `natural` makes the
two-level major bids to play (one-nt.bid's natural signoffs, 5+ cards
and no game interest) and drops the transfers over the double only; the
rest of the systems-on structure is as before. It covers our 1NT
*overcall*; `partner.opened` keeps the 1NT opening, which has
`jacoby_transfers:vs_double`.

The default is `transfers`. Rick's rule was natural if no worse. A/B on
the same 2,000 deals, the same rules, only the runner's card changed,
`errors_diff.py` on the runner's contract errors (p default): natural
is worse by -637 IMPs over 622 changed boards (-1.02 a changed board;
halves -297 / -340, agree; -1,148 at p = 1), and the first differing calls
are `1C 1N X: 2D -> 2H` (244) and `1D 1N X: 2D -> 2H` (60). The transfer puts the
overcaller, the strong hand, in the declarer's seat and hides it from the
lead, which the contract errors reward. Notes also for the doubling
errors: the runner's -81 and the opponents' -850 (more of their own
doubles missed).

## Sources

- **The approach:** penalty double with 10+ once they overcall 1NT over
  our opening, and otherwise competitive bidding one level higher.
  Standard practice, not yet cited to a book or article.
- **Rick's rulings:** ticket basic-takeout-double-b160 (2026-09-27): the
  opener's rules after our penalty double.
- **BBA evidence:** `bba-cli --all-meanings` on Opps_Overcall_1NT
  (21GF-DEFAULT, 406 decisions), with a grid search over those decisions
  for the new-suit floor, the raise band and the double threshold. No
  `probes/*.toml` spec yet.
- **Corpus measurements:** 2026-09-23 (72.8% to 86.5% at the decision)
  and 2026-09-27 (+149 par, +654 side IMPs).
- **Where we differ:** BBA's stated 7-12 for a new suit against the 9
  floor it actually bids; no preemptive jump raise ("Accepted differences
  from BBA").
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- The double of the runout (2026-12-14): standard practice (a penalty
  double of the opponents' runout with trump length, partner's penalty
  double of 1NT making it ours), not yet cited to a book or article;
  Thorvald's board 4 and the report's theme D (rusty-bidding-bot
  `.rbb-cache/rr-2026-12/report.md` section 6 item 5); the four-trump
  threshold from the DD study above (rbb select, 10.5M index, even and
  odd halves).
