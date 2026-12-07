# total-tricks (`total-tricks.bid`): notes

## Guidance (Rick, 2026-09-27)

From Basic_Takeout_Double 193 (1♥ (X) P (2♥) 3♥ P P, North
T3.J.AJ8763.KJ87; BBA 4♦, our engine had no rule):

- When both sides are actively bidding and the HCP look roughly equal,
  compete to the level where the tricks needed equal our total trumps:
  South's double nominally shows four diamonds, North has six, so 4♦.
- The double can be counted because South cannot hold the power
  double: after North's cue bid a power double would have acted, and
  the deck (North 10, East about 16) leaves South too little. These
  are likelihoods, not certainties: play for the 19 hands in 20.
- Treat the double's three-card minimum as more likely four: a double
  of a major nearly always has the other major, of a minor less so.
- Vulnerability tempers it: at unfavourable, hedge by a trick.

## How it is built (steps a-d, each measured)

- a. The double's power branch in HCP (17+), the overcall to 16
  (takeout-double.notes.md): BBA's power doubles step up at 17 HCP.
- b. Engine: the 40-HCP deck caps every seat, publicly and from the
  chooser's own hand; the cap collapses the double to its shape.
- c. The doubler's pass denies the power double (takeout-double.bid).
- d. This module: my length plus partner's shown minimum, plus one
  when partner's three is a takeout double of their major (four is the
  norm there: other major 68%, a minor 73%;
  `probes/tools/takeout_shape.py`), bid exactly that level less six, at
  most the four level, one lower vulnerable against not. Needs 5+ HCP
  of my own and not clearly our hand (my HCP plus partner's minimum at
  most 24). A sign-off (`ask=signoff`): partner passes. Priority -4,
  below every rule that describes a hand.

## Measured (full corpus, par distance / side; Basic_* competitive)

| variant | full corpus | Basic_* comp. |
|---|---|---|
| any time they have bid, no floor | +1,723 / +16,098 | +98 / +280 |
| still bidding, no floor | +468 / +17,438 | +84 / +346 |
| still bidding, 5+ HCP | +1,996 / +12,084 | +79 / +237 |
| still bidding, 7+ HCP | +1,673 / +8,818 | +103 / +224 |
| any time, 5+ HCP, sign-off | +3,486 / +11,559 | +101 / +182 |
| **still bidding, 5+ HCP, sign-off (kept)** | **+2,052 / +12,162** | **+79 / +237** |

"Still bidding" = one of the opponents' last calls was not a pass,
Rick's "both sides actively bidding". Without it the rule scores more
par (+3,486) but fires once they have gone quiet: a minimum doubler
raised advancer's 0-8 1♠ to 2♠, and responder overrode opener's
decline of the limit raise. Those are wrong bridge, so the restriction
stays. Basic_* N/S: -1 / +6. Failed games in contested auctions rose
(2,133 -> about 2,488 in the unrestricted run), expected from a
competitive rule; par still gains.

Two cases in the test files that expected a pass now compete, as the
rule says: 1♠ (2♦) X (3♦) 3♥ with six diamonds, 4♦; 1♠ (X) 2♠ (3♣) P P
with four spades, 3♠.

## Open

- **For Rick:** the unrestricted version's extra par (+1,434) comes
  from contested partscore auctions where the opponents paused for a
  round (raising partner's balancing bid, the doubler raising
  advancer). Some of that may be worth a narrower rule.
- The hedge is one level at unfavourable only; favourable is the plain
  count.

## Not after our game (2026-09-27)

Ticket basic-takeout-double-b100: `1H X P 2H 3H 3NT P 4C`, the LoTT
pulling partner's 3NT to four of a six-card minor. Rick: we do not pull
partner's 3NT to a minor unless looking for slam; the six clubs are
tricks in notrump and 3NT promised the heart stopper. The context now
requires `!game_reached`. Tiny on the corpus (5 boards: +20 par, −12
side IMPs), adopted on Rick's ruling. Keeping the LoTT out of the whole
game force was worse: it sent a hand with a singleton heart jack to 3NT
(the 4♦ case in total-tricks.test).

## Three rules instead of twelve (2026-09-30)

The judgment layer's Phase 0 (docs/JUDGMENT-LAYER.md) rewrote the file
with named conditions: `doubler_four(x)` (partner's three counts four
after a shape takeout double of their major) and `lott_trumps(x)`
(`we.fit(x).min + doubler_four(x) - unfavourable`, a condition counting 1
or 0). One rule per level, with a guard, `doubler_four(x) |
!doubler_four(x)`, that keeps the old behaviour of firing only once the
double's shape is known either way. On the full corpus our calls did not
change (170,633 boards, identical auctions and replays); only the
explanations did: the "a trick hedged vulnerable" and "partner's double
counted as four" wordings are gone from 577 calls, which now read as the
plain level. The context uses `they.still_bidding` for `!lho.last=P |
!rho.last=P` (the same test).

Measuring it exposed a cache bug in the engine: descriptiveness was
cached by rule and calls only, so a `shows` reading the vulnerability
(`unfavourable`) took whichever board filled the cache first when boards
are bid in parallel. The key now carries the values of such terms.

## The weak raise to two only against a bid (2026-10-02)

"Still bidding" (one of their last calls is not a pass) let the
two-level rule raise partner's one-level overcall on 5-6 HCP and three
trumps after `(1D) 1S (P)`: opener had bid once and responder passed,
so nobody was competing. BBA on bare SAYC passes these (raises from
about 9 HCP with three trumps, 7 with four). The two-level rule now also
needs `they_compete`: the last bid or double at the table is theirs,
made over our side's last bid (RHO's call, or LHO's when partner and RHO
have passed since).

Measured on top of the minor-raise change (errors yardstick, IMPs; even
/ odd boards):

| set | boards | errors | contract / doubling | distance from par | side IMPs |
|---|---|---|---|---|---|
| vanilla SAYC random | 218 | +152 (+114 / +38) | +19 / +133 | −16 | +200 |
| corpus | 272 | +126 (+45 / +81) | +101 / +25 | +94 | +60 |
| 21GF random | 189 | +152 (+121 / +31) | +29 / +123 | −5 | +175 |

**The same restriction on all three levels was tried and not kept.** It
gained on the errors line (+393 vanilla, +383 corpus, +426 21GF, both
halves) but only through the doubling errors (+1,482 doubling against
−1,089 contract on vanilla), and distance from par lost 753 / 916 / 679.
By level: the two level gained on every count; the three and four levels
lost on contract errors and par everywhere and gained only because our
defenders, who double 3.4% of the chances against BBA's 13.8%, were no
longer given a chance to miss a penalty double. A gain that depends on
our weak doubling is not one to bank (penalty-doubles.notes.md), so the
three and four levels stay as they were (e.g. (2♠) 3♥ (P) 4♥ with ten
trumps, a raise they have not bid over yet, gained under both).

## Diagnosis: where "did not compete" comes from (2026-10-02)

Vanilla SAYC random set (95,558 deals, BBA on bare SAYC), "how each
table met par", class *did not compete or bid on (the side with par)*:
ours 10,922 boards / 91,512 IMPs against BBA's 8,266 / 64,882 at main
52174cf. `probes/tools/compete_diag.py` splits it (figures after the
commits of this date; the split barely moved):

| the side that should have bid | ours bds / IMPs | BBA bds / IMPs | gap |
|---|---|---|---|
| never came in | 3,717 / 28,894 | 2,533 / 18,480 | 10,414 |
| came in only with a double | 548 / 4,929 | 400 / 3,281 | 1,648 |
| had bid (opened or overcalled) | 6,759 / 58,327 | 5,333 / 43,121 | 15,206 |

By the level of their last bid, where we had bid: one level 841 / 6,023
against 262 / 1,612; **two level 3,066 / 24,557 against 1,541 /
10,815**; three and four levels at parity; five level BBA worse.

**The decisive pass is rarely the call that differs.** On 7,368 of our
11,024 boards BBA's auction never reached our last pass at all; where
it did, BBA passed too in most cases ("Defending: nothing more to say":
BBA passes 2,174 of 2,833, bids 504, doubles 155). The first call where
our auction left BBA's, on these boards (our errors minus BBA's):
both sides in +10,227 (4,573 boards; mostly responder's and advancer's
first call over interference: the negative double, free bids, raises);
our first entry over their opening +6,523 (3,113); the opening +2,372
(957).

**par_blame's "Defending: nothing more to say"** ("W outbid, did not
compete", 3,825 boards / 28,694 IMPs at main; 3,814 after): the rule is
also the pass of the fourth seat at its *first* call, after (1x) P (1y),
(1x) P (1NT) or (1x) P (2x), because `overcalls.bid` covers only the
direct seat. Where BBA acted at a position this rule passed, 78% of
the boards (5,187 of 6,609) and of the IMPs were such first entries.
That is the one-level overcall decision, out of scope here (Rick's
separate probe).

**BBA's balancing over their fit loses on the errors yardstick.** At
(1x) P (2x) P (P) BBA balances in 353 of 1,938 boards (X 128, a suit
225), we never do; on the boards where that was the first difference
BBA's balance did worse than our pass (X −142, 3♣ −68, 3♦ −13, 3♥ −27
IMPs). No balancing rule was written.

## The floor and top are shown (Rick, GIB tree, 2026-11-26)

The three "Competes: to play" rules required 5+ HCP and a combined
minimum of at most 24 HCP (`we.hcp.min <= 24`, "not clearly our
hand") in `when`, which partner does not read, so every competitive
raise read 0+ points (GIB's tree: 3-8 total points for 2H X 3H, 4-17
for the Law raise of a weak two over an overcall, 4+ for the Law's
game). Both are now `shows`: at least 5 HCP and at most 24 less
partner's floor, 12 opposite an opening, 20 opposite a weak two. No
hand bids differently; partner reads the range. Measured (top 20,000): floors 1,229 call-boards wide -> 363; the top opposite a weak two stays open (909 -> 880) until responder has a game raise over interference.

Left: opposite a weak two over their interference responder has no
constructive call (weak-two-responses.bid is written for 2x (P) only),
so the Law's 3x with three trumps takes hands up to 20 HCP, where GIB
tops at 17 and the uncontested 4x game raise starts at 15. A game raise
(and the 2NT ask) over interference would set the honest top.

## Tried and not kept (2026-10-02)

Each measured with `probes/tools/errors_diff.py` against the kept
changes before it.

- **Pushing a trick at favourable** (`lott_trumps` + favourable):
  errors −2,756 on vanilla (both halves), but contract errors +1,805 and
  distance from par +1,803. The whole loss is doubling errors (−4,561):
  our defenders, who double 3.4% of the chances, failing to double the
  extra level. For Rick: under competent doubling the push looks right.
- **Opener over their balancing double**, 1x (P) P (X): the redouble with
  17+ and the jump rebid with six and 17+ gained on vanilla (+433) and
  21GF (+319) but not on the corpus (+9, halves +83 / −74), and distance
  from par lost on all three (−254 / −170 / −259). BBA's lighter actions
  (a six-card rebid at two, a second suit) lost 586 IMPs on 2♣ alone.
- **Responder's raise over their takeout double from 6 total points**
  (was 4; BBA passes 3-5): +65 on vanilla, contract −39, side IMPs −283.
- **The two-level Law rule from 8 HCP** (was 5): +6 on vanilla,
  contract −278, side IMPs −1,373.

## The doubler's bonus after partner's own bid (Brill gaps, 2026-11-27)

`lott_trumps` adds one for partner's takeout double of a major
(`doubler_four`). After partner had raised or bid the suit himself
(1♦ 1♠ 2♦ 2♠ 3♦), that term still entered the count and no level's count
matched: the six-card overcaller passed, where nine trumps say 3♠ (field
3♠ 10, 4♠ 6). On the defending side the bonus is now left out once
partner has named the suit (`defending_named`).

**Open:** the opening side has the same miscount (1♠ P 2♠ 3♥: opener's
six-card minimum passes instead of competing to 3♠). Fixing it there
broke `maximal-doubles.test` ("maximal doubles off: a minimum passes",
because 3♠ would then be a game try), so it is left for the opener-side
pass and Rick.

## No hedge at the three level in a major (Rick, 2026-11-28)

At unfavourable vulnerability the Law counts a trump fewer, so nine
trumps competed only to the two level. When 2M was no longer available,
the hand passed: 1♦ 1♠ 2♦ 2♠ 3♦ with AQJ974.A3.T.J632 in the Brill
dailies, where the field bid 3♠ (10 tables) or 4♠ (6). Rick ruled to
drop the hedge there: nine trumps in a major compete to 3M at
unfavourable. The hedge stays at the two and four levels and in the
minors.

**Measured on its own** (100,000 random deals, base: bottom-review
83c9b2b plus the both-majors double, `errors_diff.py`): 680 boards
change, the actor's contract errors **−229 IMPs** (halves +2 / −231,
which disagree), distance from par +195. The losses are spread over
many positions: 2♥ 2♠ P -> 3♠ −43 on 34 boards, 2♠ P P -> 3♥ −35 on 16,
2♦ 2♥ P -> 3♥ −30 on 15, and smaller rows. The random deals keep the
hedge, so the change is held out of bottom-review (reverted) until Rick
rules again on the measurement; the hedge still applies at the three level.

## The hedge in two weighted parts (Rick, 2026-11-28)

Rick, on the −229 of the three-level change above: "there are two hedges
for this - unfav vul and imps vs matchpoints. each should have some
weight." The hedge is now two parts, each weighing 1 (`hedge_weight =
unfavourable + imps` in total-tricks.bid). Unfavourable vulnerability
pulls down, and IMP scoring pulls down where matchpoints push to
compete. Before this ruling the file did not read the scoring.
- Nine trumps in a major at the three level (when two of the suit is
  gone) hedge only when both parts weigh in. Unfavourable at IMPs keeps
  the old one level lower; unfavourable at matchpoints competes to 3M.
- Elsewhere nothing changed: unfavourable alone hedges at the two and
  four levels and in the minors, at either scoring. Extending the
  weights there waits for a measurement.

**Measured.**
- IMP scoring: 30,000 of the random deals rescored as IMPs
  (`Random_IMP_21GF`, base `bottom-review` 8d9852d). **0 boards
  change.**
- Matchpoints: the 100,000 random deals as they are, which are scored
  at MP (`[Scoring "MP"]`, so the earlier −229 was already the
  matchpoint case). 678 boards change; the actor's contract errors
  −227 IMPs (halves +2 / −229, which disagree), distance from par as
  before. Double dummy charges these competitive 3M calls; whether
  matchpoint scoring would charge them the same way is not what this
  yardstick measures.
- Brill replay, the MP events (`brill_replay.py --card Brill.json`, 800
  boards): one board changes, 2026-11-06 MP-strongest b2, where 3♥
  pushed them to 3NT doubled, +17.6 MP%. The event average goes from
  50.84% to 50.86%.
- The motivating board, 1♦ 1♠ 2♦ 2♠ 3♦ with AQJ974.A3.T.J632, was the
  IMP daily of 2026-10-16 (board 2), not an MP event. Under this ruling
  it still passes there: unfavourable at IMPs is both hedges.

## Read as the raise (2026-12-06)

The Law's compete is a fallback (priority -4), so when its call is also
a constructive raise, partner reads it by the raise, whose floor (7 or 8
total points) the 5-7 HCP compete misses. The readings check
(rusty-bidding-bot docs/reviews/2026-12-06-readings-competitive.md,
family 1; Rick 2026-12-06 approved its recommendations) counted 667
such positions. A raise in competition on 5+ HCP and the Law's trumps
is normal bridge, so the readers admit the compete rather than the
compete being withheld: `lott_two`, `lott_three` and `lott_four` here
are what each level's compete shows, and these raises take them as an
alternative floor:

- advances.bid, the raise to two over RHO's double or one-level bid
  (two contexts) and over RHO's two-level bid;
- advances.bid, the raise to three over RHO's two-level bid, only for
  5-6 total points: a 7-point four-card hand raises to two, as it did;
- after-interference.bid, opener's partner's raise over their overcall,
  the two-level and the three-level copies;
- weak-two-responses.bid, 4M over their bid: 18+ or ten trumps, to play.

Because the raise outranks the compete, these hands are now bid by the
raise, the same call. Two first versions changed the bidding and were
narrowed: the raise to three took every Law hand with four trumps, so
7-point hands jumped instead of raising to two (83 boards on the
100,000); and `lott_three` took the unfavourable hedge (eight trumps
counted at matchpoints) while two of the suit was still there, where
the Law itself competes at two. `lott_three` takes the hedge only from
rank 15 (the three level); total-tricks.bid's own 3x hedge rule reads
`cheapest_rank(x) >= 11`, which holds at the two level too, and loses
there only on descriptiveness (fixed the same day: "The hedge rule's
rank" below).

Not covered: the compete read as opener's game or invitation
(rebids.bid, 4M "19+", 4x "18+" after a jump raise, the 3x try) and as
advancer's free bid over a takeout double (takeout-double.bid), about
1,100 positions on the scenarios (the games since: "Read as opener's
game" below); and Law hands above the raise's top.

Measured (rbb tuning-minlen ab445a9, one binary; base bottom-review
fe5c7ef):
- calls read as a higher rule than chose them, the Law's competes read
  by these raises: 342 scenarios 948 -> 120; all the Law's competes
  2,627 -> 1,801; 100,000 random deals 898 -> 129 by these raises,
  2,232 -> 1,463 in all.
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 2
  boards change, the acting side's contract errors -0.0 IMPs (a reading
  change only).
- Tripwire, 342 scenarios: 0 of 17,155 auctions change in the first 50
  boards a scenario (4 of 171,133 in all).
- BEN, 10,000 Pavlicek boards (21GF-GIB, meanings, the answer cache):
  no board changes (-1.172 IMPs a board, as the base). Adopted.

## The hedge rule's rank (2026-12-06)

The 3x rule for the unfavourable matchpoint hedge (eight counted trumps
in a major) read `cheapest_rank(x) >= 11`, with the comment "only when
two of the suit is gone". `cheapest_rank` is level x 5 + C0 D1 H2 S3
(`rbb bid terms`), so 2H is 12 and 2S 13: the test held at the two level
too, where the Law competes at two. Rick's ruling of 2026-11-28 (303b813,
kept by c38ce75) is about 3M once 2M is gone, so 11 was a slip; the rule
now reads 15 (the three level), as `lott_three` does. Where 2x is not
available to the Law (they are not competing) the rule jumped to 3M:
1♣ X 1♦ 1♥ P, the doubler with K642.KJ83.AQ84.6 at unfavourable bid 3♥.

Measured (rbb ab445a9, one binary; base bottom-review d0d237e):
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 7
  boards change; the acting side's contract errors (p-weighted) +2.6
  IMPs, halves +2.6 / +0.0 (the odd half's 2 boards are even); p = 1
  +9. Five of the seven are the doubler's 3♥ after partner's free 1♥,
  which now passes.
- Tripwire, 342 scenarios: 1 of 17,155 auctions changes in the first 50
  boards a scenario (4 of 171,133 in all).
- BEN, 10,000 Pavlicek boards: no board changes (-1.172 IMPs a board).
  Adopted.

**Open, since closed:** the doubler had no raise of partner's free bid
over their bid (1♣ X 1♦ 1♥ P: advances.bid's "No further bid"), so with
four trumps and a sound double he passed where 2♥ is the normal call.
Rick ruled the raise in (2026-12-07; takeout-double.notes.md, "The
doubler raises advancer's free bid"): K642.KJ83.AQ84.6 now bids 2♥.

## Read as opener's game (2026-12-06)

The leftovers of "Read as the raise": the Law's competes were still read
as opener's game or game try and as advancer's free bid over a takeout
double, 1,116 positions on the 342 scenarios (804 on the 100,000 random
deals): rebids.bid's 4M "6+, 19+" and "3+, 19+" after partner signs off
(246), 4x "18+" after a jump raise over their call (184), the try and
4M "17+" after a raise over their call (190, 13), the 3x invitation
after a signoff (114), and takeout-double.bid's free bids (225).

**Adopted: opener's game.** Those 4M/4x calls read `lott_four` as an
alternative, "or to play on ten trumps", under `lott_live(x)`: the Law's
rules' own conditions (they have bid and are still bidding, our side
has not bid game, partner has three, the double's bonus known either
way). Without that guard the reader bid what the Law does not: in
1♠ P 2♠ 3♥ the Law is silent while the double's bonus may apply (an
open question above, the opening side's miscount), and the reader took
KQJ9854.9.J.K932 to 4♠.

**Held out, with the evidence:**
- **The game tries** (the cheapest 3x after a raise over their call, and
  the 3x invitation after a signoff). Admitting the Law's three-level
  compete into the try's reading makes the try ambiguous, and partner's
  answers to it changed: 1♦ X 1N 2♠ P 3♠ P, accepted with 4♠ before,
  declined after (13 boards, -46 IMPs). The call is both the try and the
  compete in this system; separating them (a maximal double, or 2NT as
  the try in competition) is a system question for Rick.
- **The free bids over a takeout double** (four cards opposite the
  double's four). Read honestly, the doubler counts one trump fewer and
  stops competing a level lower: (1♥) X (2♥) 2♠ (P) 3♠ becomes a pass.
  On the 100,000 deals (games and free bids, without the tries) 137
  boards change: the acting side's contract errors +25.6 IMPs
  p-weighted, halves -14.2 / +39.9, which disagree (p = 1: +102, halves
  +15 / +87); the largest loss, the doubler's 3♠ for 4♠ with five
  spades (3 boards, -22). Not adopted under the adoption rule.
- With the tries as well, 174 boards change: -7.8 IMPs p-weighted
  (halves -19.0 / +11.2), p = 1 +82; BEN 21 IMPs worse.

Measured (rbb 374ba1b, one binary; base bottom-review ca69937):
- calls read as a higher rule than chose them, the Law's competes:
  342 scenarios 1,801 -> 1,358 (by rebids.bid 793 -> 350; all calls
  57,572 -> 57,126); 100,000 random deals 1,463 -> 1,202 (rebids.bid
  528 -> 267). With the free bids and the tries as well it would be
  1,801 -> 874.
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 5
  boards change, the acting side's contract errors +3.0 IMPs, halves
  +3.0 / +0.0 (the odd half's one board is even).
- Tripwire, 342 scenarios: 4 of 17,155 auctions change in the first
  50 boards a scenario (31 of 171,133 in all), penalty doubles later in
  the auction.
- BEN, 10,000 Pavlicek boards: no board changes (-1.168 IMPs a board,
  as the base). Adopted.

## The free bids read the Law's compete (2026-12-07)

The held-out variant of "Read as opener's game": advancer's free bid
over a takeout double reads the Law's compete in the suit as well
(`lott_cheapest`: four cards opposite the double's four), so the doubler
counts the free bid from four, not five. Rerun on top of the doubler's
raise of the free bid (takeout-double.notes.md, Rick 2026-12-07), whose
game rules now bid 4♠ where the variant alone had the doubler stop in
3♠ with five spades (the largest loss of 2026-12-06: 3 boards, -22).

Rick asked as well for the doubler's count to take its own length
(2026-12-07). Tried as `doubler_own_five`: the doubler with five counts
the free bid at its natural five. Not kept: on the 100,000 deals it
scored +44.9 p-weighted with halves -2.6 / +47.5, which disagree; it
reached the redouble auctions and the minors (XX 2♥ 2♠: 3♥ -> 4♥ -9 on
6 boards; 2♦ 2♥: 3♦ -> 4♦ -8 on 2). On branch `lott-free-read`
(c0bfddc).

Measured (rbb 374ba1b, one binary; base: bottom-review with the
doubler's raise):
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 128
  boards change; the acting side's contract errors (p-weighted) +41.6
  IMPs, halves +4.8 / +36.8, which agree (p = 1 +117; distance from
  par -57; the other side's contract errors -131, its doubling errors
  +140). Largest: (1♥) X (2♥) 2♠ (P) 3♠ -> pass +23 on 25 boards
  (the doubler with four spades), 1♠ 2♦ P: 3♦ -> P +8 on 10.
- Tripwire, 342 scenarios: 15 of 17,205 auctions change in the first
  50 boards a scenario, all after a free bid over a takeout double.
- BEN, 10,000 Pavlicek boards: 12 boards change, -7 IMPs (-1.169 IMPs
  a board against -1.168).
- Calls read as a higher rule than chose them, 342 scenarios: 5,660 ->
  5,645.

## Sources

- **The principle:** the Law of Total Tricks (LoTT), compete to the level
  of the total trumps. Standard practice, not yet cited to a book or
  article in these notes.
- **Rick's rulings:** the guidance from Basic_Takeout_Double 193
  (2026-09-27): compete when both sides are bidding, count the double as
  four in the other major, play for the 19 hands in 20, hedge a trick at
  unfavourable; do not pull partner's 3NT to a minor unless looking for
  slam (2026-09-27, ticket basic-takeout-double-b100).
- **BBA evidence:** BBA's 4♦ on the ticket board; the takeout double's
  shape from `probes/tools/takeout_shape.py`; BBA's power doubles from 17
  HCP (`takeout-double.notes.md`).
- **Corpus measurements:** the variant table, judged by par distance and
  by side IMPs; "still bidding" is kept although the unrestricted rule
  scores more par, because the extra cases are wrong bridge.
- **The two-level restriction** (2026-10-02): BBA's raises of a one-level
  overcall on the vanilla SAYC random set (`(1x) 1S (P)`: 2♠ 196 hands
  with three spades from about 9 HCP, pass 198 with 5-8), and the
  measurements in its section.
- **GIB's bidding tree** (2026-11-26; Rick 2026-11-25, BIDDING-MODEL 4.3): the floor and top shown, in "The floor and top are shown".
- **The diagnosis** (2026-10-02): `probes/tools/compete_diag.py` on the
  vanilla SAYC compare JSON; par_blame (`probes/tools/par_blame.py`) on
  the same; the variants in "Tried and not kept", by
  `probes/tools/errors_diff.py`.
- Brill daily problem boards, 2026-10-08..11-26 (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`, patterns F2/F3/F4): the field's calls at each position, scored at double dummy; GIB's tree at the same positions as a check (`gib_tree.py show`).
- No hedge at the three level in a major (2026-11-28): Rick's ruling; motive, the Brill dailies' regret queue (rusty-bidding-bot `docs/reviews/2026-11-28-brill-regret.md`).
- The hedge in two weighted parts (2026-11-28): Rick's ruling that day ("there are two hedges for this - unfav vul and imps vs matchpoints. each should have some weight"); measured on random deals at both scorings and by the Brill MP replay.
- The readings check, rusty-bidding-bot 8eb7d88, docs/reviews/2026-12-06-readings-competitive.md (family 1, the Law's competes read as constructive raises), and Rick's approval of its recommendations, 2026-12-06: "Read as the raise" above; measured on 100,000 random deals, the 342 scenarios and the BEN match.
- The hedge rule's rank (2026-12-06): the rank encoding from `rbb bid terms`; the intent from Rick's ruling of 2026-11-28 and the rule's own comment; measured on 100,000 random deals, the 342 scenarios and the BEN match.
- Read as opener's game (2026-12-06): the same readings check and Rick's approval (BIDDING-MODEL 3.6: the Law's competes are normal bidding, so readers admit them); measured on 100,000 random deals, the 342 scenarios and the BEN match, with the held-out variants' figures.

## The cap reads game_points (2026-12-06)

The "not clearly our hand" cap on the LoTT bids, `hcp+partner.hcp.min<=24`,
now reads `game_points-1` (the g24 follow-up the coordinator listed): the
same where game is 25 (matchpoints, IMPs not vulnerable); at IMPs
vulnerable, where game is 24, the cap falls to 23. Measured in the PR
(tuning-14-g24-literals).
- The free bids read the Law's compete (2026-12-07): the readings check of 2026-12-06; Rick's 2026-12-07 instructions (rerun the variant after the doubler's fix); measured on 100,000 random deals, the 342 scenarios and the BEN match.
