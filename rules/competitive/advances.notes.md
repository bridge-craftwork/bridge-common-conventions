# Advancing an overcall (`advances.bid`): notes

Advancer's call after partner's overcall, direct or balancing, at the
one level or the two. Cases: `advances.test`.

## Guidance

Rick has not ruled on the advance yet; the ranges are BBA's Basic-Bridge
meanings, which are the usual ones:

- **raise** 7-11 total points with three-card support;
- **new suit** 8+ with four cards at the one level, 9+ with five at the
  two level;
- **1NT** 8-11 balanced with a stopper in their suit, denying an unbid
  four-card major and three-card support for partner's major;
- **jump raise** weak: four-card support and less than 8
  (`overcalls.responses.jump_raise`);
- an overcall is not forcing, so advancer **passes** with less.

## Evidence

From `bba-cli --all-meanings`, grouped over all four opening suits:

| call | BBA's meaning |
|---|---|
| raise | "calculated bid", 7-12 total points, 3+ support |
| new suit, one level | "bidable suit", 8-21, 4+ |
| new suit, two level | "bidable suit", 9-21, 5+ |
| pass | 0-12 total points (0-16 over a one-level overcall) |

## Advancing a two-level overcall (2026-09-23)

The advance of a two-level overcall was the largest no-rule cluster in
the corpus after the first round (`(1x) 2y (P)` and `(1x) 2y (2x)`
together, about 200 boards of the Basic-Bridge subset alone). It is now
written, and it splits on **what the two-level overcall was**:

- **a simple two-level overcall** (y could not have been shown at the
  one level: 2♣ over anything, 2♦ over 1♥/1♠, 2♥ over 1♠) is 12-17 with
  five cards, so advancer can invite. The raise to three is 7-10 with
  **four**-card support, the cue bid of their suit is a limit raise or
  better (11+ with three), 2NT is 11-12 and 3NT 13+ with a stopper, and
  a new suit is 10+ with five (12+ where it has to go to the three
  level). 4M is 13+ with four-card support, so that a limit raise cues
  rather than blasting;
- **a weak jump overcall** (everything else) is a six-card suit and 4-9,
  so the raise is a further preempt: three-card support in a major or
  four in a minor, under 11 total points, and 4M with four-card support
  and 11+, there being no cue bid worth making opposite a weak hand.

The `when` on each context spells the distinction out in `is` tests
(`x is C | (x is D, y is not C) | (x is H, y is S)` is "y is a jump"),
because the language has no operator for suit rank.

Advancer only bids while RHO has left him room — his pass, his double,
or his simple raise of their own suit. Over RHO's free bid, his notrump
or his jump the corpus says advancer passes, and trying to bid there
cost 130 calls across the corpus, so those auctions get the bare
`(*)` pass rule that covers the seat and nothing else.

**The overcaller answers the cue bid.** The cue `sets ask=cue_raise(y)`
and the answer is written `when asked cue_raise(t)`, once, whatever
level the cue was made at: 13+ total points bids the game, a minimum
signs off in the suit. Without it the cue bid was passed out and the
comparison flagged 30 boards whose contract was an artificial call.

### Evidence

`bba-cli --all-meanings`, grouped by abstracted prefix:

| prefix | call | BBA's meaning | hands |
|---|---|---|---|
| (1x) 2y (P), simple | 3y | "calculated bid", 7-10 tp, 3+ | all had **four** |
| (1x) 2y (P), simple | 2x | "limit raise or better" / "strength cue bid", 9-10+ | 3+ support |
| (1x) 2y (P), simple | new suit, 2 level | "bidable suit", 9-10 tp, 5+ | |
| (1x) 2y (P), simple | new suit, 3 level | "bidable suit", 12-17 tp, 5+ | |
| (1x) 2y (P), jump | 3y | "preemptive", 4-14 tp | 2-4 support |
| (1x) 2y (P), jump | 4y | "calculated bid", 3+ support | |
| (1x) 2y (2x) | 3y | "calculated bid", 6-12 tp, 3+ | |
| (1x) 2y (*) | P | 0-12 tp | 73 of 99 simple, 206 of 264 jump |

BBA's 2NT over a weak jump overcall is artificial (a feature ask); we do
not play it, and our natural 2NT is gated to the simple overcall.

## Advancer's cue-bid raise (2026-09-23)

`(1x) 1y (P) 2x` is a limit raise or better: three-card support and 12+
total points. BBA's meaning is "limit raise or better in !y", 20 calls
in the corpus on 12-18 HCP. 2NT with a stopper is 12-15 there, which is
BBA's 14-15 widened a little to meet the 1NT advance at 11.

The cue bid carries **no `priority`**, so descriptiveness ranks it: a
five-card suit of our own is still bid first, which is what the existing
case `K8.J72.Q93.AQT87 | 1D 1H P | 2C` requires.

## Advancer over RHO's 1NT (2026-09-23)

`after (1x) 1y (1z)` binds a suit, so RHO's 1NT left advancer with no
rule at all. The raise is 9-11 with three-card support (two points more
than over a pass — 1NT may be preparing a penalty double, and BBA passes
these hands out to 16 total points) and the cue bid 12+.

## Advancing a balancing overcall (2026-09-23)

Partner reopened, so he is 8-15 rather than 8-17 and part of his values
are borrowed from us. The direct-seat block no longer carries the
`(1x) P (P) 1y (P)` spelling; there is a separate balancing block with
everything about two points dearer: the raise 9-11, 1NT 10-11, 2NT
13-15, a new suit at the one level 7+ and at the two level 11+, the cue
bid 13+. Those are BBA's own `Balancing` meanings (raise 9-11 HCP, 1NT
10-11, one-level suit 7-9, cue bid 13).

Effect on the three balancing scenarios (Balancing,
Too_Strong_for_Overcall4th, Trap_Pass_Opener): calls +5, contracts
11.7% → 12.1%, par +98 IMPs, identical auctions 8.7% → 8.1%.

## Advancer subtracts the king (Rick, 2026-11-26)

Rick: a balancing call is about three points lighter than the same call
in the direct seat ("borrowing a king"), and partner subtracts the king
when he answers it, so it is not counted twice: advancer's thresholds
after a balancing call are about three points above the direct seat's
(BIDDING-MODEL 3.8). The balancing block now reads: the raise 11-13
(direct 8-11), 1NT 11-13 (8-11), a new suit at the one level 11+ (8+)
and at the two level 12+ (9+), 2NT 14-16 (12-15), the cue bid 14+
(12+), the preemptive jump raise under 11 (under 8). The 2026-09-23
block above was BBA's (about one point up, and the one-level new suit
one point *down*, 7+).

GIB's tree after (1♣) P (P) 1♥ (P) (archived): raise 8-11, 1NT 11-13,
a new suit 11-15, 2NT 14+, the cue bid 12-16. GIB shifts its notrump
and new suits by about three, its raise and cue by about two. Ours
follows Rick's three throughout; the raise is the one to watch (a
10-count with three trumps now passes 1♥).

The balancing suit itself is still 8-15 (Rick, 2026-09-22, BBA's),
which is only two points below the direct 8-17 at the top and the same
at the floor: open question for Rick whether its floor should drop too.

## Measured effect of the whole slice (2026-09-23)

Basic-Bridge subset (`compare --min-coverage 50`, 24 scenarios, 11,656
boards) and the whole corpus, before → after the second-call work in
this module and in `after-interference.bid`:

| | subset before | subset after | corpus before | corpus after |
|---|---|---|---|---|
| calls | 85.1% (89437) | 85.1% (89481) | 74.9% (1331086) | 74.9% (1331913) |
| identical auctions | 41.3% | 41.4% | 14.9% | 14.9% |
| same contract | 53.5% | 53.6% | 27.0% | 27.2% |
| par, net IMPs | -7574 | -7431 | -244279 | -239918 |
| no rule in a live auction | 5989 | 5692 | 165221 | 156762 |

## 2NT and a five-card major (2026-11-09)

Over 1♣ (1♦) P, Rusty advanced 2NT with QT6.A8643.J9.KJ5 in a Brill
daily, and all 8 other entrants bid 1♥ with the same hand. Rick agreed
that the major comes first. The 2NT advance now denies a five-card major
when that major can be bid at the one level (`H<=4 | y is S, S<=4`).
Over a 1♠ overcall 2NT stays: a first version that denied five hearts
there too bid 2♥ instead on 3 corpus boards and cost 24 IMPs of contract
errors. No corpus board reaches the one-level case.

## Gaps and open questions

- Advancer's **continuations** after the overcaller rebids, and after
  the cue-bid answer: `when asked cue_raise(t)` is answered once and
  then the auction has no more rules.
- Advancer over RHO's free bid, notrump or jump: we pass by rule. BBA
  passes most of them too, but not all, and a responsive double is the
  proper tool (off on this card).
- The **support cue bid** (`overcalls.responses.support_cuebid`) is
  still unwritten; the cue here is always a limit raise.
- Advancing a **1NT overcall** needs nothing here: systems are on, and
  the notrump modules carry the `(1x) 1N (P)` and `(1x) P (P) 1N (P)`
  spellings of their patterns (see `overcalls.notes.md`).
- **For Rick.** Over a simple two-level overcall the raise to three now
  asks for four-card support, because every BBA hand that raised had
  four even though its stated meaning allows three. With three and 7-10
  we pass. Is that right, or should three-card support raise?
- **For Rick.** 4M by advancer is 13+ with four-card support over a
  simple overcall (so that 11-12 cues first) but 11+ over a weak jump
  (where there is no cue worth making). The split is a judgment call.

## Fallback: the defending side after they bid on (2026-09-25)

Once our E/W overcalled in boards BBA bid N/S alone, the overcaller and
advancer had no rule whenever the opening side bid again (63 of the
remaining no-rule positions in Basic_* N/S). A pass at priority -20
under `when lho.opened | rho.opened` now closes them: each of us has
described his hand once. It changes no call (the engine passed anyway)
but it hides the defending side from the no-rule count, which falls
from 95,896 to 28,594 over the corpus. **A real gap on the defending
side (a big fit worth competing on, a second suit) now shows only as a
divergence from BBA, not as a problem.** A narrower form (partner
passed last) closed about two thirds as many; say if you want that one
instead.

Advancer over our E/W's overcall of their 1NT also passes (see
nt-interference.notes.md for the raises that were tried).

## Systems on after they double our 1NT overcall (2026-09-27)

Rick: systems are on after a 1NT overcall, and by default also after a
penalty double of it (some play escapes there, as over 1NT (X)). Every
notrump context spelled `(1x) 1N (P)` now also takes `(1x) 1N (X)`,
still gated by `nt_overcalls.direct.systems_on`. Ticket
basic-takeout-double-b160: North, Q9.JT942.932.J84, transfers with 2♦
(BBA too) instead of passing 1NT doubled.

## Raising a one-level overcall: trumps and points (2026-10-02)

Over a one-level overcall (RHO passing, doubling or bidding at the one
level) the raises now count trumps the way BBA does:

- **three-card support** raises to two with 8-11 total points (was
  7-11);
- **four-card support** raises to two at any strength up to 11;
- the **weak jump** (under 8) needs five trumps, or four at favourable
  vulnerability (`weak_jump_raise(y)` in `total-tricks.bid`); it took
  four at any vulnerability.

Unchanged over a two-level bid by RHO (`(1x) 1y (2z)`): letting the weak
four-card hand raise to two there lost (−34 and −20 IMPs on the two
commonest auctions), so that block keeps 7-11 with three.

**Evidence** (vanilla SAYC random set, BBA on bare SAYC, the advancer of
a one-level major overcall, any RHO action up to 2♦): with three hearts
BBA raises to 2♥ from about 8 HCP and passes 5-7 (we raised 495 such
hands); with four it raises to 2♥ with 2-11 HCP (169 hands where we
jumped) and jumps mostly with five or at favourable. On the boards
where this was the first difference, BBA's pass beat our raise by 729
IMPs and its 2M beat our 3M by 362 (errors yardstick).

**Measured** against the two previous changes (errors yardstick, IMPs;
even / odd boards):

| set | boards | errors | contract / doubling | distance from par | side IMPs |
|---|---|---|---|---|---|
| vanilla SAYC random | 690 | +582 (+328 / +254) | +88 / +494 | −100 | +215 |
| corpus | 844 | +342 (+152 / +190) | +18 / +324 | −156 | +265 |
| 21GF random | 630 | +715 (+377 / +338) | +178 / +537 | +56 | −42 |

Most of the gain is in the doubling errors (the opponents, also us,
missing a penalty double of the light raise), but the contract errors
gain on all three sets as well, so the change is kept. Distance from
par is mixed (for Rick, below).

## The overcaller's rebid over their raise (2026-10-02)

After `(1x) 1y (2x) P (P)` the six-card rebid was written as 3{y}, a
jump: a one-level overcall always outranks their suit, so 2{y} is
there. BBA on bare SAYC rebids 2{y} with six from 10 HCP (88 hands, 66
of them where we jumped). Now 2{y}, 10+. Small and positive everywhere
(errors yardstick): vanilla +43 over 38 boards, corpus +23 over 24,
21GF +31 over 33; distance from par +7 / +2 / +1.

## Advancing from the sandwich seat (2026-10-07)

Partner came in after (1x) P (1y) (overcalls.bid, same date). I am a
passed hand and both of them have bid, so the advance is short: raise
with three at the two level, compete at three with four, preempt with
four and a weak hand (`weak_jump_raise`); otherwise pass. After the
takeout double: the longer unbid suit (a major with equal length), a
jump with four and 9-11, 1NT with both their suits stopped, else the
longer unbid suit however short; a free bid over their call with four
(a major) or five (a minor). Standard practice, not yet cited; not
probed against BBA.

## Never pass out our own artificial bid (2026-10-12)

Brill round robin 2026-10-09, board 90000102: `1S 2S X 3S X P P P`,
-1,700. South's Michaels 2♠ and North's cue 3♠ were both artificial;
after E's double both our passes came from "Defending: nothing more to
say" (priority -20), and the auction ended in our cue bid, doubled.

The guard, in the rules with one new engine term:

- `artificial_contract` (engine 0.7.0, CONTRACT.md): our side made the
  auction's last bid, the rule that explained it says `artificial`, and
  it did not answer partner's question. Answers (Lebensohl's and other
  relay completions, keycard answers) are left out: the asker may choose
  to play them, and does (418 corpus boards pass "Lebensohl: as asked"
  with clubs, 165 keycard answers in our suit are passed at the slam).
- `passes_out_artificial` (base.bid, a `define`):
  `artificial_contract, rho.last=P`: RHO has passed our artificial bid,
  so my pass leaves LHO to end the auction, or ends it. After RHO's
  double my pass is allowed (it gives partner another turn: opener's
  pass of a doubled Stayman 2♣ means something), and partner runs.
- The catch-all passes carry `when !passes_out_artificial`: this file's
  "Defending: nothing more to say", base.bid's "Game reached",
  after-interference.bid's two "nothing new to say", and two transfer
  fallbacks with the same hole: jacoby-transfers.bid's "Weak: play here"
  (responder passed his own transfer, doubled and passed back) and
  nt-interference.bid's "Nothing more to show".
- The runout (base.bid, priority -60, below every real rule): the
  cheapest bid in our best known fit (my length plus partner's shown
  minimum), never in a suit they have bid naturally.

For the Michaels case the Michaels bidder now describes instead of
passing (two-suited-overcalls.notes.md, 2026-10-12); were he to pass,
North would run to 4♥.

**Measured** (full corpus, 170,633 boards, against main; the boards
where our auction changed):

- Boards whose final contract was our artificial bid, passed by a
  catch-all: 76 → 9 (the 9 are doubled Lebensohl completions the asker
  had chosen to play: answers, left alone). The runout fires on 48
  boards, the game-force fallbacks take over on 25 more (the force of
  the cue bid now applies once the pass is gone).
- Most of it is the advancer's game-forcing cue of their preempt
  (`3x X P 4x P`), which the doubler passed out: 67 boards before, 0
  after; We_X_Opps_Preempt alone 51 boards.
- 77 boards changed. Errors yardstick +583 IMPs (halves +341 / +242),
  contract errors +450, doubling +133; distance from par +402 (+242 /
  +160); side IMPs +698. Whole set vs BBA, net errors -101,747 →
  -101,164.
- The tripwire: no change outside the guard's own positions and the
  Michaels scenarios.

## Mixed raise: the jump cuebid (2026-10-28)

Switched on by `overcalls.responses.jump_cuebid_mixed` (Rick asked for
it, 2026-10-28: "a jump cue bid of opener's suit, showing 4+ card
support for partner's overcall, and 7-9 support points"). Over a
one-level overcall, advancer's `3{x}` shows four or more trumps and
7-9 support points (`tp(y)`), ahead of the raise to two and the
preemptive raise (priority 2). The plain cue bid stays the limit raise
or better. The overcaller bids game with 16+ total points (25 opposite
9), 3NT over a minor with 16+ balanced and their suit stopped, else three
of his suit. Cases: `advances.test`, "Mixed raise".

**Where:** over RHO's pass, double or one-level bid, in the direct
seat. Not over a two-level overcall: there their suit outranks ours
(`(1♠) 2♥ (P) 3♠`), so the jump cuebid would force four of ours. Not
after a balancing overcall, whose ranges are two points higher.

**BBA plays it in competition only** (probe 2026-10-28, `rbb probe
--ns-card 21GF-SPECIALS --set "Mixed raise=1|0" --dealer W`, four
hands with four spades and 7-9 support points over 1♣–1♠):

| prefix | `Mixed raise = 1` | `Mixed raise = 0` |
|---|---|---|
| 1♣ 1♠ X | 3♣ 3♣ 3♣ (the 6-count passes) | 2♠ 2♠ 2♠ |
| 1♣ 1♠ P | P P 2♠ P | the same |

The corpus agrees: in Mixed_Raise_In_Comp BBA's advancer jump-cuebids
43 times over a double and 16 times over a one-level bid, never over a
pass. And the key does not touch 1M–3M: over `1♠ P` on 21GF-DEFAULT
(no Bergen) BBA bids the same five hands either way. So BBA's `Mixed
raise` key is this convention; convention-card mapped it to
`major_openings.jump_raise.mixed`, which made our responder play 1M–3M
as a mixed raise on the cards with it on (21GF-GIB, 21GF-SPECIALS) and
our advancer not play this. Remapped to
`overcalls.responses.jump_cuebid_mixed` (convention-card v0.22.1,
Rick, 2026-10-28). Over a pass we play it as Rick defined it; BBA there
raises or passes.

**Not vulnerable only.** In Mixed_Raise_In_Comp BBA's jump cuebid after
their double is almost all non-vulnerable (none vul 24, EW vul 14, both
4, NS vul 1); vulnerable it passes or raises. Measured on that scenario
(500 boards, vs BBA, errors):

| | errors | contract | doubling | par distance |
|---|---|---|---|---|
| old mapping (convention off) | −129 | −160 | +31 | −151 |
| remapped, any vulnerability | −217 | −156 | −61 | −98 |
| remapped, not vulnerable | **−78** | **−80** | **+2** | **−85** |

So `!vul`, over the pass too. BBA's choice between pass, raise and the
jump cuebid at equal vulnerability does not follow length or HCP (the
same 4-card 6-9 hands do all three); not modelled. Not played either:
over a 1♥ overcall and their double (spades shown), BBA cuebids 2♠ as
the raise (22 boards); the cue of the doubler's suit is a separate
treatment.

**Self A/B** (`probes/self-ab.toml`, `mixed-raise`: Mixed_Raise_In_Comp,
We_Overcall, Basic_Overcall, After_Partner_Overcalls; 500 boards each,
both sides). First version, any vulnerability: 304 boards changed,
contract errors −100, doubling +25, distance from par +61, z −1.4,
**leans loss**: three-level contracts going down vulnerable opposite a
light overcall (board 34: 3♠−2), against their game shut out (19 boards
from their 4♥ to our 3♠). Not vulnerable: 147 boards changed, contract
errors **+4**, doubling −10, distance from par +51, halves differ,
z −0.2, **neutral**.

## Advancing after their 1NT response (2026-11-26)

Partner came in after (1x) P (1N) (overcalls.notes.md, "After their
1NT response"). Over his two-level overcall: raise to three with four
trumps and 6+ total points or three and 9+ (GIB: three and 8-10), else
pass. Over his takeout double (over a major: the other major and the
minors; over a minor: the majors): the longer unbid suit at the
cheapest level up to 8 HCP, a jump with four and 9-11, the pass to
defend 1NT doubled with 9+ balanced and their suit held, else the
forced three-card answer. With RHO bidding, a free bid with four (a
major) or five (a minor) and 7+. Not written: 2NT, 3NT, the cue bid of
opener's suit (GIB has them). Standard practice, not yet cited; GIB's
tree (`gib_tree.py show 1S-P-1N-D-P`, 1C-P-1N-D-P, 1S-P-1N-2H-P).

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

- (1x) 1y (X) P and (1x) 1y (2z) P: 11, the raises' top (GIB 10- and
  11-), 1,189 and 1,714 call-boards -> 0.
- (1x) 2y (*) P: 10 (GIB 10-), 2,300 -> 310 (what is left: ours
  narrower, from a pass earlier).
- A defender's first call, when it is the catch-all "No further bid"
  (`!passed_hand, !has_bid`, not after his own double or redouble):
  20 (GIB 20- at 1N P, 2N P, 1♦ P 1N P, 1N P 2♣ P and most such
  positions). The catch-all's points open tops fell from 21,026 to
  11,066 call-boards; GIB's 16- after 1M P 1N is left (1,544 + 536),
  and so are later passes (balancing after 1♠ P 2♠ P P: GIB 8-), which
  need the balancing judgment, not a cap.
- (1x) 1y (P) P, the plain advance (2026-11-26, the top 20,000
  positions): 11, the raise's and 1NT's top (GIB 10- at 1♦ 1♠ P P);
  it read 0-23. 12+ cue-raises, bids 2NT or a suit. Measured (top 20,000): the one-level negative double (1,117 call-boards) left the top 40; the signoff's points top closed (588 -> 0), its suit lengths remain (minimum 3-card minor, GIB 4+).A

## The overcaller's second call (Brill gaps, 2026-11-27)

Rick ("go", 2026-11-27) on the second-calls-in-competition pass. Thorvald's
flagged Brill boards showed the overcaller passing by the defending side's
catch-all (`No further bid`) with more to say. Added:
- `(1x) 1y (2x) P (P)`: a second suit at the two level, five-five from 10
  HCP, five-four from 12 (1♣ 1♠ 2♣ P P with KQ953.Q9.AKJ42.8: 2♦; 1♦ 1♠ 2♦
  P P with KQJ32.AQ63.72.Q7: 2♥). GIB: 4+ in the suit, 5+ spades, 10-19
  total points.
- `(1x) 1y (X) P (1z/2z)`: after their negative double and opener's rebid,
  rebid a six-card suit from 14 HCP, jump with six and 18+ total points, a
  second four-card suit with 15+ (1♣ 1♠ X P 2♥ with KQJ932.K2.Q4.KJ7: 2♠,
  field 18 of 20; 1♣ 1♦ X P 1♥ with eight diamonds and 15: 3♦).
- The rebid of a six-card suit after partner's new suit also over their
  1NT: `(1x) 1y (1N) 2z (P)`.
- A seven-card suit short in partner's suit after partner's new suit and
  their competing: `cheapest(y)` (1♣ 1♦ 3♣ 3♥ 4♣ with nine diamonds and a
  heart void: 4♦; the field bid 5♦).
- The mixed raise (jump cue) also over RHO's 1NT, with its answers (1♣ 1♥
  1NT 3♣ from Brill was unread and passed out).
- Partner's raise and their competing now reaches the Law of Total
  Tricks (total-tricks.notes.md).

**Measured** (100,000 random deals, `Random_Pavlicek_21GF`, base
`bottom-review` a3bffe8 against this branch, `errors_diff.py`, the side
that made the first differing call): 741 boards change, the actor's
contract errors **+274 IMPs** (+0.37 a board; halves +151 / +123),
distance from par +384. Two parts lost and were changed: the raise of
partner's new suit over their 1NT (-232 on 75 boards; left out) and
the six-card rebid after their negative double from 10 HCP (-65 on 257;
now 14+, -10 on 60 over the three suits). Largest gains: the Law after
partner's raise (+289 on 461 boards), game opposite the jump advance
(+34 on 5). The opponents' doubling errors worsen (-660): they fail to
double our new competitive calls, which does not judge the call.

## The overcaller after advancer's raise (competitive round, 2026-11-28)

Rick ("start the competitive round", 2026-11-28). The Brill dailies'
regret queue (rusty-bidding-bot `docs/reviews/2026-11-28-brill-regret.md`)
ranked the defending side's catch-all pass first: 209 decisions,
+133 IMPs against the field consensus. Most of them are structural
holes. This section takes one family: the overcaller always passed
partner's raise. P (1S) 2H (P) 3H (P) with 2.KQJ652.KT5.A74 passed,
and the field bid 4H, 7 of 13. Worse, the rebid after partner's new
suit, `(1x) 1y (P) 2z (P)`, matched z = y, so over the raise to two the
overcaller bid 3y "four-card support" of its own suit with 11+ HCP.
That section now excludes z = y and z = x.

Added, standard practice (the opener's game try after a single raise;
game needs about 25 total points):
- over the raise to two (8-11), uncontested or over RHO's one-level
  suit: a major bids game with 17+ total points and tries 3y with
  15-16; advancer accepts with 10+ (priority over the generic answer to
  a try, which reads the try's support points from 12);
- over the raise to three of a simple two-level overcall (7-10, four
  trumps): game from 15;
- over the preemptive jump raise (under 8): game only with 18+.

Left out because they lost: the same calls over RHO's double (the try
cost 83 IMPs over 47 boards, 3H/4H another 62 over 22) and over RHO's
1NT (-33 over 19).

**Measured** (100,000 random deals, `Random_Pavlicek_21GF`, base
`bottom-review` 17aacbf, `errors_diff.py`, the actor's contract errors),
together with vs-preempts.bid's raised weak two: 347 boards change, the
actor's contract errors **+738 IMPs** (halves +374 / +364), distance
from par +514. This family's share is about +574. The largest gains
are P 3S P -> 4S (+151, 39 boards), P 2S P 3S -> 4S (+120, 36) and
3S -> P (+111, 85, the bug), and P 3H P -> 4H (+56, 27).

## Call-grid holes (2026-12-02)

After partner's one-level overcall, 3NT is to play: 16+ total points, balanced, their suit stopped, at most two cards in partner's suit (GIB: 15-18 HCP). After a two-level overcall, the jump in a major is 13+, five cards, forcing (GIB at 1H-2C-P-3S: 13+ HCP, forcing). Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## A defender's own long suit when they compete (rebalance step 3, 2026-12-02)

The defending side's catch-all pass (advances.bid "No further bid")
sold out with long suits. A static double-dummy scan of the defenders'
last pass before the auction ended (100k random deals, base b4dac89)
priced the rebid of the passer's own suit, partner not having raised:
seven cards gained at the two and three levels (+1.5 to +6 IMPs a
board); six gained at the two level not vulnerable or short in their
suit, and at the three level only short with 13+; five lost everywhere.
The rule (`own_suit`, `long_rebid`): seven cards at the two or three
level (vulnerable at the three level with 10+ HCP); six at the two level
not vulnerable or with a singleton or void in their suit; six at the
three level not vulnerable, short, with 13+.

Measured (acting side's contract errors, 100k random deals):
- V1, as built: **+423** (halves +225 / +198), doubling +578, par +47.
- V1b, six only when short (also at the vulnerable three level): +306;
  its losses were the vulnerable three-level rebids. V1's version was
  restored (V1c, +76 on top of the rest).
- Not built: the opening side's seven-card compete (V3): +31, halves
  differ (+71 / -40), reverted. The two-level overcaller's game over
  their raise ((1x) 2y (2x) 3y (P) 4y with 15+, BEN s2 board 6756):
  -9 on 9 boards, backed out.

## Read as the raise (2026-12-06)

The raises of partner's overcall over RHO's double or bid now also read the Law's compete on the same call (5+ HCP and the
Law's trumps), which used to be read out of them by the raise's 7 or 8
point floor (the readings check, rusty-bidding-bot
docs/reviews/2026-12-06-readings-competitive.md, family 1). Why, the
versions tried and the measurements: total-tricks.notes.md, "Read as
the raise".

## The overcaller over the forcing jump in a major (passed-force scan, 2026-12-08)

The jump to 3M over a simple two-level overcall (13+, five or more,
forcing; call grid 2026-12-02) had no answer: the overcaller passed it
(23 boards of the 100k random deals, found by scanning every pass made
over a rule that `sets forcing`, the follow-up to the fallback-stop
detector of 2026-12-08). Written as standard practice: 4M with three
or more, 3NT with their suit held, four of a six-card suit, else 4M on
a doubleton, else 3NT. Over RHO's double or raise of the opening too.
Advancer bids game over four of the overcaller's minor with two or
more. Slam tries are left to the slam modules (5NT pick-a-slam
already applies).

Adoption, together with the reverse and doubler fixes (responder-rebids,
balancing): 100k random deals 66 boards changed, the acting side's
contract errors +168.4 IMPs p-weighted (halves +139 / +29), distance
from par +171; tripwire (all scenarios, 50 boards) 5 boards changed,
all at these positions; BEN bench 8 calls changed, all passes of these
forces. The one losing pattern: 1S 2C 2S 3H P 4C (six clubs over their
raise, 4 boards, -20).

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 2 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 4 cuts that sit at no band value against partner's likely floor or any existing card field for his call (opening, response, overcall, advance minimum, 1NT range): a different valuation, for the behaviour work.

## Advancer's likely floor for the game cuts: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 1): the overcaller's game cuts on the card's advance minimum (`strength(X, hcp, adv_min)`, #176) were tried on advancer's likely floor, measured on bottom-review 3dd6463, the actor's contract errors p-weighted. Not adopted; adv_min stays. (The honest floor was not tried: advancer's is 0, a 25-point overcall for game.)

- Here (4y, 18+ total points): offset 1 +13.0 on 6 boards (halves +1.0 / +12.0), offset 2 +0.0 on 6 (halves -2.0 / +2.0, differ): no evidence either way, so it stays with the family.

## `overcalls.advance_min` has no .bbsa key (Rick, 2026-12-10)

The advancer's minimum (`overcalls.advance_min`, settings/overcalls.toml,
default 7) is left unmapped in convention-card's bbsa map: Rick knows of
no BBA key for it, so a .bbsa import leaves the default and a card sets
it in its JSON.

## bba-gap study (2026-12-11): a defender with extra values

Once they bid on, a defender whose overcall or takeout double did not
show 16+ HCP had nothing above the silence pass. Against BEN this was
the largest single leak of the four-level family (125 tables, -214 on
the contract errors; e.g. AKQ874.KJ92..KJ3 passing 1D P P X 1H P 2D).
New fallbacks at priority -6: six cards of an unbid suit, or four of
partner's natural suit, with 16+ HCP bid again, up to the four level;
not when partner doubled or made an artificial call.

## The overcaller's rebids: after 1NT, in the pass-out seat, after the balancing raise (rr-2026-12, 2026-12-14)

Thorvald's December robot round-robin (Rusty 21st of 25), board 1 and
theme C of the report: the overcaller's second call was read as
responder's.

- **Bug.** `(1C) 1S (P) 1NT (P) ?` had no rule of its own, and
  responder-rebids.bid's catch-all after partner's notrump rebid
  (`when partner.last=1N | partner.last=2N, ...`) took it: its only
  public gate against contested auctions was `!they.bid | lho.last=P`,
  and a passing LHO satisfies that. It bid an "invitational" 2NT on 5-1-3-4
  with 13 HCP. That catch-all now needs `me.opened | partner.opened`; the
  block after it already had `partner.opened`. Positions that fell
  through to it and are not ours (the advancer's own notrump calls,
  say) now fall to the defending-side fallbacks.
- **After advancer's 2NT** (12-15, balancing 14-16): game on the band,
  else pass. The first measurement lost 10 IMPs on two boards when the
  catch-all was cut off for the overcaller without these.
- **The catch-all is cut off for the overcaller only**
  (`partner.bids>me.bids` lets the advancer, who bid once to the
  overcaller's two, keep it): the first version cut off the advancer's
  3S invitation after the overcaller's 1NT rebid too (-8).
- **After advancer's 1NT** (direct 8-11, balancing 11-13, their suit
  stopped, no fit; also over their double or one-level bid): pass with a
  minimum, 2NT invitational with a stopper, 3NT or four of a six-card
  major on the game band, three of a six-card suit as the invitation,
  two of a six-card suit with 10 HCP to play. The bands are
  `strength(hcp+length_points, points)` against advancer's shown floor,
  so the balancing seat reads its higher floor with no second copy of
  the numbers. No second suit: advancer's reply to one is unwritten.
- **Pass-out seat.** After they stop at the two level with partner and
  RHO passing, the overcaller rebids his suit: six cards from 10 HCP, or
  five cards with 12 total points and two or fewer in their suit. The
  board: `P 1C 1S X P 1NT P 2H P P` with AKT97.3.KQ5.J542; the field bid
  2S at 5 of 5 tables. Not for a suit they named; hearts and spades at
  the two level, minors only with six.
- **After the balancing raise** (`(1x) P (P) 1y (P) 2y (P)`): game on
  the band (14 total points against the 11 floor), otherwise pass; no
  try, because advancer's answer would need the balancing ranges again.
  The balancing new suit shares the direct seat's rebids (raise with
  four, six-card rebid, 1NT with a held suit).
- **Not done:** the support cue bid answer and advancer's continuations
  after the overcaller's second suit; a second suit after the 1NT
  advance.

Measured on targeted deals from the 10.5M index (`rbb select`, GIB card
both sides, dealer East, `--rules-at` merge base against the branch,
`errors_diff.py`, the bidding side's contract errors, p default):

| set | boards | changed | VERDICT | halves | per changed board | per board |
|---|---|---|---|---|---|---|
| East opens, South overcalls a major, North 7-12 | 2,000 | 9 | +7.1 IMPs | +5.1 / +2.0, agree | +0.79 | +0.004 |
| 1H (1S) 2H P P with a five-card spade overcall | 1,000 | 3 | +2.8 IMPs | +0.0 / +2.8, differ | +0.94 | +0.003 |

At p = 1 ("taken as doubled") the same boards read +20 and -1. The
first version of this change (five-card pass-out rebid with a doubleton in
their suit, the catch-all cut off for every notrump partner) read -9.8
(halves differ) and +7.5 on the two sets; the pass-out rebid with a
doubleton lost, so the five-card rebid now needs a singleton or void, and
the two fixes above came from reading that run. The sequences are rare:
nine changed boards in 2,000 is a small sample, so read the sign, not
the size.

## The balancing seat over their call, and a balancing two-level overcall (rr-2026-12 leftovers, 2026-12-14)

Thorvald's round robin, board 5 (East, 13 HCP, KQJ2.A72.6542.QJ).

- **`1D P P 1H X` and `1D P P 1H 1S`**: no rule raised a reopening with
  12+, so the Law's compete (total-tricks.bid) bid 2H, announced "0-11".
  Now `after (1x) P (P) 1y (X) | (1x) P (P) 1y (1z)`: 2y shows 12-13 with
  three trumps (the uncontested balancing raise is 11-13; the weak raise
  there keeps its 11), only where the Law would not compete higher
  (`lott_trumps(y)<=8`): the first version took the Law's 3H and 4H
  hands too and lost. The call is the Law's 2H already, so this changes
  what partner reads, not the bidding. **The cue bid of their suit from
  14 was tried and dropped:** with the raise it lost -167 and -69 IMPs
  (X / 1S, 70 changed boards each, halves agree), without it the raise
  alone is -13 / -3 on 5 boards. No floor or range moved.
- **`1S P P 2H P`**: the catch-all pass ("Not enough to advance", read
  0-10) was all there was. Now, for a simple two-level balancing overcall
  (over a pass or a double): 4M on the game band, 3M on the invite band,
  3m with either in a minor, 3NT balanced with their suit stopped; bands
  by `strength(hcp+length_points, points)`, against the overcall's shown
  10-15. The overcaller accepts the invitation with the game band.
  No cue bid (the raise to three or four says the same) and no 2NT
  invitation (its answer is unwritten).
- Not done: the direct seat's 12+ raise over their double (the
  redouble/cue question), the overcaller's rebid after the balancing
  raise over their double.

Measured (pack branch `competitive-gaps` against its merge base
ced4226, GIB card both sides, 2,000-deal pools from `rbb select`
on the 10.5M index, dealer set to North; the bidding side's contract
errors, `errors_diff.py`, p default):

| item | pool | changed | VERDICT | halves | per changed | per board |
|---|---|---|---|---|---|---|
| `1S P P 2H P`: N 5+ spades 12-16, S 0-5, W 5+ hearts 8-14, E 3+ hearts 10-15 | 2,000 | 130 | +315.8 IMPs (p=1 +279) | +176.1 / +139.7, agree | +2.43 | +0.158 |
| the same, N 12-14 with at most 3 hearts, E 11-14 | 2,000 | 116 | +268.9 (p=1 +230) | +137.9 / +131.0, agree | +2.32 | +0.134 |

(first differing calls: 3H +217 on 112 boards and 4H +98 on 18 in the first pool; 3H +247 on 110 and 4H +22 on 6 in the second). The `1D P P 1H X` auctions do not
arise in Rusty against Rusty (0 of 20,000 random deals; the opener
never doubles or overcalls 1S there), so the raise was measured with a
forced prefix (`bid-pbn --auction-prefix`, DD score IMPs for East's
side, no errors model): see above.

Sources: standard practice for the balancing seat (the advancer
discounts the borrowed king, `after (1x) P (P) 1y (P)` above), not yet
cited; the real hands are in advances.test.

## Advancer's 2NT invitation is answered (Rick 2026-12-20)

Brill daily board 2 (1H 2D P 2NT P, overcaller 13 HCP, ♠KQ96 ♥- ♦AKJT873
♣T5) passed: advancer's 2NT (11-12, balanced, a heart stopper) read
correctly but set no ask, so the only candidates were generic fallbacks
and the defender's "No further bid" pass outranked them. Rick's ruling:
accepting an invitation is one general mechanism, not a rule per
sequence. The mechanism already existed: an invitation `sets
ask=nt_invite` (or `ask=invite(x)`) and the answer rules read it
(`one-nt.bid` "when asked nt_invite", `rebids.bid` "Answering an
invitation"). The 2NT after an overcall was the one competitive invite
that did not set it; it does now. No new answer rule: 3NT with the game
band, pass below it, a major fit by the shared rules. The invitations
after an overcall raise (3y try) already set `ask=invite(y)`.

The notrump stopper rule (the same ruling, `game-force.bid`
`gp_stopped`): when the opponents have bid a suit, the first notrump
bidder on our side holds a stopper in that suit only; raising partner's
notrump asks for none; suits nobody bid need none. Where the opponents
have bid nothing the old condition (every suit we have not bid is
stopped) stays: it is what the 2026-12-17 placement tests encode
(see the open question in game-force.notes.md).

## Preemptive-raise texts (2026-12-24)

"under 8 points" / "under 11 points" were read by the opponents' meaning parser
as exactly 8 / 11 (a contradiction with our reading, 41 times in the 2026-12-24
KK-vs-2/1 match); they say "fewer than N total points" now, as the conditions
(hcp plus length points) do. The conditions are unchanged.

## Sources

- **The ranges:** BBA's Basic-Bridge meanings, which are the usual ones,
  from `bba-cli --all-meanings` ("Evidence"). Rick has not ruled on the
  advance; the usual ranges are standard practice, not yet cited to a
  book or article.
- **Rick's rulings:** a five-card major the one level allows is bid
  before 2NT (2026-11-09, from the Brill field PBNs: 8 of 8 entrants
  bid 1♥);
  systems on after a 1NT overcall, and by default
  after a penalty double of it (2026-09-27, ticket
  basic-takeout-double-b160).
- **BBA evidence:** BBA's advances of two-level and balancing overcalls
  and its cue-bid raise (2026-09-23 sections). No `probes/*.toml` spec
  yet.
- **Corpus measurements:** the whole slice (2026-09-23) and the
  defending-side fallback (2026-09-25).
- **Brill round robin 2026-10-09, board 90000102**
  (`probes/brill-90000102.pbn`): the guard against passing out our own
  artificial bid (2026-10-12).
- **Where we differ from BBA's stated meanings:** the raise of a
  two-level overcall asks for four trumps, as every BBA hand that raised
  had, although its meaning allows three (for Rick).
- **Raising a one-level overcall** (2026-10-02): BBA's raises on the
  vanilla SAYC random set (95,558 deals, bare SAYC) and the measurements
  in that section; the Law of Total Tricks (Cohen, *To Bid or Not to
  Bid*, 1992) hedged a trump for a weak hand, which is BBA's practice,
  not the book's.
- **Mixed raise** (2026-10-28): Rick's definition (above); the BBA probe
  and corpus count in that section. The usual statements of the
  convention (Bridge World Standard and others) are not yet cited; the
  convention-card summary (`spec/conventions/competitive_bidding/mixed_raise.toml`)
  matches.
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- Advancing after (1x) P (1N) (2026-11-26): standard practice, not yet cited; GIB's tree for the ranges.
- Brill daily problem boards, 2026-10-08..11-26 (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`, patterns F2/F3/F4): the field's calls at each position, scored at double dummy; GIB's tree at the same positions as a check (`gib_tree.py show`).
- The overcaller after advancer's raise (2026-11-28): standard practice (the opener's game try after a single raise, 25 total points for game), not yet cited; motive, the Brill dailies' regret queue (rusty-bidding-bot `docs/reviews/2026-11-28-brill-regret.md`, `advances.bid` "No further bid" row); judged on 100,000 random deals.
- Rebalance step 3 (2026-12-02/03, pack branch `rebal-compete`): static double-dummy scans of the 100k random-deal base (`bcc-worktrees/rebal-compete-runs/tools/`), measured on 100k random deals by `errors_diff.py` against `rebal-games-runs/b4dac89.json`; the BEN match ck2/s1p1/s2 (`.rbb-cache/match/` in rusty-bidding-bot).
- The readings check, rusty-bidding-bot 8eb7d88, docs/reviews/2026-12-06-readings-competitive.md (family 1), and Rick's approval of its recommendations, 2026-12-06: "Read as the raise" above (total-tricks.notes.md).
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
- bba-gap study, 2026-12-11 (rusty-bidding-bot main 97b59ed; per-board data in bcc-worktrees/bba-gap/boards.csv): the first differing call against BBA on the corpus, the 100k random deals and the BEN triangle, judged on the acting side's p-weighted contract errors.
- The overcaller's rebids (2026-12-14): standard practice (25 total
  points for game, 23 to invite, the second call of the overcaller after
  advancer's limited response), not yet cited to a book or article;
  motive and boards: Thorvald's December round-robin, rusty-bidding-bot
  `.rbb-cache/rr-2026-12/report.md` section 6 item 4 and worst25.md
  (boards 1 and 4); the field's calls at board 1 (2S at 5 of 5 tables in
  the pass-out seat).
- Advancer's 2NT answered, the stopper rule (2026-12-20): Rick 2026-12-20 ruling (Brill daily, board 2); the answer family is one-nt.bid and rebids.bid, unchanged.

## Ranges after a one-level overcall (Rick 2027-01-01, competition corpus board 58)

Rick: "overcaller and advancer need to show their ranges here." Board 58
(E deals, all vulnerable; N AKJ982..T95.KJ74, S 765.AKJ85.A4.AT8): 1D 1H
P 1S, and South, 16 HCP and three spades, passed: the new suit read "8+,
four spades" with no top, and every raise wanted four cards.

**Advancer's new suit (direct seat)** is 8-12 total points at the one
level, 9-12 at the two level, not forcing (`new_suit_max`,
`new_suit_hcp_max`). A hand of up to 12 HCP whose length points take it
above 12 still bids its suit (else a 12-HCP five-card club hand with
J72 in partner's hearts would cue-bid a limit raise; the
`K8.J72.Q93.AQT87` test). Not forcing because stronger hands have other
calls (cue bid with three-card support and 12+, the notrump bids) and
because the overcaller invites and bids game himself now.
With 13+ and no fit the hand still bids its suit, at a lower priority: a
lower rule does not widen the reading, so partner reads it as 8-12. I
could not make the cue bid carry that hand (Rick asked for cue first):
partner answers the cue as a raise with three-card support, and one call
cannot mean both. Question for Rick: write the cue as "limit raise or
better, or strong without a fit" with an answer that asks, or keep it as
it is?

**The overcaller's rebid** (direct seat only; the balancing seat keeps
its rules, its advancer shows 11+). Against the new suit's floor, 8 (9
at the two level), the bands are the general ones: game 17+ (IMPs not
vulnerable), invitation 15-16.
- three or more of advancer's major: 2z minimum, 3z invitational
  (`ask=invite`, answered by the generic answer to a try), 4z game;
- no fit: 2NT invitational and 3NT game with their suit held, six-card
  suit rebid at the two level, three invitational, four in a major for
  game; 1NT 11-14 as before (now with at most two of his suit);
- after the two-level new suit: 4z and 3z with three, 3NT with their
  suit held; the four-card raise of a minor as before.
Not written: the overcaller's cue bid (maximum, no fit) and advancer's
answers to it, and advancer's continuations after the overcaller's
2NT/3z beyond the generic answers. Not changed: the strong overcall
(17+, double first, then the suit) already exists in
`takeout-double.bid` (1D X P 1S P 2H reads "18+ total points and a
five-card heart suit"); it was tested, see its notes.

Results: board 58 now passes 1NT in the overcall (`overcalls.notes.md`);
with the 1H overcall forced, South bids 4S over 1S (test).

### Sources (addendum, 2027-01-01)

- Rick 2027-01-01: ranges after a one-level overcall. The bands are the
  pack's `strength` bands (PRIMITIVES 2.1). The new suit's 8-12 and the
  rebids are standard practice, not yet cited to a book chapter or page.
