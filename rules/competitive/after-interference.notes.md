# Our side once they come in (`after-interference.bid`): notes

Responder's call when RHO has overcalled or doubled partner's one-level
opening, and opener's answer to a negative double. Cases:
`after-interference.test`.

## Guidance (Rick, 2026-09-22)

- **Negative doubles through 3♠**, plus natural bids.
- The double shows **6+ total points with four or more cards in each
  unbid major**, so a suit bid in the only unbid major promises five.
  Where both majors have been bid (1♥-(1♠)) it shows the minors.
- **Redouble is 10+** and says we own the hand.
- Raises are 6-9 with support over an overcall. **Over a double the raise
  starts at 4 total points**: BBA raises on 5 HCP with three trumps, and
  taking the level away from a doubler is worth it. The jump raise over
  an overcall is four-card support for a major, 2-8 HCP (Rick, 2026-12-07;
  it was five); a minor raises to two,
  which is what BBA does with the same hands.
- 1NT denies an unbid four-card major (partner would hear about it from
  the double) and denies three-card support for partner's major.

## Evidence

From `bba-cli --all-meanings` on the two Basic scenarios:

- **(1x 1y) X** — "negative double", 6-21 total points, 4-6 cards in the
  unbid major. A one-level suit bid in the only unbid major showed 5+
  (1♣-(1♥)-1♠), but only 4+ when both majors were still unbid
  (1♣-(1♦)-1♠ and 1♣-(1♦)-1♥), which is what the rules do.
- **(1x X)** — responder over a double: pass 0-5; a new suit at the one
  level 6+ with 4+; a raise "calculated bid" 7-9 with 3+; redouble
  "penalty" 10+; a jump raise of a minor "preemptive" 3-7 with five.

Effect: call-2 agreement over the two scenarios went from 49.5% to 62.8%,
and Basic_Takeout_Double from 60.4% to 71.3% of calls.

Two rules were wrong until the `.test` cases caught them: the negative
double outranked a five-card major (it now denies one), and 1NT outranked
a raise with three-card support for partner's major.

## Over a two-level or jump overcall (Rick, 2026-09-22)

- **a new suit is 10+ total points with five cards, and forcing**
  (`competitive.new_suit_after_overcall_forcing`, default on; Basic-Bridge
  turns it off, and then the same bids are made without the force);
- **the negative double is 8+ with four cards** in each unbid major;
- **the cue bid of their suit is a limit raise or better**: 11+ with
  three-card support (`competitive.cue_bid_raise.play`, default on).
  Opener accepts with 16+ and signs off in the suit otherwise.

Their bid **in our suit** is a cue bid, not an overcall (Michaels and the
like), so these rules are gated on `y is not x`. Without that they fired
over a Michaels cue bid and cost about a point of agreement in each of
the six Michaels scenarios. Since 2026-09-28 our answers to their
Michaels and Unusual 2NT are in `two-suited-overcalls.bid`; opener's
answer to the cue-bid raise got the same `y is not x` guard, since
1♦ (2♦) 3♦ (our competitive raise over Michaels) was being read as
"1x (2y) 3y", the cue-bid raise.

Opener's answer to the negative double is written once with relative
calls (`cheapest(S)`, `jump(N)`, `cheapest(x)`), so it is right at every
level the opponents push us to. Before that it only covered a one-level
overcall, and a two-level negative double was left to die: the corpus
lost 12 points of identical auctions in McCabe_after_WJO and 11 in
Opps_Preemptive_Overcall until opener could answer.

Across the corpus this slice is worth +36.6 points of call agreement and
+75.6 points of contract agreement summed over the 90 scenarios it moved.

## Opener's answer to the negative double, completed (2026-09-23)

The block only bid majors, notrump with a stopper, and a six-card suit
of its own, so 1♥-(1♠)-X — where the double shows the **minors** — and
every minimum with no major and no stopper died on the spot: `1x 1y X P`
was 665 boards of "no rule in a live auction" across the corpus and the
largest second-call gap in the module. Opener now has, below the
four-card major and the notrump rebid and in this order:

1. an **unbid four-card minor** (`cheapest(D)` with four, `cheapest(C)`
   with four and at least as many as diamonds, so 4-4 bids the cheaper);
2. **three cards in the major partner promised** — an eight-card fit,
   which is what BBA does (`1D (1S) X (P) 2H` on KQ6.832.KT84.A64);
3. **five cards in his own suit** (the old rule needed six);
4. `cheapest(x)` with nothing shown at priority -5, so the forcing
   double always gets an answer.

Two more holes at the top of the range: with **19+** and a four-card
major opener bids the game (`1C (1S) X (P) 4H` on A63.AT92.A.AQJ43), and
the jump in a major stops at 18 as before.

Effect on the corpus: `1x 1y X P` gained 255 calls, and the whole
module's slice took no-rule from 165,221 to 156,762 boards.

## Opener when they compete over the negative double (2026-09-23)

`1x (1y) X (2y)` was the second-largest second-call gap (225 boards
across the corpus). They have bid again, so the double is no longer
forcing and **pass is BBA's commonest answer** (it passes 11-18 there).
Opener competes only with something to say: a four-card major at the
cheapest level, a jump in it with 16-18, notrump with a stopper, or a
six-card suit with 13+. Everything else passes, by rule rather than by
having no rule.

Over a **jump** by them (`1x (1y) X (3y)` and higher) even that is too
much: BBA passes almost everything, and bidding there cost 43 calls.
That context keeps only a four-card major or a stopper **with 13+**,
and passes otherwise.

`when y is not x` on both contexts: their bid in our suit is a cue bid,
not an overcall. Without it these rules fired over Michaels and cost
about 20 calls in the `1x (2x) X (4y)` auctions alone.

## Measured effect (2026-09-23)

Before → after, for the whole second-call slice in this module and
`advances.bid` together:

| | subset before | subset after | corpus before | corpus after |
|---|---|---|---|---|
| calls | 85.1% (89437) | 85.1% (89481) | 74.9% (1331086) | 74.9% (1331913) |
| identical auctions | 41.3% | 41.4% | 14.9% | 14.9% |
| same contract | 53.5% | 53.6% | 27.0% | 27.2% |
| par, net IMPs | -7574 | -7431 | -244279 | -239918 |
| no rule in a live auction | 5989 | 5692 | 165221 | 156762 |

252 scenarios moved: +827 calls, +358 boards with the same contract,
-8,459 no-rule points. The biggest movers are Double_double (+82 calls),
Maximal_Double (+55), McCabe_after_WJO (+49 calls, -560 no-rule),
After_Partner_Overcalls (+41 calls, +26 contracts) and
After_Opp_Overcalls (+35). Two scenarios gain no-rule points because
their auctions now live longer than they used to
(After_Partner_Overcalls +174, Double_by_Advancer +115); both gained 26
contracts in exchange.

Accepted cost: 13 more boards flagged **trump fit under 7 cards** on the
Basic-Bridge subset (176 → 189), nearly all opener naming a minor for a
negative double whose `shows` is a disjunction, so the engine cannot
know partner really holds it.

## Gaps and open questions

- **Their 1NT overcall**: `after 1x (1y)` binds a suit, so nothing fires
  after `1x (1N)` and responder passes. It is the largest single no-rule
  point left in the corpus — about 3,700 boards (`1D 1NT`, `1C 1NT`) —
  and the `Opps_Overcall_1NT` scenario is 500 of them.
- **Opener's rebid in a contested auction generally** is now the biggest
  remaining cluster of dead auctions, and it is not written anywhere:
  `1x (1y) 2z (P)` 68 boards, `1x (X) 1y (P)` 65, `1x (X) P (2y)` 60,
  `1x (1y) 1z (2y)` 55, `1x (X) P (2x)` 51, `1x (X) XX (1y)` 50,
  `1x (1y) 1z (P)` 48 on the Basic-Bridge subset alone, over 500 boards
  in all. It sits between this module and `base/rebids.bid`; a decision
  on where it belongs would unblock it.
- **Responder's second call in a contested auction**: `1x (1y) X (P) 2x`
  is 54 boards on the subset, and it is the next turn after the rules
  added here.
- **Jump shifts**: done 2026-10-05 (below). Lebensohl over an overcall
  of 1m (BBA plays it on the 21GF card) is still open.
- **Trap passes**: BBA passes with length and strength behind the
  overcaller where we double or cue. Trap_Pass loses 3.0 points of call
  agreement, and its contracts gain 2.6.
- Opener's rebid after our side has been doubled
  (`competitive.jordan_2nt`, support redoubles).
- **For Rick.** Opener's answer to a negative double now names an unbid
  four-card minor before rebidding a four-card suit of his own, and bids
  a three-card major for partner's promised four before a five-card
  minor. BBA is not consistent about this (it bids 2♦ on one 4-5 minor
  hand and 2♣ on another identical one); the order above is what
  measured best.

## After their takeout double (2026-09-25)

Basic_Takeout_Double was the weakest Basic scenario against par (-434).
- **Support first over a major.** The raise was blocked by four cards in
  the other major, so 1S (X) with three spades and four hearts passed:
  hearts can't be bid at the one level over 1S. BBA raises. +338.
- **Five-card major with 10-11 bids it.** BBA bids 1S (or 1H over a
  minor) with five and 10-11; we redoubled. The suit now covers five
  cards up to 11, and the redouble waits for 12 with such a hand. +418
  (spades), +34 (hearts).

Corpus: -160,381 -> -159,591.
- **Re-checked from the acting side** (probes/tools/sideimps.py,
  overcalls.notes.md "For Rick: which yardstick"):
  - Support first over a major: both measures agree (+338 distance, +541
    to the side).
  - Five-card major before the redouble: they disagree. +452 by distance,
    but the redouble is better for the side that acts by 654. For Rick.

## Fallback: a player on the opening side who passed last time (2026-09-25)

`when they.bid, !lho.opened, !rho.opened, me.last=P`: pass, priority
-20. Six Basic_* N/S positions had no rule, all a responder who passed
with 0-5 (or 8) and an opener who had let them have it, facing a
balancing sequence. No call changes. Written with the negations because
there is no self form of `opened` (`me.opened` and bare `opened` are
unknown terms, which evaluate false without an error from `bid check`).

## Trap pass (2026-09-25)

Prerequisite for judging the one-level overcall quality test
(overcalls.notes.md, "For Rick: which yardstick"): our opening side had
no way to punish a light overcall, so the side yardstick flattered
overcalling. With negative doubles responder cannot double for penalty.
He now passes with four or more of their suit, two of the top three or
three of the top five (Rick's penalty standard), 8+ HCP and at most two
of opener's suit; opener's reopening double (rebids.bid) and
responder's pass of it (responder-rebids.bid) already existed. The
trap condition is a `when`, so a pass still promises nothing: a
higher-priority `shows` would have made every pass read as a trap.

Full corpus: +82 by par distance, +1,122 to the side that trapped (253
boards). Basic_* competitive: -3 / +20 (4 boards).

## Opener's answer to the negative double in support points (2026-09-25)

Found while re-running the overcall quality A/B with the trap pass in:
most of what an overcall "gained" by the side yardstick (1,815 boards,
+3,234) was our opening side bidding worse after it, 839 times
dropping from game to a partscore. The main cause: opener answered the
double in HCP (minimum up to 15, jump 16-18, game 19+), so 16 HCP with
a singleton and four trumps jumped to 2♠ and responder passed, where
uncontested it raised to 4♠ on 19 support points. The major answers
now count `tp(M)`, and responder bids game over the jump with 8+
(responder-rebids.bid, `partner.jumped`). Full corpus +730 by par
distance, +836 by side (420 boards); Basic_* competitive +8 / -2.

## Strong hands after the negative double (2026-09-25)

Opener with 19+ and no fit or balanced notrump rebid his suit as
"nothing better to say", and responder with 13+ unbalanced had no call
over a minimum answer; both were passed out in partscores that reach
game uncontested. Now: opener 3NT with a stopper, else a cue bid of
their suit (game forcing); responder 3NT with a stopper, else the cue
bid. Only over one- and two-level overcalls: over three-level ones it
lost (-131 over 1♠ (3♥)). Full corpus +644 by par distance, +875 by
side (257 boards).

## Free bids where a new suit is not forcing (2026-09-25)

On cards with `1X-(Y)-2Z forcing` off (Basic-Bridge and the 21GF
cards in the corpus), the free new suit was "10+" (8+ over a one-level
overcall) with no ceiling, so 14-counts made a non-forcing bid and
opener passed. BBA on Basic (`probes/free-bid-1D-1S.toml`, 300
responders with five hearts over 1♦ (1♠)): 2♥ is 8-13 total points,
not forcing; 3♥ is 13-21, forcing; with five hearts and 6-7 it doubles.
Now: the free bid up to 12 HCP, a jump with 13+ HCP forcing to game
(opener raises a major with three, else 3NT with their suit stopped,
else the game force), and the negative double over 1♠ allows five
hearts under 8 HCP. Grid agreement 59% -> 69%. Full corpus +139 by par
distance, +255 by side, in two steps.

## More opening-side gaps in competitive auctions (2026-09-25)

Basic_* competitive no-rule positions 103 -> 15: a pass fallback when
partner passed at his last turn (the raiser after 1♠ (X) 2♠ (3♣) P
(P)); opener after partner's forced answer to the reopening double
(3NT with 18+ and a stopper, else pass); 1m (3x) 4m: 5m with 16+
(rebids.bid); and 1NT (3x) (nt-interference.bid). Basic_* competitive
+18 / +30, full corpus +189 / +262.

## Support first, and forcing free bids at the two level (2026-09-25)

- The negative double's shape clause (`| S>=4 | H>=4`) let a hand with
  four-card support for opener's major double instead of raising;
  after opener's rebid of the suit it then passed, missing the fit
  (1♥ (1♠) X 2♥ with Kxxx). With three or more of opener's major the
  raise now comes first. Full corpus +179 by par distance, +368 by side
  (965 boards).
- Over a one-level overcall, the two-level free bids on cards where a
  new suit is forcing (the 21GF cards) did not set `forcing=round`, so
  opener could pass them. Fixed; +4 / +36, but the minor openings lose
  (1♣ (1♠) 2♦ -89 by side): opener's forced rebids there need work.

## The cue-bid raise of a minor (2026-09-26)

New work queue for the invitational tail: contested boards where our
opening side stops in a partscore with 25+ HCP between the hands and
game makes double dummy (`probes/tools/missed_games.py FILE missed 25 25`). Top of it, 668
boards: 1m (2x) 3x, opener signing off "no game opposite a limit raise"
with 16-20, because with a minor he accepted only balanced with a
stopper. Now 3NT from 14 with their suit held (any shape), else 5m from
16; responder, whose cue bid has no upper limit, bids 3NT (13+,
stopper) or 5m (14+) over the sign-off. The first try lost on the
majors: the forced-rebid rules for free bids (rebids.bid) also matched
the cue bid, their suit read as partner's; they now need
`partner.z>=5`. Full corpus +1,006 by par distance, +2,269 by side.
The same with a major: over opener's sign-off in three, responder with
13+ bids game (240 boards in the queue). Full corpus +919 by par
distance, +1,865 by side.

## Cue-bid raise and notrump over a one-level overcall (2026-09-26)

Over a one-level overcall responder had the negative double, one-level
suits, 1NT and a simple raise, but no limit raise and no 2NT/3NT: those
existed only over two-level overcalls, so 11-16 counts with a fit or a
stopper passed (1♥ (1♠) P with three hearts and 11-16). Added the cue
bid (three-card major support or four of a minor, 11+), 2NT 11-12
(asks the notrump invitation) and 3NT 13+, both balanced with their
suit stopped; opener's answers and responder's follow-ups now include
the one-level cue. When they raise over the cue, opener bids game with
16+ or competes in his suit (the engine keeps the round force, so pass
is not available). Full corpus +1,100 by par distance, +2,660 by side
(1,511 boards).

## Accepting the major limit raise in support points (2026-09-26)

Opener accepted the cue-bid raise of a major with 16 HCP, so 14-15
with a doubleton or singleton stayed in three (52 boards in the
missed-games queue). Now `tp(x)>=14`. Tried: 16 HCP -> 15 HCP +61;
16 / 15 / 14 support points +519 / +697 / +750 by par distance
(+1,339 / +1,723 / +1,905 by side). 14 kept, par deciding; it accepts
12 HCP with a singleton, a normal acceptance.

Opener's strong answers to the negative double (3NT with a stopper,
else the cue bid) now start at 17 rather than 19: 17 +192 by par
distance, +278 by side; 16 +158 / +192. A case in the test file that
recorded BBA's 2♣ on K964.K4.AT.AQJT9 (17, spades held) now expects
3NT.

## A round force ends when they act over it (2026-09-27)

The engine kept a `forcing=round` in force after the forcer's LHO bid,
doubled or redoubled, so partner could not pass (hence the "engine keeps
the round force" workaround above). Now the force holds only when RHO
passes; a game force is unchanged. The compare tool's broken-force check
uses the same rule.

- The workaround after `1x (1y) 2y (3y)` (opener's `cheapest(x)` at -6)
  is gone. With the force released it was dead code: the pass at -5
  already outranked it, and removing it changed no board.
- The engine change alone was neutral: 230 boards changed, -1 IMP by
  side, +0 by par distance. It hid two things. With the cue raise of a
  minor, opener now passed their raise with a fifth trump and responder
  passed with game values: -159 by side on 57 boards. Added opener's 4m
  with five (nine trumps opposite the cue's four), 5m with 16+ and no
  stopper, and responder's game with 13+ after opener's pass or 4m:
  +290 by side, +176 by par. Opener's 18+ raise of a forcing free bid
  (rebids.bid) was gated on `we.forcing = round` and now used the card
  field instead: +33 by side.
- Doubles: takeout, negative, responsive and reopening doubles never
  set `forcing=round`. They are forcing because their blocks have no
  pass when RHO passes, and every block where RHO has bid has one.
  They stay that way: a round force would remove the explicit penalty
  passes (`1x (1y) P (P) X (P)` responder with four of theirs,
  `1N (2y) X (P)` and `1N (3y) X (P)` opener).
- Total, full corpus: vs BBA -142,200 -> -142,024; 213 boards, +358 by
  side, +176 by par distance; no rule 4,639 -> 4,587; broken forces 83
  both; contested missed games (`missed 10 25`) 996 -> 971, failed games
  (`over 10`) 2,210 -> 2,196. Basic_* competitive one board -2 (par -1),
  N/S one board +10 (par +2).
- Still losing: `1H (1S) 2m (2S)` with a minimum now passes where the
  forced opener used to find 3H or 3m, about -54 by side on 55 boards.
  Most of these are responder bidding a minor with three hearts where
  BBA raised to 2H, so the fix belongs in responder's choice, not here.
- For Rick: the 18+ raise on every card (not only where the free bid
  is forcing) was +99 by side and +27 by par, but it turns rebids.test's
  1H (2C) 2D (P) 2H (Basic-Bridge, 64.AK8432.AK86.9) into 3D. Kept to
  the forcing cards.

## Raising opener's minor counts the trumps (2026-10-02)

Responder's raises of a minor over an overcall now count the trumps the
way the Law of Total Tricks does (`minor_raise(x)`, `minor_preempt(x)`
in `total-tricks.bid`). One of a minor promises three, so:

- the simple raise (`1m (1y) 2m`, and `1m (2y) 3m` with 7-10) needs five,
  eight trumps; it took three over a two-level overcall (six trumps at
  the three level) and passed with four or fewer only over a one-level
  one;
- the preemptive jump (`1m (1y) 3m`) needs six, nine trumps; it took
  five (eight trumps at the three level).

Major raises are unchanged (three-card support; a third-seat 1♥ may be
four cards, and requiring eight known trumps there lost IMPs).

**Evidence.** BBA on bare SAYC (Random_Pavlicek_SAYCvanilla, 95,558
deals) at `1C (1x)` with five clubs and under 8: pass 108, 3♣ 26; with
six, 3♣ 12, pass 2. At `1D (1x)`, five diamonds: pass 109, 3♦ 2; six:
3♦ 12. Over a two-level overcall, BBA's 3♣/3♦ raise has five cards (28 +
25 hands); it passes with three or four (about 190 hands each), where
we raised. Counting opener's minor as four (raising 1♣ with four at the
two level, as BBA sometimes does) lost 158 IMPs over 1♣ and was neutral
over 1♦, so it is not done.

**Measured** (errors yardstick, IMPs; even / odd boards):

| set | boards changed | errors | contract / doubling | distance from par | side IMPs |
|---|---|---|---|---|---|
| vanilla SAYC random | 975 | +1,010 (+396 / +614) | +537 / +473 | +115 | +215 |
| corpus | 747 | +951 (+329 / +622) | +531 / +420 | +245 | +190 |
| 21GF random | 856 | +1,043 (+397 / +646) | +513 / +530 | +190 | +283 |

The largest single gains: `1D (2S) 3D` → pass (+142 vanilla, +251
corpus), `1C (2H/2D) 3C` → pass, `1C/1D (1H) 3m` → pass. The largest
loss: `1C (2S) 3C` → pass with four clubs (−65 vanilla).

The ticket test from Basic_Overcall 469 (1♣ (1♠) 3♣ with five clubs,
Basic-Bridge card) now passes; the case is rewritten with six clubs, and
the five-club hand expects a pass. One consequence in `rebids.test`:
after `1D (2S) 3D (P)` the raise now shows five, so opener with five
holds ten trumps and the Law bids 4♦ (it passed before; still not 5♦).

## Jump shifts over their overcall, from the card (2026-10-05)

`competitive.jump_shift_after_overcall` (`1X-(1Y)-2Z weak/strong` in
`.bbsa`): weak on every 21GF and Precision card, strong on Basic-Bridge.

- **weak**: `1x (1y)` and a jump to 2H/2S is preemptive, six or more
  cards, 2-7 HCP, not with three-card support for partner's major;
  opener passes it unless another rule (a strong balanced hand) bids.
  Only at the two level: BBA alerts "1X-(1Y)-2Z weak" at 2H/2S only
  (all 63 corpus alerts), and passes the weak six-card hands a three-level
  jump would show; our first version also jumped at three and diverged
  on about 20 boards, so it was cut back.
- **strong**: the existing 13+ game-forcing jumps (where a new suit is
  not forcing).
- A passed hand's jump is a fit-showing jump when the card plays those
  (`fit-showing-jumps.bid`).

Tripwire (all scenarios, --limit 50): the weak jump shift now fires in
Negative_Free_Bid, Dealing_with_Overcalls_Strong, Game_Overcalls and
single boards elsewhere, all on cards that set it. BBA bids 1S rather
than 2S with 8 HCP and six spades, and over 1D (1S) bids a forcing 2H
with six hearts and 7-9 HCP: hence the 2-7 range.

**For Rick:** with `weak` and a new suit not forcing (the Precision
cards), a 13+ responder with a long suit now has no jump; he bids the
non-forcing new suit or doubles. Fine, or should the jump stay strong
there? **Rick, 2026-10-08: deferred to the Precision project**, which
needs research first. Options then: the non-forcing new suit or a
double (today), or a cue bid of their suit as the forcing route.

## Opener's five-card rebid after the negative double (2026-10-09)

`1S (2H) X (P) 2S` on QJT63.QJ.972.AK9 (no stopper, no second suit) was
bid by "Five cards in {x}" and read as "Six cards, minimum" (Brill
report, own-misdescribed). Standard practice: with no four-card major,
no stopper and no second suit opener rebids a five-card suit. The
minimum rebid now reads "five or more (usually six)" (`shows x>=5`,
`when x>=6`: six-card hands still bid it first), and the five-card
fallback is a minimum too (it went to 18; 16-18 now falls to "nothing
better"). Case in after-interference.test. Measured with the rest of
the read-as work: rebids.notes.md, "Read as the hand holds".

The cue-bid raise's sign-off (`1D (1H) 2H (P) 3D` on four diamonds) read
as rebids.bid's "Rebids diamonds: six or more": that block now takes
only natural free bids (`partner.named(z)`), so the sign-off reads as
it is meant.

Still open here (rebids.notes.md, work queue): the three-card major for
partner's double read as four (6 misdescribed at --limit 50), the
"nothing better" 1S/2S read as four spades (9), 5m after the cue-bid
raise read as 16+ (8).

## Opener's major rebid is six or more (Rick, 2026-10-16)

Brill daily, Rick 2026-10-16, board 8 (dealer W, None; Rusty South,
Brill North): P 1♠ (3♥) X (P) 3♠ (P) 3NT, all pass, on
93.875.AK42.AKQ8 opposite AKJT85.Q9.J9.T32 (6 spades). Par is 4♠ NS;
3NT had no heart stopper. Rick: "North has promised 6+ spades here, so
we have a spade fit, and also we don't have a heart stopper. The lack of
a stopper prohibits the 3NT bid, and the spade fit indicates a 4S bid."
And, widening it: "When opener opens 1M and rebids that M, it should be
treated as 6+ in any context, even though there will be some times
where it's the 'least lie' and there isn't a 6th card in the suit."

- Opener's minimum rebid of his **major** over the negative double now
  reads six or more (`shows x>=6`), at the two and three level. The
  five-card "nothing better to say" rebid below it is kept as the least
  lie and is read by the six-card rule: a read-as call by design, not a
  bug in compare's count. A minor's rebid keeps the 2026-10-09 honest
  "five or more (usually six)".
- Responder's raise and game after the double count the fit from what
  opener showed (`z>=8-partner.z.min`, responder-rebids.bid): two cards
  opposite the six-card rebid, four opposite a four-card answer.
- Responder's notrump after the double (2NT invitation, 3NT game) needs
  their suit stopped (`stop(they.strain)` when their last bid was a
  suit); a 13+ hand with no fit and their suit stopped may bid 3NT
  unbalanced. The fit comes first (4M at priority 0, 3NT below).

The rest (rebids.bid's other major rebids, measurements): rebids.notes.md,
"A major rebid is six or more".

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

- 1x (X) P: 9 total points: 10+ redoubles or bids a five-card major
  (GIB: 9-). 1,245 -> 0.

## Floors on the negative double and the redouble (Rick, GIB tree, 2026-11-25)

- The one-level negative double shows `hcp>=5` besides 6 total points
  (GIB 5+ HCP; ours read from 2: a long minor and almost nothing).
  2,080 call-boards with the HCP floor wide, now none. A 4-HCP hand with
  a six-card suit passes or bids it.
- The redouble shows `hcp>=8` besides 10 total points (GIB 10+ HCP;
  ours read from 6). 6-7 HCP with a long suit bids the suit (6-9, or
  10-11 with five).

## The negative double's shape, and the cue raise's signoff (GIB tree, 2026-11-26)

- The negative double's "a five-card major bids it" (`S<=4`, `H<=4`)
  and "support for partner's major raises first" (`x<=2`) were `when`,
  which partner does not read: 1♦ (1♥) X read ♠4-8 (GIB exactly four).
  They are `shows` now, at one and two levels; no hand bids differently.
- The minors clause, `... | S>=4 | H>=4`, let a four-card holding in
  *their* major stand for "an unbid major": over 1♥ (1♠) the double read
  no minor (GIB 4+ in each; Rick 2026-09-22: "where both majors have
  been bid it shows the minors"). Now only an unbid major counts. This
  changes calls: four small spades with 4-3 in the minors over 1♥ (1♠)
  pass instead of doubling (after-interference.test, the "not a trap"
  case, now P; a 4-1-4-4 case doubles).
- Opener's minimum signoff over the cue-bid raise (1♣ (1♦) 2♦ (P) 3♣)
  is read as at most 13 declarer points in a major (4M takes 14) and 16
  in a minor (14-15 HCP without their suit stopped also signs off); GIB
  12-14. An unread signoff below takes the rest.

Measured (top 20,000): the one-level negative double (1,117 call-boards) left the top 40; the signoff's points top closed (588 -> 0), its suit lengths remain (minimum 3-card minor, GIB 4+).

## The long hand counts its own points (Rick, 2026-11-25)

Rick (2026-11-25): support points (HCP plus shortness) belong to the hand with the shorter trumps, the one raising; the hand with the long trumps counts its own points, HCP plus length (`hcp+length_points`, the engine's "decl"). The long trump hand counting support points "isn't normally done" (engine repo docs/BIDDING-MODEL.md, 3.3).

Opener's 4M over the cue-bid raise counts HCP plus length, 14+ as before
(the par measurement of 2026-09-26 was in support points; GIB's tree
after 1♥-1♠-2♠ bids 4♥ with 15-17).

## Weak jump shifts over their takeout double (2026-11-27)

`vs_to_double.jump_shift` was in the card vocabulary but no rule read
it. With `weak`, responder's jump in a new suit over their takeout
double is six cards and 5-9 HCP (Brill's announcement of its 1♣ (X) 2♥:
"6+ H, 6-9 hcp", daily 2026-11-26 board 1), and the fit-showing jump
over a double gives way. No stock .bbsa sets it (the .bbsa map has no
key), so it changes nothing on the stock cards; it exists so that the
opponents in self-play can play what Brill plays, and the doubler's
rebid in the pass-out seat (takeout-double.notes.md) actually arises.
On 100,000 random deals with both pairs playing it, against
fit-showing jumps: 369 boards changed, the acting side's contract errors
-295 (halves agree); the three-level jumps (1♠ X 3♣, 1♥ X 3♦) lose
most. Open: seven cards at the three level, as responses.bid's weak
jump shifts ask.

## Opener when they bid on over the negative double (Rick, 2026-11-27)

Second calls in competition, the opener's side (Rick: "go" on the pass,
2026-11-27). The Brill problem boards F1 (rusty-bidding-bot
`docs/reviews/2026-11-27-brill-gaps.md`): seven boards, six at positions
our self-play almost never reaches (0-5 of 100,000 boards), because our
own opponents rarely raise or bid on over a negative double.

| board | hand | auction | before | now | field |
|---|---|---|---|---|---|
| 2026-11-25 MP-strong 5 | .QT87.AKJ72.KQ42 | 1D (2S) X (3S) | P | 4H | 4H 24/24 |
| 2026-10-24 MP-strong 1 | 9.A863.AQ2.AQT97 | 1C (2S) X (3S) | P | 4H | 4H 12/14 |
| 2026-11-17 IMP-strong 5 | K74.KJ96.AK72.A3 | 1D (1S) X (2C) | 3NT | 4H | 4H 13/19 |
| 2026-11-16 IMP 2 | A876.K8.KQ8632.5 | 1D (1H) X (3D) | P | 3S | 3S 13/23 |
| 2026-11-22 IMP 5 | T74.6.AJT.AKJT62 | 1C (1H) X (3H) | P | P | 4C 8, P 14 (4C best on DD; a 4C rule lost, below) |
| 2026-10-13 MP-strong 3 | A942.Q.K7.AJT953 | 1C (1S) X (1N) | no rule | 2C | 2C 10/13 |
| 2026-10-10 MP-strong 7 | A74.K53.J752.A97 | 1D (1S) X (2S) | 2NT | P | P 12/13 |

What changed, split by the level they bid to:
- **Two level** (and their 1NT, which had no rule): game in the
  promised major with 19+ total points comes before the 18-19 notrump
  jump. The balanced minimum passes: the 2NT rebid was 12-15, and GIB's
  2NT at 1D-1S-D-2S is 19 HCP, invitational (pass 12-14 total points).
  With a weak notrump the balanced 15-17 still bids it.
- **Three level** (1x (2y) X (3z)): three of the major on a minimum,
  four of it with 16+ (GIB at 1D-2S-D-3S: 4H 15+ HCP, 16-21 total
  points). Before, the cheapest major was "minimum" at any level, so 4H
  read as 10-15 and the good hands passed. 3NT needs 14+ (partner's
  double here is 8+).
- **Over their jump**: the major in support points, 14+ (GIB at
  1D-1H-D-3D and 1C-1H-D-3H: 3S 15-17 total points), so a 12-count with
  a singleton names it.

Measured with the opener's rebids.bid changes on 100,000 random deals,
see "Second calls in competition, the opener's side (2026-11-27)" in
rebids.notes.md. From this module: the balanced minimum passing over
their two-level bid +256 IMPs on the opener's contract errors, game in
the major with 16+ over their three-level bid +61, game before notrump
at the two level +30, the major in support points over their jump +21;
dropped as losers over their jump: game in the major with 17+ (-13) and
a six-card suit short in theirs (-10, the 2026-11-22 board).

## The cooperative double of their four-level jump (Rick, 2026-11-28)

Over `1x (4y)` responder had no rule at all but 4NT and 5NT (and 4M
with a fit, total-tricks.bid), so every hand passed; the negative double
stops at `1x (3y)`. Rick: high-level doubles here are DSI ("do
something intelligent"): cooperative, showing values, partner may pull
with shape; not penalty. Responder doubles with 8+ HCP (`ask=dsi`).
Opener leaves it in, or bids on short in their suit (a singleton or
void): six of his own suit (4M, or 5m), or a four-card unbid major at
the four level. The measurement session's doubling study
(rusty-bidding-bot `docs/reviews/2026-11-28-doubling.md`, section 6):
73 Brill-field positions where a known-17 double applies, 64 down, the
field doubling 75-86%.

Open: responder's natural bids over their four-level jump (4M with a
long suit, 5m) are still missing, so a hand with a long suit of its own
doubles or passes; that is the competitive grid's (comp-grid).

Measured (2026-11-28, against bottom-review 17aacbf): the Brill replay
(brill_replay.py, Brill card, every Rusty table to date) changed six
boards, all gaining but the 6-6 freak before it bid on: IMP +32.0 over
4 boards (the sacrifice double and partner's 5S pull +10.2, the DSI
doubles of 1D (4C) +5.1 and (P) 1D (4S) +13.2, the freak's 5H +3.5),
MP +97.9 points over 2 (opener's DSI double over Texas +50, the 2NT
double +48). On 100,000 random deals (21GF, self-play) 215 boards
changed: the actor's doubling errors -21 IMPs (halves -83 / +62,
disagree), contract errors -28 (-6 / -22). By position: the sacrifice
doubles and bids on gain (5x P P: +90 over 32 boards); the 2NT double
over our weak two loses (-183 over 120 boards). In self-play our own
2NT overcall makes doubled at 10 HCP 24 times in 41, at 11 12 in 28, at
12+ 9 in 48; the Brill field's 2NT went down all 24 times. Rick
(2026-11-28): the floors stand for now; the self-play split is a
question for him.

**Superseded the same day: GIB's treatment** (Rick, 2026-11-28: use
GIB's floors and meanings for the three doubles). GIB's tree
(`gib_tree.py show`) at 1D-4C and P-1D-4S: the double is a "penalty
double", 13+ HCP, 14+ total points, so it is now `ask=penalty` at those
floors (the DSI wording and the 8 HCP floor above are history). After
1D-4C-X-P GIB's opener bids 4H/4S with four, 5D with a strong six
(15-22 total points), and passes otherwise; after P-1D-4S-X-P, 5H with
biddable hearts, 5D with a strong suit. Opener's pulls follow that: a
strong six of his own (quality good), an unbid major with four at the
four level or five at the five; no shortness needed. comp-grid's
natural 4M and 5m over the jump (merged from bottom-review 83c9b2b)
rank ahead of the double.

Measured on GIB's floors (2026-11-28, against bottom-review 83c9b2b):
100,000 random deals (21GF, self-play), 87 boards changed: the actor's
doubling errors +183 IMPs (halves +79 / +104, agree), contract errors
-60 (-41 / -19, agree; the bids on over the sacrifice double), distance
from par -89. The 2NT double over our weak two now gains (+68 over 34
boards; it lost 183 at 10 HCP). The Brill replay changed six boards:
IMP +14.8 over 4 (the sacrifice double and 5S +10.2, the double of
(P) 1D (4S) +13.2, the freak's 5H +3.5, and a loss of 12.1 on 2026-11-23
IMP board 1, where opener pulled partner's double of 4H to 4S with
four spades, GIB's pull), MP +97.9 over 2 (the Texas double +50, the 2NT
double +48). The 1D (4C) double of 2026-10-23 (13 HCP, 13 total points)
is now below GIB's floor.

**Partner's decision: defence against offence** (Rick, 2026-11-30).
Rick on the GIB pulls: "many of these doubles are penalty-ish - DSI
doubles. Often we will leave them in with a likely source of tricks,
like aces or trump strength. we may also pull them with unexpected
length in partner's suit, where we can infer the other side will be
short and have maybe 0-1 losers in that suit. it's more complex than
just a trump question." So responder's double is `ask=dsi` again, at
GIB's 13+ HCP and 14+ total points, and opener weighs the two:

- defence (`dsi_defence(y)`): three quick tricks, or trump strength in
  their suit (two with two of the top three, three with one honour):
  he leaves it in;
- offence: length beyond what his opening showed, six of his suit or a
  five-card second suit, and no defence: he bids on.

Shortness alone no longer pulls, nor GIB's bare four-card 4M: Brill
daily 2026-11-23 IMP board 1, T862.AK8.AJ93.83 after P P 1D (4H) X (P),
sits (AK and A).

Measured (2026-11-30, against bottom-review 0f18e3f; the random deals
are MP-scored, errors_diff reports IMPs): 100,000 random deals,
15 boards changed: the actor's doubling errors -52 IMPs (halves -32 /
-20, agree), contract errors +48 (+26 / +22, agree), all errors -14.
The losses are sacrifices no longer doubled with sure tricks but poor
trumps (KT64.A96.AKT.543 over their 5C; AQ4.Q742.83.A532 over 5D); the
gains are pulls that stopped. A variant reading "honours in their trumps
or three quick tricks" (not built; Rick ruled "and"): doubling -25
(-8 / -17), contract +51, all errors +6, 11 boards. The Brill replay
changed two boards, IMP +1.9: 2026-11-23 IMP board 1 sits (+12.1),
2026-10-12 IMP board 5 (AKJT42.AK52..T73 after partner's double of their
5D) now sits on four quick tricks where 5S was better (-10.2).

## More over their takeout double, and the three-level weak jump (call grid, 2026-11-28)

Over 1x (X), before: no two-level free bids, no 2NT over a minor, no
3m preempt, no double-jump preempts, no 3NT (63% of the calls through
3NT). Now:

- the two-level new suit without a jump: a free bid, not forcing, a good
  five or six, 6-10 total points, short in partner's major (GIB "Free
  bid; new suit -- 2- !S; rebiddable; 9-11 total points", Brill "Free
  bid"; 10+ with 8 HCP redoubles first, as before). Opener passes or
  raises with three and 15+.
- 2NT over a minor: Truscott, five or more and 10+ HCP, when the card
  plays `competitive_bidding/jordan_2nt:over_minor` or is the Brill card
  (Brill "TruscottMinor, 10+ hcp, 5+"; GIB "Truscott -- 5+, 11+ total
  points"). Opener 3NT with 15+ balanced, else three of the minor;
  responder 3NT with 13+.
- three of partner's minor: preemptive, six or more, under 8 (with five,
  BBA's 2m stays: the 2026-09 test case).
- double jumps in a new suit: a preempt, seven cards, 5-9 HCP. 1♥ (X) 3♠
  is Brill's splinter; we play GIB's preempt (question for Rick).
- 3NT: 13-15 balanced, no fit, above the redouble (GIB "14-21 HCP",
  Brill "Nat").

Over their one-level overcall, with `competitive.jump_shift_after_overcall`
= weak, the jump to three in a new suit is weak too: seven cards, 3-8
HCP (six-card hands double or bid the two-level suit, as BBA does). GIB
reads these as strong ("Free bid, 15+") and Brill as natural; with a
strong hand we bid the forcing new suit.

Measured on 100,000 random deals (Random_Pavlicek_21GF, the acting side's contract errors against pack 17aacbf; the whole branch -65 IMPs, halves -102 / +37, no verdict; distance from par +237): responder after their double: -59 IMPs over 273 boards, the two-level free bids losing (1♠ (X) 2♥ -39 over 26, 1♥ (X) 2♣ -36 over 32, 1♥ (X) 2♦ -22 over 23; 1♠ (X) 2♦ +25 over 32): a question for Rick (GIB's free bid is 9-11 total points, ours 6-10). Responder after their overcall (the three-level weak jump): +13 over 92.

## Over their four-level jump: responder's own suit (2026-11-28)

The coordinator's request from the comp-doubles branch: over 1x (4y)
responder had no natural call. A good six-card suit (two of the top
three, or seven) with 8+ HCP now bids four of a major or five of a
minor, to play, ahead of comp-doubles' DSI double (Rick, 2026-11-28:
high-level doubles are do-something-intelligent, cooperative), which
stays that branch's rule and keeps the other hands with values.

## Rick's rulings on the free bid and the splinter (2026-11-28)

- The two-level free bid over their double of our opening (1♠ (X) 2♥ and
  the like) is GIB's 9-11 total points, not our 6-10: the gap is more
  than a point, and 6-10 lost 59 IMPs over 273 boards on random deals.
  It ranks below the redouble, as before: 10+ with 8 HCP still
  redoubles, so the free bid takes 9-11 with fewer than 8 HCP or 9 total
  points; 6-8 with a long suit passes or makes the weak jump. Ranked
  above the redouble it lost 101 IMPs over 239 boards (halves -42 / -59)
  against bottom-review 83c9b2b: the 10-11 hands that bid 2♣/2♦/2♥
  instead of redoubling lost 133, the 6-8 hands that now pass gained.
  As written (below the redouble): +28 IMPs on the acting side's
  contract errors over 147 boards (halves +5 / +23, agree; distance from
  par -14), against bottom-review 83c9b2b on 100,000 random deals. The
  Brill-card splinter does not reach the random deals (21GF cards).
- On the Brill card the double jump in a new suit over their double of
  our major (1♥ (X) 3♠, 4♣, 4♦; 1♠ (X) 4♣, 4♦, 4♥) is a splinter: four or
  more trumps, a singleton or void, 10-15 HCP, forcing to game; opener
  bids game unless the slam rules take over. Elsewhere 1♥ (X) 3♠ stays
  GIB's preempt.
- 2NT stays the ask over their overcall of our weak two, and the weak-two
  family keeps the common floors (weak-two-responses.notes.md).

## Par test: opener's 4M over the cue-bid raise, 14 or 15 (2026-12-02)
BIDDING-MODEL §8 item 6, after 1♥ (1♠) 2♠. The variant accepts from 15 (GIB's tree: 4♥ 15-17 total points; local branch `par6`, fe60039, from bottom-review 541067b). 100k random deals, 75 boards changed: the opener side's contract errors **−150 IMPs** (halves −70 / −80, agree), distance from par −147. **14 stays.**

## Call-grid holes (2026-12-02)

Responder's double jump to the three level over their one-level overcall is preemptive (seven cards, 3-8 HCP), ranked below the two-level weak jump, so it takes only the hands that one leaves (the first version took weak jumps: -19 IMPs on 10 boards). Over their two-level overcall, where a new suit is forcing, the single jump is strong (six cards, 15+ total, forcing to game), and 1D (2C) 3D is a preemptive raise (5+, 4-9; +34 IMPs on 24 boards). Only jumps to the three level: 1H (2S) 4D and the like passed 3NT and lost (2026-12-02). GIB's tree reads the double jumps only as "biddable" and the two-level jumps as "Free bid, rebiddable, 15+"; Brill's rule sets read them as natural. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## The cue raise over a two- or three-level overcall (2026-12-02)

The cue raise (limit raise or better) was made with three clubs over
1C, with a five-card major that could free-bid, and with a balanced game
and their suit stopped. In the BEN checkpoint those cost 101 IMPs on 23
boards (contract errors -101): BEN free-bids the major or bids 3NT with
the stopper. Now the cue raise of a minor needs four diamonds or five
clubs, and over a minor the five-card major free bid and the 3NT with a
stopper have copies at priority 2, above the cue, so the cue denies them.
(Writing the major and the stopper into the cue's `shows` instead made
its denial read a later 4S raise as five hearts: penalty-doubles.test:142.)
Still open: 1D (2C) with four hearts only and game values (QT7.AQT8.AQ8.973
passes: the negative double wants both majors).

## 1NT over their one-level overcall: 8-10 (rebalance step 3, 2026-12-02)

Was 6-10; GIB's tree has 8-11 HCP, two points apart, so not a
one-point difference. Against BEN the light 1NT lost (ck2
after-interference:84, 1N->Pass on 19 of 24 boards). 100k random deals:
**+164** on the acting side's contract errors (halves +91 / +73),
doubling -81, par -72. The 2NT invitation stays 11-12.

## Read as the raise (2026-12-06)

The raise of opener's suit over their overcall now also read the Law's compete on the same call (5+ HCP and the
Law's trumps), which used to be read out of them by the raise's 7 or 8
point floor (the readings check, rusty-bidding-bot
docs/reviews/2026-12-06-readings-competitive.md, family 1). Why, the
versions tried and the measurements: total-tricks.notes.md, "Read as
the raise".

## The Brill card follows Brill: strong jump shifts, the four-trump jump raise (2026-12-06)

Brill's 1C (1D) 2S is a strong jump shift (local Brill, `/explain` and
`/bid`, rusty-bidding-bot docs/reviews/2026-12-06-brill-card-for-thorvald.md
item 2): 6+ cards, 13+ total points, single-suited, game forcing. The
Brill card now sets `competitive.jump_shift_after_overcall = strong` and
keeps `vs_to_double.jump_shift = weak` (Brill's 1C (X) 2S is 6-9).

With `strong` and a forcing new suit there was **no jump shift at all**
here (the 13+ jumps were written only for a non-forcing new suit), so
the strong jump shift is new: six or more, 13+ total points,
`second_longest<=4` (Brill's `singlesuited`), game forcing, priority 2,
two or three level. Opener's minimum continuations: support with three
(cheapest), his own suit with length (six in a major, five in a minor),
notrump with their suit stopped, else his suit as the least lie; the
game-force machinery takes it from there. It is gated by the field, so
it also reaches the other cards that set `strong` with a forcing new suit
(SAYC, Natural, Natural-4CM, BEN-GIB-BBO, and PBS cards with BBA's
`1X-(1Y)-2Z strong`): they gain the jump shift their card claims.
Deviation: Brill's three-level double jump (1C (1D) 3S) has no rule in
Brill; ours keeps none either with `strong`.

Brill's 1H (1S) 3H is preemptive with **four** trumps, 2-8 HCP (item 1;
4H 5+ and 0-8). This first came in as a Brill-card setting; since
2026-12-07 it is the default (below). 1H (X) 3S remains the splinter
(Rick, 2026-11-28); 1H (1S) 3S was already the splinter.

## The preemptive jump raise shows four trumps on every card (Rick, 2026-12-07)

Rick: "1H (1S) 3H normally shows four trumps; we are the outlier." The
jump raise of partner's major over their one-level overcall is now four
or more trumps and 2-8 HCP on every card (tuning
`after_interference.second_call.preemptive_raise.hcp_min/max`), priority
1 so four trumps jump rather than raise once; partner reads 4+ and
2-8. The setting `competitive.jump_raise_after_overcall_four_trumps`
(Brill card only, 2026-12-06) is dropped rather than flipped: one rule,
no field (the simpler of the two). A jump raise of a minor is unchanged:
five-card support, six over a minor that may be short (total-tricks.bid),
under 8 total points. Consequence: four trumps and 8 HCP now jump too
(the "support first" test at line 102 moved from 2H to 3H).

Measured against pack d21e4ec (rbb 374ba1b; bcc-worktrees/jrk-runs):
100k Random_Pavlicek_21GF (`--ew-set preempts.vul_one_honour=true`),
182 boards changed, the acting side's contract errors +135.5 IMPs
(p default; halves +51.9 / +83.6, agree), +125 at p = 1; distance from
par +40. Most from 1H (1S) P -> 3H (+88, 37 boards) and 2H -> 3H (+12,
91 boards). BEN check (10k Pavlicek, 21GF-GIB with meanings): -11680 ->
-11679 IMPs, even. Scenario tripwire (`--limit 50`): 20 boards changed,
all at 1H (1S) or its continuations (five trumps and 0-1 HCP now pass:
Game_Overcalls 13).

**2-8 is provisional (Rick, 2026-12-07).** The range stays 2-8 for
1H (1S) 3H, and the grand slam left on the margin of that run stays as
it is until trick counting exists. Rick wants a range like this settled
by probes and/or simulation rather than by eye, and sees questions of
this kind (how weak a preemptive raise may be, when partner moves over
it) as candidates for new judgment primitives. Until then 2-8 is the
working value, not a settled one.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 5 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 2 cuts under a context several auctions reach with different partner floors (the audit could not place one): a band would move with the floor, which the fixed cut does not.
- 14 cuts that sit at no band value against partner's likely floor or any existing card field for his call (opening, response, overcall, advance minimum, 1NT range): a different valuation, for the behaviour work.

## The cue raise yields to a five-card major; the doubled cue; their redouble (Brill round robin, 2026-12-14)

Thorvald's December robot round robin (Rusty 21st of 25; report in
rusty-bidding-bot `.rbb-cache/rr-2026-12/report.md`, section 6 fixes 2 and 3).

- **Board 14, 19 tables, -133 X-IMPs.** KT.T9863.Q8.AQ97 after 1C (1S)
  bid the 2S cue (limit raise or better in clubs, priority 1) over the 2H
  free bid (priority 0): partner passed the doubled cue's 2S, and 2SX went
  down three at 10 tables. The cue now `shows` no five-card unbid major
  unless the hand has game values (`hcp>=13`, `t_band_hcp_min`): the
  natural suit comes first, the cue is for the hand that cannot show its
  own suit or that shows it later. The rule's wording (the controller's brief,
  2026-12-14): "the natural 5-card major must come first".
  13+ with a five-card major and a club fit still cues (the major follows).
- **The doubled cue** (`after 1x (1y) 2y (X)`): opener had no rule and
  passed as "no rule". Now redouble with 14+ total points (the accepting
  threshold of the undoubled cue), pass with less ("minimum, nothing
  extra", priority -2); the cue bidder never passes it out: after pass he
  bids game with 13+ or the limit raise in the suit, after the redouble
  he bids game. Standard practice for doubled support cue bids (pass: no
  extras and partner bids again; redouble: accepts); not checked against
  a text. Not done: opener's natural bids over the double (a long suit, a
  new suit), and the two-level cue (1x (2y) 3y (X)), which falls to the
  generic runout.
- **Generic backstop.** One exists: base.bid's `passes_out_artificial`
  (our artificial contract, RHO passed) with a -60 runout, and the
  catch-all passes carry `!passes_out_artificial` (advances.notes.md). It
  was missing from responder-rebids.bid's and rebids.bid's catch-all
  passes (17 of them), which is how the cue bidder passed 2S doubled
  ("No further bid", priority -10, outranked the runout). They carry it
  now. Other modules' catch-alls (overcalls, vs-preempts, two-suited
  overcalls, nt-interference) were not audited here: our artificial call
  hardly arises in those positions; a scan of the 100k for "our
  artificial contract passed out" would settle it.
- **Board 10: 1D (1S) X (XX).** Opener had no rule and passed (1 table,
  1S redoubled +2). `after 1x (1y) X (XX)` now bids a four-card major for
  the one partner promised (escape), a six-card suit, else passes ("nothing
  to add, partner decides"); responder-rebids.bid runs a weak negative
  doubler to a five-card major after (XX) P (P) (see its notes).
- Tests: after-interference.test (Brill, boards 14 and 10 hands),
  responder-rebids.test.
- Measured: targeted A/B, see the PR description.

Sources: rusty-bidding-bot `.rbb-cache/rr-2026-12/report.md` sections 5 and
6 and `worst25.md` (boards 14 and 10); Rick's 2026-12-14 task; base.bid's
`passes_out_artificial` (Brill round robin 2026-10-09, board 90000102);
standard practice for support cue bids and redoubles, not yet cited to a
text.

## Doubled cue: opener's natural bids and the two-level cue (round robin leftovers, 2026-12-14)

Follows "The cue raise yields to a five-card major; the doubled cue"
above; its "Not done" list is what this section does.

- **Opener's natural bids over the doubled cue** (`1x (1y) 2y (X)`, priority
  1, sharing the redouble's 14+): a five-card second suit at the cheapest
  level (up to three hearts), a rebid of a six-card suit, and in a minor
  3NT with their suit stopped. The cue bidder holds 11+ and the bid
  shows 14+, so he bids the game (the calls after the redouble). The pass
  keeps "minimum, nothing extra".
- **The two-level cue** (`1x (2y) 3y (X)`) mirrors the one-level
  structure: redouble / pass / 3NT, the cue bidder's game after the pass,
  the redouble and the natural bid. Second suits and rebids exist only
  where the level stays below four.
- **Measured** (forced prefix, `bid-pbn --auction-prefix`, DD-score IMPs
  for the opener's side; Rusty never doubles the cue itself, so the
  position does not arise in self-play: 0 of 51 boards that reached the
  cue in the pool): `1C 1S 2S X`, 2,000 deals (N 12-16 with 3+ clubs, E 5+
  spades 8-12, S 3+ clubs 11-13 with at most two spades): +719 IMPs on
  663 changed boards, halves +423 / +296, +1.08 per changed board,
  +0.359 per board. `1C 2S 3S X`, 124 deals: +145 on 85, halves
  +109 / +36, +1.71 per changed board. (Not the errors yardstick, which
  needs the BBA table; no doubling model.)
- A test hand with four hearts and five clubs under "1H" ("15 HCP, five
  hearts: accepts") became a real five-card heart opener: the five-card
  club suit is now a second suit worth naming.

Sources: standard practice for doubled support cue bids (opener names a
second suit or rebids with extras, redoubles to accept); not yet cited
to a text.

## The three-card raise of a negative double reads three or more (2026-12-14)

Thorvald's round robin 2026-12, board 1: E's 2H on 832.AJ8.AJ6.K986
after P (1C) 1S X (P) was made by the three-card raise (priority -2) and
read by partner as the four-card raise (priority 0), so it was announced
as four hearts. A call is read by the highest-priority rules for it
(LANGUAGE.md section 8), so the three-card raises (both majors) now
share priority 0 with the four-card raises: partner reads 2H as three or
more, and the lower descriptiveness keeps them below the four-card
bids, the notrump rebids and the six-card rebid. They now also come
before naming a four-card minor, as the BBA example cited in the file
(KQ6.832.KT84.A64) does. Pack #285 listed it; the coordinator's scope,
2026-12-14.

Measured (targeted, `errors_diff.py`, merge base de4755f vs this branch,
`compare --par-all`, rel025 binary): 2,200 deals from `rbb select --from
pavlicek`, dealer N, N 11-15 with three cards in the major S's negative
double shows, E a five-card overcall of the other major, S 6+ with four
of it. Hearts pool (1,200): 66 boards changed, VERDICT +37.6 IMPs
(+0.57 per changed board, halves +9.6 / +28.0 agree). Spades pool
(1,000): 27 changed, -0.9 (-0.03 per changed board, halves differ:
neutral). The same on 21GF-DEFAULT and the Brill card. Part of it is a
choice change: with three of the major and four of a minor opener now
raises (`1S X P: 2C/2D -> 2H` -22 on 42 boards); the rest is responder
reading three or more (`P 2H P: 3H -> 2NT`, `4H -> 3NT`, +). Whole
scenario set, `--limit 50`: 32 of 17,205 boards changed, +13.3 (+0.41
per changed board, halves differ).

## Weak jump shifts are 2-3 HCP (Rick, 2026-12-24)

Brill daily 2026-12-23, MP board 5: South 2.T987432.JT.Q72, 1C (X): we
bid 1H; the weak jump (a preempt) was the call. Rick: a weak jump shift
is normally 2-3 HCP; with 4 HCP and the two length points of a six-card
suit (six total points) responder makes the simple response. So:
- over their one-level overcall, the six-card jump to the two level is
  `hcp+length_points<=5` (2-3 HCP), was 2-7 HCP;
- the seven-card jump to the three level (over an overcall, or over
  their takeout double) is at most 5 HCP (a seven-card suit carries three
  length points, so its HCP count is used, as the board-5 hand needs:
  4 HCP, 3H), was 3-8 and 5-9 HCP;
- over a takeout double the card's `vs_to_double.jump_shift=weak` six-card
  jump follows the same 2-3 HCP; the read-only reading of the opponents'
  jump over our double (a card that does not say weak) keeps its wide 5-9;
- the free one-level response above them starts at six total points
  (`t_band_6_points_min`), so the top of the jump and the floor of the
  response meet without a gap in competition.
- Not changed: the uncontested weak jump shift (`responses.bid`, 2-5 HCP,
  six cards), because the uncontested one-level response needs 6 HCP
  (`general.min_hcp_respond`), and a four-HCP six-card hand would have no
  call between them. Open question for Rick: should the uncontested
  response floor be six total points as well (a broader change)?

## The pass over their four-level jump (2026-12-24)

Over 1x (4y) and 2x (4y) responder had the DSI double, a natural suit and the
law's raises, but no pass: the pass had no rule (22 in the KK-vs-2/1 match) and
was read as nothing. It has one now, at the bottom (priority -10), so it
changes no call. The preemptive-raise texts said "under N", which the meaning
parser reads as exactly N; they say "fewer than N total points" now (the
conditions are total points).

## The pass over their overcall reads 0-12 (Rick, 2026-12-25)

Rick (2026-12-25), replacing the 2026-10-29 ruling that the pass says
nothing: responder's pass of 1x (1y) or 1x (2y) shows "no free bid, or a
trap pass". It now reads at most 12 total points (`t_stopper_points_max`,
the top of the invitational 2NT: 13+ has 3NT, the cue bid or a double),
as Brill reads it (0-12). The open reading lost 93 IMPs on 31 boards with
Brill as partner (rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/
brill-partner/report.md`).

Written as the "Tops on the passes" pattern above: the trap-pass rule,
the one partner reads every pass here by, carries the top in its
`shows`; a second trap rule one priority lower takes the trap with 13+
(it still passes, unread as before), and the priority -10 fallbacks take
the rest. No call changes, only the reading. "12 or less, or four of
their suit" would be the honest reading, but the knowledge is a range per
feature, so the disjunction reads 0-23 (tried); the length clause is left
out. Responder's passes measured on 15,000 random hands over ten
overcalls (21GF-DEFAULT): the passes that are not traps stop near 12,
except hands with four or more of their suit that are not good enough for
the trap (about 1 in 70), and a few 13+ hands with no call over a
two-level overcall (a gap of their own).

## A four-card unbid major doubles, it does not bid notrump (Rick, 2027-01-01)

Board (N dealer, NS vul): N J832.87.AKJ6.AKQ, S AKQ4.A9.7542.875, 1D (2H):
South bid 3NT (the 2026-12-02 block "13+ total points, balanced, a stopper
in {y}", priority 2) over the negative double (priority 1), which finds the
4-4 spade fit. Rick ruled: with four cards in an unbid major, responder makes
the negative double instead of bidding 3NT or 2NT.

While negative doubles are on (`neg`), the notrump responses now deny the
hand the double would show: the `1m (2y) | 1m (3y)` 3NT and both generic
`1x (2y) | 1x (3y)` calls, 2NT and 3NT, carry
`!neg | !((S>=4 | y is S), (H>=4 | y is H))` (with `x is S`/`x is H` in the
generic blocks, and no denial where the two majors are the opening and the
overcall, 1H (2S) and 1S (2H), which have no unbid major). It is the X rule's
own major condition, negated, so the double and the notrump never both fit.
Covered: every opening of 1C, 1D, 1H, 1S over a two- or three-level overcall
(1H (2m) and 1S (2m) with four cards in the other major included).
Over 1m (2m) at the two and three level the double needs only ONE four-card
major (Rick, 2027-01-01: standard for 1D (2C) and 1C (2D); it was both), so the
2NT/3NT denial there is any four-card major. The one-level 1C (1D) X keeps both
majors (Rick, same day). Opener's answers already bid a four-card major on his
own length and raise with three only on a known four (`partner.S>=4`), so the
one-major double needs no new answer; ranges are unchanged.
Tests: `after-interference.test`, the "Four cards in an unbid major" block.

## Sources

- **The preemptive jump raise over an overcall, four trumps** (Rick,
  2026-12-07: the normal treatment, we were the outlier); Brill's 1H (1S)
  3H "4+ hearts, 2-8 HCP" (local /explain, 2026-12-06) for the range.
- **2-8 provisional** (Rick, 2026-12-07): keep 2-8 for 1H (1S) 3H and
  leave the grand slam on the margin until trick counting exists; the
  range to be settled by probes and/or simulation, a candidate for new
  judgment primitives.
- **Jump shifts in competition** (2026-10-05): the ACBL convention card's
  "Jump shift in competition: weak / strong"; BBA's alerts
  ("1X-(1Y)-2Z weak") for the range and the two-level limit. Weak jump
  shifts by responder: standard practice, not yet cited to a book.

- **The conventions:** negative doubles, the redouble, the cue-bid raise
  (limit raise or better) and free bids. Standard practice, not yet
  cited to a book or article.
- **Rick's rulings:** negative doubles through 3♠ and what the double,
  redouble, raises and 1NT show; over a two-level or jump overcall, the
  forcing new suit, the 8+ double and the cue-bid raise (2026-09-22);
  "Rick's penalty standard" for the trap pass (two of the top three or
  three of the top five).
- **BBA evidence:** `bba-cli --all-meanings` on the two Basic scenarios
  ("Evidence").
- **BBA probes:** `probes/free-bid-1D-1S.toml` (2026-09-25).
- **Corpus measurements:** each section, judged by par distance and by
  side IMPs (`probes/tools/sideimps.py`); the invitational work queue
  from `probes/tools/missed_games.py` (2026-09-26).
- **Where we differ:** opener's answer to the negative double names an
  unbid four-card minor first, where BBA is inconsistent (for Rick);
  the redouble after their takeout double, where the two yardsticks
  disagree (2026-09-25, for Rick).
- **The Law of Total Tricks** for the minor raises (2026-10-02): Larry
  Cohen, *To Bid or Not to Bid* (1992); BBA's bare-SAYC raises on the
  vanilla random set, and the measurements in that section.
- **Opener's five-card rebid after a negative double** (2026-10-09):
  standard practice, not yet cited to a book.
- **Rick, 2026-10-16** (Brill daily board 8): opener's major rebid is six
  or more in any context, a five-card one the least lie; no stopper, no
  3NT; the known fit bids 4M.
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB (top 5,000 positions of 100,000 random deals), Rick 2026-11-25 (BIDDING-MODEL 3.6 and 4.3): the description rules and floors in the section of that date above.
- GIB's tree, the top 20,000 positions (2026-11-26; Rick 2026-11-25, BIDDING-MODEL 3.6): the negative double's shape shown and its minors clause, the cue raise's signoff top; Rick 2026-09-22 for "the minors".
- **Rick, 2026-11-25**: the long-trump hand counts HCP plus length, never support points (engine repo docs/BIDDING-MODEL.md 3.3); GIB's bidding tree (`probes/tools/gib_tree.py show`, engine repo) for the ranges it states.
- Weak jump shifts over a double: the ACBL convention card's "Vs takeout double: jump shift" box; Brill's announcement "6+ H, 6-9 hcp" (Brill daily 2026-11-26 board 1) for the range; otherwise standard practice, not yet cited.
- **Rick, 2026-11-27**: second calls in competition at the bottom first, on
  the Brill problem boards (F1); GIB's tree (`gib_tree.py show`) at
  1D-1S-D-2S, 1D-1S-D-2C, 1C-1S-D-1N, 1D-2S-D-3S, 1D-1H-D-3D, 1C-1H-D-3H
  for the ranges, as a check; the field's calls at each board
  (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`).
- **Rick, 2026-11-28**: the DSI double of their four-level jump
  (rusty-bidding-bot `docs/reviews/2026-11-28-doubling.md`, "Rick's
  rulings" 1); the 8 HCP floor and opener's pulls are standard practice,
  not yet cited, measured on the Brill replay and 100,000 random deals.

- Call grid, competitive round, 2026-11-28 (rusty-bidding-bot branch `undefined-calls`, `docs/reviews/2026-11-27-call-grid/tables.md` section 4, "Competitive holes"): GIB's tree and Brill's `/explain` for the meanings, quoted beside each rule; WBridge5's own auctions (1,199 deals) for frequency only. Standard practice at common floors (Rick, 2026-11-28: common values, follow-ups fixed in the higher-level work; one-point differences from GIB or Brill stay).
- **Rick, 2026-11-30**: the four-level doubles are DSI, penalty-ish;
  partner leaves them in with defence (aces, trump strength) and pulls
  with length beyond what the auction showed. The quick-trick and honour
  thresholds in `dsi_defence` are standard practice, not yet cited.
- BEN checkpoint 2026-12-02 (early-diffs, after-interference:258): the cue raise. GIB and BEN free-bid a five-card major and bid 3NT with a stopper; standard practice, not yet cited.
- Rebalance step 3 (2026-12-02/03, pack branch `rebal-compete`): static double-dummy scans of the 100k random-deal base (`bcc-worktrees/rebal-compete-runs/tools/`), measured on 100k random deals by `errors_diff.py` against `rebal-games-runs/b4dac89.json`; the BEN match ck2/s1p1/s2 (`.rbb-cache/match/` in rusty-bidding-bot).
- The readings check, rusty-bidding-bot 8eb7d88, docs/reviews/2026-12-06-readings-competitive.md (family 1), and Rick's approval of its recommendations, 2026-12-06: "Read as the raise" above (total-tricks.notes.md).
- Brill (local service, image 326fa2343a1b, 2026-12-06): `/explain` of 1C-1D-2S, 1D-1H-2S, 1H-1S-3H and `/bid` with made-up hands; rusty-bidding-bot docs/reviews/2026-12-06-brill-card-for-thorvald.md, items 1 and 2.
- 2026-12-24: the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`). The pass over a four-level bid is standard practice, not yet cited.

- **Rick, 2026-12-25**: responder's pass over their overcall reads "no free bid, or a trap pass" (replaces the 2026-10-29 "says nothing"); the top at 12 is Brill's reading and our 2NT's top. Evidence: rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/brill-partner/report.md`.
## Reading their weak jump shift over our takeout double (Rick, 2026-12-22/23)

Brill daily 2026-12-22 board 8: (P)(P) 1H X 2S "Preemptive" had no rule. The
jump is now READ as weak (5-9 HCP, the existing range) for a passed hand and
on any card that does not say otherwise (not fit-showing jumps, not transfers
after double). It is described only (`bare(C), !bare(C)`): our own responder
after their double of our opening keeps main's calls (redouble, pass, free
suit). Rick 2026-12-23.
- Weak jump shifts are 2-3 HCP (Rick, 2026-12-24): Brill daily 2026-12-23 MP board 5; the earlier ranges are Bridge Bum and BBA (see the section above on weak jump shifts); the new top is Rick's ruling.

- **Rick, 2027-01-01**: a four-card unbid major makes the negative double, not 2NT/3NT (ruling on the 1D (2H) board above; the 2026-12-02 BEN checkpoint block it limits is the "Cue-bid raise and notrump over a one-level overcall" section).

## Responder agrees opener's major after the negative double (Rick, 2027-01-01)

Regression of #396: a negative double over a minor overcall at the two or
three level now shows at least one four-card major (it showed both), so
opener's bid of a major no longer tells opener that responder holds four of
it. Constructed Competition board 922 (E deals, all vul; N AQ43.AQ54.5.KT92):
P 1C 2D X 3D 4H P, North passed (base.bid:193) where before #396 he asked
4NT and reached 6H. The slam rules ask only in a suit both hands have
shown (`shown_fit`), and the heart fit was now known to responder alone.

Fix, in this file only: responder's 4NT over opener's major is the
agreement (`sets trump=M, ask=keycards(M)`), so opener answers as to any
keycard ask. It needs four cards of the major opener bid, the fit at eight
(`we.fit`), and the slam layer's own values and side-suit controls
(`fit_slam_values | captain_survey`, `!two_bare_beside`,
`!uncontrolled_beside`); no point range, floor or priority changed. The
fit-versus-agreement design (BIDDING-MODEL.md): a privately known fit
places the contract, a public agreement allows keycard; the rule turns the
private fit into a public agreement in the same call. Without slam
interest responder raises or passes by the ordinary rules: simple and
jump rebids in the major (1D (2C) X (P) 2S / 3S) are already raised by
responder-rebids.bid, which reads opener's own four-plus cards, not the
double. Opener's reading of 4NT is unchanged (rkcb answers, trump set by
the rule). Gated on the card playing RKCB.

## The jump in a new suit over an overcall, on the Brill card (Rick, 2027-01-01; Brill daily board 5)

**Gap.** N deals, none vul: 1S (2C) 3H P P P with South J4.KJ8632.AK86.J.
Our 3H ("15+ total points, six or more hearts, forcing to game", above) was
read by Brill as "competitive values, twice-rebiddable hearts", not forcing,
and passed; par was 6S. Brill's own call with that hand is 2H, "(H >= 5,
HCP >= 9) or (H >= 5, TP >= 10, HCP >= 8)", forcing.

**What Brill plays** (local Brill `/bid`, about 400 random hands with six or
seven cards in a suit, 2027-01-01; no public fetch): over a major opening
and a two-level overcall it never jumps. Six or seven hearts after 1S (2C):
2H from 8 HCP up, X from 6-7 HCP, 4H with seven cards, 3C (artificial) with
spade support, never 3H. The same over 1D (2H), 1C (2H), 1C (2D), 1S (2D)
and 1H (2C)/(2D): the two-level suit, or the cue or 3NT. Its one jump is
1D (2C) 3H/3S, "BestMajor(S), S >= 6, HCP >= 15, Single Suited" (ten of
sixty spade hands, two of sixty heart hands, HCP 15-18). Our 3H over 1S
(2C) reaches Brill as an unknown call, read by its fallback as competitive
values. So this is not a card field (`competitive.jump_shift_after_overcall`
is the one-level overcall's, `strong` on the Brill card already) but what
the robot has as a call.

**Fix.** A tuning switch `competitive.after_interference.jump_new_suit`
(`all` by default; the `brill` profile `over_1d_2c`): the jump rules (above,
`after 1x (2y) when y is not x, new_suit_forcing`, priority 3) read it and,
on the Brill profile, apply only over 1D (2C). Every other hand bids the
forcing two-level suit, as Brill does: board 5's South bids 2H and opener's
2S/3S go on from there. Nothing else changed: the two-level bid's floor
(10+ total points), the jump's 15 and the rest are as they were. The cards
with the Brill profile are the ones Brill partners (Brill-GIB-BBO, Brill);
21GF-GIB, 21GF-DEFAULT and BEN-GIB-BBO keep the jump, which GIB's tree reads
as "free bid, rebiddable, 15+" (comment above; no new tree request made).

**Opener's reading.** Unchanged: after 1D (2C) 3H/3S on the Brill card
opener reads the strong jump (rules above, `js is strong`), as
`explain-auction` shows for 1D (2C) 3H: 6+ hearts, GF. After 1S (2C) 3H on
that card there is now no rule for the call (nothing on that card makes
it); opener's table reading is five or more hearts only.

**Responder's later calls** (1S (2C) 2H P 2S P, a game-forcing six-heart
hand): with two or more spades responder bids 4S (game in the fit) or
4H/2NT-based calls as the uncontested rules do, and 3H is read as in the
uncontested auction. With a singleton spade and 17 HCP the hand *passes*
(no rule, `rebids.bid:986`): the competitive responder continuations
after opener's minimum rebid are the strong-minor-rebid branch's block
(`responder-rebids.bid`, "Game values after opener's minimum rebid over
their call"), which, read from that branch's working tree, gives 3C, the
cue bid of their suit, game forcing. Not touched here; the pass is that
branch's to close.

**Questions for Rick.**
1. Rick's brief read Brill as "competitive, good six-card suit, not
   forcing" for the jump. Brill has no such bid: it never jumps over 1S
   (2C), so there is no non-forcing jump to play or read. I kept the
   forcing two-level suit and dropped our jump, not a weak one. Say if a
   non-forcing jump is wanted anyway (Brill would pass it, as it did).
2. 21GF-DEFAULT and 21GF-GIB play the same jump; their field
   (`competitive.jump_shift_after_overcall`) is `weak` but is read only over
   a one-level overcall, so it does not reach this rule. Their jump is
   forcing, as GIB's tree reads it; default's weak jump shifts uncontested
   are untouched. Should the default card jump over a two-level overcall at
   all, given Brill and the tuning of the two-level suit?
3. BEN-GIB-BBO plays the same jump and was not probed (BEN is not a
   partner here).

Cases: `after-interference.test` ("Their two-level overcall: the jump in a
new suit on the Brill card"). Measurement: the PR description.
Sources: Rick's rulings 2027-01-01 (close gaps only, no ranges or floors
changed); local Brill `/bid` and `/explain` probes 2027-01-01 (the
probe hands are in the PR description's summary, not committed; Brill's
answers are not committed); GIB's tree as cited in the comment above the
rules (not re-fetched); standard practice, not yet cited.
