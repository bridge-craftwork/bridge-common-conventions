# vs-preempts (`vs-preempts.bid`): notes

## Why (2026-09-27)

`probes/tools/par_blame.py` over the corpus: "the side entitled to par
let them play" cost us 98,160 IMPs from par (BBA 32,191), and the
largest shapes were their weak two passed out (3,223 boards) and their
three-level preempt passed out (1,187). Our overcall and takeout-double
rules covered only one-level openings; over 2x and 3x the only call was
pass. Rick: start on the defence against preempts.

## BBA on the Basic-Bridge card (probes, 400 random hands each)

Direct seat over 2♦/2♥/2♠ (`probes/vs-w2-2{D,H,S}.toml`; love all and
all vulnerable nearly the same):

| call | BBA's meaning | HCP seen |
|---|---|---|
| pass | up to 16 total points | median 10 |
| X | takeout, 12+, 3+ in each unbid suit (or strong) | median 17 |
| new suit at two | 5+, 12-17 total points | median 13 |
| new suit at three | 5+, 12+ (13+ vulnerable) | median 13-14 |
| jump to 3M | 6+, 15+ | 14-16 |
| 2NT | 15-17 balanced, stopper, no five-card major | 15-17 |
| 4M | 7+, game | 10-17 |

Advancer after 2♥/2♠ X P (`vs-w2-2{H,S}-X-adv.toml`): the cheapest
four-card suit 0-12 (majors first); pass with 3+ of theirs (a flat
four-card holding with values is a penalty pass); 3NT 12+ with a
stopper; the cue bid 13+ forcing to game; a jump in a major 8-11 (only
where it stays below game); 4M game; 5m game.

## The rules (step 1: direct seat; step 2: the replies)

As above, with our overcall discipline: the suit must be worth bidding
(two of the top three, three of the top five, six cards, or 13 total
points), the takeout double two or fewer of theirs, the power double
17+ HCP with three or fewer of theirs. A weak two is told from a strong
2♣ by the opener's shown maximum (12 HCP). Also the doubler's rebid (a
pass denies 17+), advancing our overcall and our 2NT, and a pass for
the weak-two side once we have acted (their competitive raises come
from total-tricks.bid).

Grid agreement with BBA: direct seat 84-89%; advancer 60-64% (the
rest mostly 3NT against a cue bid, and BBA's flat passes with three of
their suit).

## Measured (full corpus, par distance / side)

| step | full corpus | Basic_* all | Basic_* competitive |
|---|---|---|---|
| direct seat only | -905 / +6,891 | -16 / +58 | -18 / +18 |
| with the replies (kept) | **+3,291 / +11,442** | +3 / +81 | -5 / +36 |

The direct seat alone split the yardsticks because with no replies
advancer passed our double, leaving their weak two doubled; with the
replies both agree. "Let them play" fell from 98,160 to about 83,000
IMPs after step 1 alone.

## Steps 3-4: balancing and three-level preempts (2026-09-27)

BBA, balancing over 2♥ P P (`vs-w2-2H-bal.toml`): a reopening double
with 12+ and two or fewer hearts; new suits from 9 total points at the
two level, 11 at the three; 2NT 16-18; a jump to 3M with six and 15+;
it passes 65%. Direct over 3♣/3♦/3♥/3♠ (`vs-p3-3*.toml`): the double
from 12; new suits at three from 12 total points, at four from 14; 3NT
17-21 with a stopper; 4M with seven; it passes 70-80%. Grid agreement
went from 65-82% (we passed everything) to 84-91%. The replies
(advancer, doubler's rebid, advancing an overcall, their side's pass)
now also cover three-level preempts and the balancing seat: without the
balancing replies advancer left our reopening double in (2♥ P P X P P
P, +670 to them).

| | full corpus (par / side) | Basic_* all |
|---|---|---|
| balancing and 3-level, direct replies only | +2,394 / +10,957 | -45 / +10 |
| with the balancing replies (kept) | **+4,077 / +10,981** | -34 / -13 |

Corpus no-rule positions 4,679 -> 3,277. Basic_* is slightly negative
(50 boards, our E/W balancing against the Basic_Weak_2 opener): single
deals, e.g. a balancing 2♠ where par was their 4♥ making.

## Step 5: balancing over three-level, and four-level preempts (2026-09-27)

BBA (`vs-p3-3H-bal.toml`, `vs-p4-4H.toml`, `vs-p4-4S.toml`,
`vs-p4-4H-bal.toml`): balancing over 3♥ a double with 12+ and at most
one heart, new suits from 11 (three level) / 13 (four level), 3NT
17-20; over 4♥ a takeout double from 14, 4♠ with five from 14, five of a
minor from 16; over 4♠ the double is **penalty, 17+** (values); over
4♥ P P a double with 12+ and no hearts, 4♠ from 13, 5m from 15.
Advancer over our four-level double takes out into five spades over
4♥, else leaves it in. Grid agreement 74-87% -> 82-90%.

Full corpus +781 by par distance, +2,598 by side (930 boards); Basic_*
unchanged (no four-level preempts there).

## Lebensohl after the double: tried, not kept (2026-09-27)

The 21GF cards set `competitive.lebensohl_weak_twos`. BBA on
21GF-DEFAULT (`vs-w2-2{H,S}-X-leb.toml`): 2NT is a relay to 3♣ (weak,
then pass or correct; also game values with their suit stopped, then
3NT: "slow shows"); a direct suit at the three level is constructive,
9-12; the cue bid 12+; a direct 3NT. Written as a variant gated on the
card field, it lost on both yardsticks every time (full corpus, par
distance / side, against the natural rules on the same cards):

| version | full corpus |
|---|---|
| relay, constructive suits, slow-shows 3NT | -653 / -2,256 |
| + the doubler's natural 2NT accept gated off (it answered the relay with 3NT) | -961 / -1,497 |
| + a strong doubler breaks the relay (3NT with 19+) | -264 / -669 |
| + weak 2NT only without a four-card major at two; stopper route from 11 | -736 / -1,013 |

(Superseded 2026-10-05: see "Lebensohl after the double: played from
the card" below.) Reverted: the natural structure is used on every card, including those
that list Lebensohl. **For Rick:** the card says we play Lebensohl
there, and par says the natural replies (a weak three-level suit
0-10, 3NT with a stopper, the cue bid) do better in our engine. Keep
natural, or play the card's convention and accept the cost while the
Lebensohl continuations mature?

## Lebensohl after the double: played from the card (2026-10-05)

Rick's pace ruling (2026-10-05, CLAUDE.md "Pace"): the card decides and
the cited definition is the spec, so the cards that list Lebensohl (all
21GF cards) now play it; Basic-Bridge and Precision keep the natural
replies. **The trade:** the 2026-09-27 table above says the natural
replies did better on par in our engine; we accept that cost for
playing the partnership's card, and the big par runs come back to it
in the periodic batch.

Over 2D/2H/2S doubled (direct or balancing), advancer:

| call | meaning |
|---|---|
| 2-level suit | natural, 0-10 (the natural rule, unchanged) |
| 2NT | relay to 3C: 0-8 with a suit to play at three (no four-card major biddable at two), or 13+ with their suit stopped and no five-card unbid major |
| 3-level suit directly | constructive, 9-12 HCP, four or more |
| cue directly | 13+, exactly four of an unbid major, no stopper ("fast denies") |
| 3NT directly | 13+, no four-card major, no stopper |
| 4M | five or more of an unbid major and 11+ |
| pass | penalty (as before), or five or more of theirs and 0-8 |

After 2NT the doubler bids 3C (3NT with 19+ and their suit stopped);
advancer passes with clubs, corrects to a lower suit (weak), or shows
game values with a stopper: the slow cue (four of an unbid major) or
3NT. The doubler answers either cue with an unbid four-card major,
else 3NT.

Fast-lane compare (`Lebensohl_vs_Opps_W2_*`, 150 boards): call agreement
83.5% (natural) -> 89.2% (NS 65.0% -> 77.7%). Remaining divergences at
the convention's calls, classified:

- BBA style: BBA's doubler breaks the relay with an artificial 3 of
  their suit on strong hands (we bid 3C, or 3NT with 19+ and a stop);
  BBA bids a direct 3NT *with* a stopper on several balanced 13-15s,
  against its own scenario text and the slow-shows rule we follow; a
  flat 10+ with four of theirs we pass for penalty where BBA relays.
- BBA's constructive range starts at 9 HCP: its 8-counts relay (our
  ranges were moved to match: weak 0-8, constructive 9-12, game 13+).
- Don't care: single boards of judgment (BBA 2S with four spades and 12
  where we bid 4S).

**For Rick:** the doubler's strong relay break (BBA's artificial cue)
is not written; tell us if you want it.

## Their 4C / 4D, and their preempt raised (2026-10-15)

From the Brill dailies (Rusty South, 21GF-GIB):

- **Brill daily 2026-10-14 board 5** (IMP): (P) 4C, South
  T865.AQ.AQ74.A95 (16 HCP) passed: nothing was written over a
  four-level minor. Now: a takeout double with 14+ short in the minor
  and both majors, or 16+ with any shape (the strong hand's only call
  at the four level); 4M natural with five, 14+; the other minor with
  five, 16+; balancing a little lighter; the advancer bids a four-card
  major or the other minor with five, else leaves it in. Not fixed in
  the replay: the 21GF cards play Namyats, so our engine reads Brill's
  natural 4C (KJT8763) as a strong heart preempt, and the defence
  stays out for an artificial 4C. That needs the opponents' own card
  (the Brill stock card under way elsewhere, `--ew-card`). A 4m that no
  rule reads (Basic-Bridge has no 4m opening) counts as natural.
- **Brill daily 2026-10-14 board 4** (IMP): (2D) P (5D), South
  AQJ7.AKQT94.-.K84 doubled for penalty on strength and 5DX made with
  6H/6S on. Over their preempt raised to the four or five level: a
  six-card major from 16 total points (18 at the five level) bids it,
  ahead of the double; a six-card minor from 18; the double is takeout,
  16+ with at most one of theirs; the advancer pulls only with a
  five-card major and at most one of theirs. Replay: 5H (doubled,
  making), +18 IMPs on the board.

Measured with the penalty-doubles.bid change of the same day (full
corpus, `compare --par` against main a12e72e, errors_diff): the calls
these blocks now make, 66 boards, contract +101, doubling +93, par
+164 (mostly 4S/4H/5m over their raised preempt where the strength
double or a pass stood before). Tripwire at `--limit 50`: 3 boards
(3C P 4C 4S twice, 2H P 4H 4S). The four-level minor defence changes
no corpus board (BBA's corpora open 4m rarely, and our cards read it
as Namyats).

**For Rick:** the takeout double of the raised preempt is the same
call as penalty-doubles.bid's strength double (balanced 17+ with two or
more of theirs); partner reads it by the takeout rule here, which has
the higher priority, and pulls with five of a major and shortness.
Fine for the Brill board; say if the double there should be "cards"
(optional) rather than takeout.

## Next

The weak-two side's own continuations over our double (redouble, new
suits).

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

- (2x) P: 18 total points (GIB 18-), 2,955 call-boards -> 0.
- (3x) P: 20 (GIB 20-); not in the top 5,000 positions' list.

## The doubles of their preempts are read as the unbid suits (Rick, GIB tree, 2026-11-25)

The takeout doubles of (2x), (2x) P (P) and (3x) ("or any 17+") are
read as the unbid suits, 2- in theirs, 12+ (GIB: 3+ in each unbid
suit, 2- in theirs, 13+). (2x) X: 963 call-boards with lengths
min-wide, now none.

Responder's pass after their interference over our preempt
(2x (X), 2x (2y), ...): read as at most 13 total points (GIB 13-;
900 call-boards), the pass with a fallback as in "Tops on the
passes".

How it is written: a second rule for the same call, never chosen
(`when bare(C), !bare(C)`: no hand meets it, and a reader cannot judge
it, so it stays possible when the call is read), one priority above the
rule that bids. Partner reads the call by the higher rule alone
(docs/LANGUAGE.md section 8), so the description narrows and no call
changes (BIDDING-MODEL 3.6; the idiom of rkcb-1430.bid). The cost: these
calls count in compare's "calls read as a higher rule than chose them".

## Second calls after their weak two (Brill gaps, 2026-11-27)

- The overcaller after their raise and partner's pass, `(2x) 2y (3x) P
  (P)`: a six-card suit with 12+ competes (2♦ 2♠ 3♦ P P with
  AJ9732.KQ6.9.KT6: 3♠, field 8 of 16).
- The doubler after they bid on (their raise to three or four, or a new
  suit raised or not): a six-card major with 18+ total points (2♦ X 2♥ P
  3♥ with AQJT93.K5.KJ4.AK: 3♠; 2♦ X 4♦ P P with KJ9.AKT532..AQ53: 4♥).

## Over their weak two raised to three (competitive round, 2026-11-28)

Nothing was written for `(2x) P (3x)`, so the seat after the raise
passed by advances.bid's fallback. In the Brill dailies the field
doubled 2D P 3D with A632.K97.8.AQJT2 (19 of 24), bid 4D over 2H P 3H
with seven diamonds (16 of 22), and bid 3S over 2D P 3D with six
spades (16 of 21). The raise is weak, so the seat now plays the
defence to a three-level preempt: the takeout double from 12, a suit at
the three level from 12 and at the four level from 14, 3NT 17-21 with
their suit stopped, four of a major with seven. The advances (the
double's answers, the doubler's rebid, the raises of the overcall) also
read `(2x) P (3x)`.

**Measured** with advances.bid's overcaller-after-raise rules (that
section has the total): this family is about +164 IMPs of the +738.
Every row gains except the four-level minor over 2S P 3S (-17 over 8
boards, left at the three-level block's 14 total points).

## Over their strong 2♣ (call grid, 2026-11-28)

Before, no call over their 2♣ but pass. Natural, lead-directing and a
little obstruction: a two-level suit with five good cards or six (5-14
HCP), a three-level suit as a preempt (seven, or a good six, 4-10), and
the double for good clubs (five with three of the top five, or AK; 6+).
GIB: "twice rebiddable, 9+ total points", "Preempt -- 7+; 5-9 HCP",
X "6+ HCP; rebiddable !C; !CKQ"; Brill "Overcalling 2C Opener". 2NT and
3NT stay undefined (nobody names them). Advancer raises by the law
(total-tricks.bid).

Measured on 100,000 random deals (Random_Pavlicek_21GF, the acting side's contract errors against pack 17aacbf; the whole branch -65 IMPs, halves -102 / +37, no verdict; distance from par +237): over their 2♣: -21 IMPs over 290 boards. The first run lost 168 over 20 boards on 3♣: advancer read it as Michaels over a weak two (two-suited-overcalls.bid, now `x is not C` unless 2♣ is natural) and bid 4♥.

### The defence is gated on the reading, not an HCP floor (Rick, 2026-12-23)

The defence (and suction's `suc_vs_2c`, `suc_2c2d_*`) used to need `rho.hcp.min >= their_strong_2c_min` (17). Brill's announced strong 2♣ text has a 16+ HCP branch ("losers <= 1 and 16+ HCP"), which the heard-text reading (rbb PR 258) turns into `hcp>=16`: the gate failed, no defence applied, South passed. Brill daily 2026-12-18, daily IMP, board 7 (South J4.T42.K987653.9, all vul): main read it by our own 17 and bid 3♦; with the text, Pass. Now the gate is `rho.last_artificial`: the 2♣ is read by a rule marked artificial (the strong 2♣), so a natural 2♣ (Precision 10-15, Benjamin eight tricks) still fails it and an announced floor does not matter. `their_strong_2c_min` is gone. `.test` cannot carry announced meanings; the heard-text check was `rbb call J4.T42.K987653.9 -a "Pass Pass Pass 2C" -d S --vul All --scoring IMP -c Brill-GIB-BBO --meanings '["","","","Strong -- losers <= 1 and 16+ HCP or 22+ HCP"]'`: Pass before, 3♦ after.


## The doubler of a weak two over their raise to three (Rick, 2026-12-08)

2♠ X 3♠ P P with 72.AK5.AQ9.AKJ82 passed (Brill daily 2026-12-07
IMP-strong b4; the field doubled or bid). Below the six-card major
(18+), 18+ total points now bids a five-card major at the three level
or a six-card minor, else doubles again: extra values, still takeout,
three of their suit at most. Advancer answers as takeout (pass with
four trumps, or three and 5+; 3NT with a stopper; a major; the longer
minor). The same as takeout-double.bid's (1x) X (3x) P (P); its notes
("The doubler at the top", 2026-12-08) carry the measurement. Tuning:
`doubles.takeout.second_call.raised_re_entry.points_min` (18).

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 1 cut that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 14 cuts that sit at no band value against partner's likely floor or any existing card field for his call (opening, response, overcall, advance minimum, 1NT range): a different valuation, for the behaviour work.

## Advancer's likely floor for the game cuts: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 1): the overcaller's game cuts on the card's advance minimum (`strength(X, hcp, adv_min)`, #176) were tried on advancer's likely floor, measured on bottom-review 3dd6463, the actor's contract errors p-weighted. Not adopted; adv_min stays. (The honest floor was not tried: advancer's is 0, a 25-point overcall for game.)

- Here (3NT over their preempt, 18+ with a stopper): the 100k offset 1 -96.4 IMPs on 69 boards (halves -68.3 / -28.0, agree), offset 2 -97.3 on 64 (-74.8 / -22.5, agree).

## bba-gap study (2026-12-11): advancing a three-level overcall

After (2x) 3m (P) the invitational raise to 4m went (BBA passed on 130
100k boards where we raised, -107 IMPs on our contract errors): 4m is
past 3NT and short of game. A major's raise to 4M is the game and stays.
3NT is allowed with three-card support for partner's minor (BBA bid 3NT
over our pass, 22 boards, -86). Standard practice: no four-level minor
invitations over a preempt.

## The doubler's strong cue after the relay, `bba` only (bba-gap, 2026-12-11)

`tuning competitive.vs_preempts.doubler_cue` (default false;
`general.style=bba` true): (2M) X P 2NT P, the doubler with 18+ HCP and four
cards in the other major cues their suit (3S over 2S, 3H over 2H) instead of
completing 3C; artificial, game forcing, advancer answers 3NT with their
suit stopped, else a major of four, else 3NT anyway. BBA does it with
18-21 HCP (106 of 129 probed boards also have the four-card major). 15
random / 115 corpus boards, -30 / -20 IMPs with 3C. Not changed by default;
the advancer's answers are ours (BBA's were not probed).

## GIB gap scan, 2026-12-14

Rick, 2026-12-14: over their weak 2S, 4S shows both minors, five-five, 20+ total points, forcing (GIB's tree at 2S: "Minors -- 5+ C; 5+ D; 20+ total points; forcing to 5C"; 4NT says 18+, not written). Partner takes the longer minor, clubs when equal. Tuning `competitive.vs_preempts.direct.minors_cue.points_min`. Only over 2S: GIB's 3S over 2S is a two-suiter in the other major and a minor, and the cue over 2H is not in the scan.

**Defence to their 2NT (Rick, 2026-12-14): natural for now.** GIB's tree gives 3C/3H preempts over a 2NT opening ("Preempt, 7+, 5-9 HCP"); the defence to 2NT stays as written (natural), nothing added.

**No power cue (Rick, 2026-12-14):** GIB's "25+ HCP forcing" cue of their suit over a one-level opening (3S over 1S, 2H over 1H-1S) is not written; the scan read it as an opener-side meaning at a defender seat.
## The power double of a preempt is read, and bid on (Rick 2027-01-01)

Gap: a 17+ hand doubled a preempt, partner answered, and the doubler's
strong rebid was ignored by the reading (`2D X P 3C P 3S`: South still
read as 3-4 spades, 11-27; North passed 3S; 6C and 6S make; the
`2H X P 2S P 3D` rebid had no rule at all). Rick: close gaps, no point
boundary changes. Nothing below moves a range, a floor or an existing
priority; the 17+ is the rules' own.

- **The double's reading** is left as the shape (3+ in each unbid suit,
  two or fewer of theirs, 12+), as at the one level
  (takeout-double.bid: "the ranges stay the shape"). Widening it to
  "or 17+ with any shape" was tried and dropped: the doubler's spades
  fell to 0-4, so `rkcb-1430.test:336` (`2H X P 4S P`: 4NT with four
  spades opposite 4S, a fit shown) lost its public fit and passed. What
  fixes the gap is the rebid's `converts X` below: the rebid drops the
  double's shape and reads the hand by itself, so the contradiction
  (`3S` read as 3-4 spades) goes.
- **The doubler's rebid** (after the advance 2y, 3y, 4y, direct or
  balancing): a five-card suit (S, H; D, C only with no five-card major,
  up to the three level), a six-card major jumped to game, the cue bid of
  their suit with any shape (hearts, spades, diamonds), each converting
  the double. The existing raise, 4M, 3NT and the minimum pass are as
  before.
- **Force (Rick 2027-01-01).** Opposite a constructive advance (partner
  shown 9+ HCP: the direct three-level suit of the Lebensohl structure,
  9-12) the strong rebid is **game forcing**, 17 + 9 = 26+. Opposite a
  free advance that can be nothing (0-10) it is forcing for a round. Each
  is written twice (game forcing at priority 2, when `partner.hcp>=9`).
  Not set: the raise of partner's suit (4M is game; a raise of a minor
  below game stays unforced), 3NT.
- **Over the Lebensohl relay.** 3C as asked hid the power double; a
  five-card major (17+, priority 2, above 3C) is now bid over the relay,
  forcing for a round (`3N` 19+ with their suit stopped is as before).
- **The advancer's continuations** (`pv_new`, `pv_cue`, `pv_leb`):
  a major raised with two or more (the doubler promises five), a minor
  with three, 3NT with their suit stopped, his own six-card suit again,
  the least lie last; pass is ruled out by the force. After the cue: a
  four-card suit (majors first), 3NT with a stopper, his own suit.
- **Slam.** With a five-card suit opposite a two-card raise the fit is
  seven cards, not the eight the keycard rules need (`bid rules` shows
  `shown.S.min+partner.S.min>=8` false), so 4NT is not offered after
  `3S P 4S`; a three-card raise is read the same as a two-card one. Left
  (the reading of the raise is honest); question for Rick below.
- **Standard-Modern-Precision** plays Rubensohl over the double
  (rubensohl.bid), which reads the doubler's rebid itself; the strong
  branch of the double is read there too, the rebids are that module's.

Judgment noticed, left alone: after `2H X P 2S P 3D P 3S` the doubler
passes with 21 HCP (forcing for a round is satisfied; the game decision
is the game rules'). The Lebensohl doubler's 3C completion still hides
17+ when there is no five-card major (only 3NT with 19+ shows it).

Questions for Rick: (1) should the two-card raise of the doubler's major
after a game-forcing rebid be read as a fit for the keycard rules (a
3-card tier would misread 2-card raises)? (2) after a round-forcing
rebid opposite a 0-10 advance, should the doubler who shows 17+ be made to go on to game after the
advancer's minimum answer?

## Sources

- **Rick's rulings:** start on the defence against preempts (2026-09-27).
  The overcall and takeout-double discipline comes from the rulings in
  `overcalls.notes.md` and `takeout-double.notes.md`.
- **BBA probes (Basic-Bridge unless noted, 400 random hands each):**
  `probes/vs-w2-2D.toml`, `vs-w2-2H.toml`, `vs-w2-2S.toml`;
  `vs-w2-2H-X-adv.toml`, `vs-w2-2S-X-adv.toml`; `vs-w2-2H-bal.toml`;
  `vs-p3-3C.toml`, `vs-p3-3D.toml`, `vs-p3-3H.toml`, `vs-p3-3S.toml`;
  `vs-p3-3H-bal.toml`; `vs-p4-4H.toml`, `vs-p4-4S.toml`,
  `vs-p4-4H-bal.toml`; Lebensohl on 21GF-DEFAULT, `vs-w2-2H-X-leb.toml`
  and `vs-w2-2S-X-leb.toml`.
- **Corpus measurements:** `probes/tools/par_blame.py` for the motive,
  and each step judged by par distance and by side IMPs.
- **Lebensohl after the double** (2026-10-05): Bridge Bum, "Lebensohl
  over weak two bids" (https://www.bridgebum.com/lebensohl_over_weak_two.php):
  2NT relay for weak hands and slow-shows game hands, direct three-level
  suits constructive, the cue four of the unbid major, fast denies;
  Larry Cohen, "Lebensohl" (https://www.larryco.com/bridge-articles/lebensohl)
  for fast denies / slow shows. Practice-Bidding-Scenarios
  `btn/Lebensohl_vs_Opps_W2_*.btn`. Deviations: ranges in HCP from
  BBA's corpus (weak 0-8, constructive 9-12, game 13+) rather than the
  source's 0-7 / 8-11; a five-card unbid major with game values bids
  game rather than going through the cue; the cue promises exactly four.
  Played on the cards that list it, against the earlier par result
  (the section above); Rick's pace ruling, 2026-10-05.
- **Four-level minors and raised preempts** (2026-10-15): doubles of
  preempts below 4S are for takeout, partner converting with length in
  their suit (Bridge World Standard's treatment of doubles of
  preempts; not checked against the text here). The thresholds (14 /
  16 / 18 total points) are ours, a level up from the three-level
  block, not quoted. Motive: the Brill dailies named above.
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB (top 5,000 positions of 100,000 random deals), Rick 2026-11-25 (BIDDING-MODEL 3.6 and 4.3): the description rules and floors in the section of that date above.
- Brill daily problem boards, 2026-10-08..11-26 (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`, patterns F2/F3/F4): the field's calls at each position, scored at double dummy; GIB's tree at the same positions as a check (`gib_tree.py show`).
- Over their raised weak two (2026-11-28): the three-level block reused (BBA probes `vs-p3-*.toml` above); motive, the Brill dailies' regret queue (rusty-bidding-bot `docs/reviews/2026-11-28-brill-regret.md`); judged on 100,000 random deals.

- Call grid, competitive round, 2026-11-28 (rusty-bidding-bot branch `undefined-calls`, `docs/reviews/2026-11-27-call-grid/tables.md` section 4, "Competitive holes"): GIB's tree and Brill's `/explain` for the meanings, quoted beside each rule; WBridge5's own auctions (1,199 deals) for frequency only. Standard practice at common floors (Rick, 2026-11-28: common values, follow-ups fixed in the higher-level work; one-point differences from GIB or Brill stay).
- The doubler over their raise to three (2026-12-08): Rick's ruling that day; sources and measurement in takeout-double.notes.md (same date).
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
- bba-gap study, 2026-12-11 (rusty-bidding-bot main 97b59ed; per-board data in bcc-worktrees/bba-gap/boards.csv): the first differing call against BBA on the corpus, the 100k random deals and the BEN triangle, judged on the acting side's p-weighted contract errors.
- **Rick, 2026-12-23:** gate the strong-2♣ defence on the 2♣ being a strong artificial opening, not on its HCP floor (board 7 above).
- **The power double's reading, rebids and continuations** (Rick
  2027-01-01): standard practice for the strong takeout double of a
  preempt (double first, then bid the suit or cue), not yet cited; the
  shape follows the one-level double in takeout-double.notes.md (Larry
  Cohen, "Double and Bid"; Robson/Segal, Partnership Bidding; chapter
  references there). The force ruling (game forcing opposite a
  constructive advance, round forcing opposite a free one) is Rick's.
