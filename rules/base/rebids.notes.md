# rebids (`rebids.bid`): notes

Opener's rebid after a one-level suit opening and an uncontested response
(Standard American, BBA's Basic-Bridge card). Cases: `rebids.test`.

## Guidance (Rick, 2026-09-22)

- **1NT rebid: 12-14 HCP**, balanced.
- **Jump rebid of opener's suit, or jump raise of responder's suit: 16-18
  total points.**
- **Reverse: 17+ total points, first suit longer than the second.**
- **Jump in a new suit: 19+ total points** (game forcing).

## How the rest was set

BBA's meanings for opener's second call (bba-cli --all-meanings over the
Basic_* deals), with the hands that made them:

| Sequence | BBA |
|---|---|
| New suit at the one level | 11-16 total, 4+ |
| New suit at the two level, lower | 11-17, 4+ |
| Rebid own suit | 11-14/15, 6+ |
| Raise responder's suit | 11-15, 4+ |
| 2NT | 18-19 balanced |
| After 1M-2M: pass / 3M / 4M | 11-14 / 14-17 / 13-20 (median 17) |
| After 1M-3M: pass / 4M | 10-13 / 12-17 |
| After a 2/1: rebid the major | 10-14, 5+ (the default) |

Measures: notrump rebids in HCP, suit rebids in suit points (HCP + ½ per
card beyond four), raises in support points tp(y). Once responder has
raised opener's major, opener holds the long trumps and counts HCP plus
length, not support points (Rick, 2026-11-25; "The long hand counts its
own points" below). Bands: pass up to 15, invite 16-17, game 18+ (GIB);
after a limit raise accept at 15+. Until then opener counted support
points too (BBA bids game over 2M with 16-18 and a singleton, and passes
14-15 with doubletons): pass up to 16, invite 17-18, game 19+.

Other choices, from BBA: a new suit before rebidding a six-card suit
(6-4 shows the four; Rick, 2026-11-09, over a 1NT response: show four
more cards rather than one more, and the new suit's range, 12-18, is
wider than the rebid's 12-15; `rebids.test` holds two cases); four spades bid 1♠ before 1NT, but four-card support
for responder's major raises first; 1NT includes 5-4-2-2; after 1♣-1♦ a
balanced hand rebids 1NT even with one four-card major, and 1♥ with both;
a minimum with no suit to rebid and no lower suit (5-4 with a singleton)
rebids 1NT; after a 2/1 a 5-3-3-2 minimum rebids its major.

## Evidence

Basic_* opener's rebids (1,881 positions): 80.1% agree with BBA (almost
none bid before). Basic_Openers_Rebid: calls 75.7% → 91.2%, identical
auctions 8.6% → 43.4%. Whole corpus: calls agreeing 68.5% → 69.9%, same
contract 14.9% → 20.8%.

## Accepted differences from BBA

- **1NT with 15-16 and a 5-4-2-2** (BBA's range reaches 16): Rick's 12-14.
- **A jump in a new suit with 16-17** (BBA 17-20): Rick's 19+.
- Invitation boundaries over a simple raise (`KQ654.KQ85.A2.J8`: BBA passes,
  we invite with 17 support points).
- 1D-1S with four clubs, balanced: BBA mixes 1NT and 2C.


## Hands with no rebid at all (2026-09-22)

The Problems tab grew a kind of its own, `passed a forcing auction`: a
pass where our own rules said the auction was forcing. The engine will
not *choose* such a pass, but when no rule matches it falls back to one
and the auction dies. Over the nine Basic_* scenarios there were 32, and
every one was opener with no rebid to make:

| hole | what fires now |
|---|---|
| 18-21 with six of a minor (a jump rebid is 16-18) | **3NT**, which is what BBA bids: "calculated bid, 18 to 21 total points, 6+ clubs" |
| 19+ with six of a major | **game in the major** |
| 16-18 with 5-4 and too weak to reverse (a reverse is 17+) | **rebid the five-card suit** at the two level, priority -2 |
| 19+ support for responder's *minor* (the jump raise stopped at 18) | the jump raise, with no upper bound: there is no four-level game in a minor |
| 21 with 4-4-1-4 opening 1♣ | the jump shift, which no longer asks for a fifth club |
| 16-18 after a two-over-one with a five-card major | rebid the major, priority -2 |
| balanced 20-21 after a one-level response | the 2NT rebid, now 18-21: BBA's own 2NT hands run to 21 |

Basic_* now has **no** broken forces at all (32 → 0), with call agreement
unchanged (83.1%) and the contracts a shade closer to par (net -4,145 →
-4,059 IMPs). The whole corpus still has 1,803, all in scenarios on other
cards.

## Gaps (not built yet)

- **Inverted minors** (the 2/1 cards): 1m-3m is weak there, but we read it
  as a limit raise, so opener bids 3NT over it.
- **A passed hand's new suit is not forcing**: BBA's opener may pass it.
- Slam tries by opener (4NT over a limit raise, cuebids).
- Rebids after 2♣ strong openings, preempts and interference.

## Opener's third call (2026-09-23)

The auctions were dying in the middle: on the Basic-Bridge cards
(11,656 boards) there were 5,989 "no rule in a live auction" points, and
**925 of them were in uncontested auctions — every one of them opener**,
with nothing to say at his third call. The clusters were all the same
shape: responder had made a limited second call (a preference, a weak
rebid of his own suit, a raise of opener's second suit, 1NT), and no
rule covered what opener does about it. Listing them as `after` patterns
would have taken a dozen eight-call contexts.

**Responder's weak second calls now set `ask=signoff`** (in
responder-rebids.bid), and opener answers once, against the ask:

```
when asked signoff
  P    priority -5                       # the default: partner is limited
  2x   six or more {x}, minimum          # a better spot, when partner has not supported
  3x   six or more {x}, 16-18            # one more try; sets ask=invite(x)
  3x   raise with 16-18 opposite five
  2y   preference with three, opposite partner's five
  4M   game with 19+
```

This is the §10 pattern: a call that says "play here" is a question with
one answer, and the answer is written once whatever the auction was. It
closed about 600 of the 925 by itself, and the same rules serve
responder when opener signs off (opener's own weak third calls set the
ask in turn, which closed the round after them).

**Invitations in a minor had no answer anywhere.** `ask=invite(M)` is
answered in jacoby-transfers.bid, and because that context is pure state
it was already answering our suit auctions' major invitations. A minor
invitation (1♦-1♥-2♦-3♦) was answered by nobody, so opener passed a live
auction. `when asked invite(m)` now accepts with 3NT (14+ and a shape
for it) or 5 of the minor (18+), and otherwise declines.

**Two bugs found on the way:**

- `after 1m (P) 1y (P) | 1m (P) 1N (P) | 1m (P) 2y (P)` with
  `when y is not m`: after the 1NT alternative `y` is unbound, so the
  condition can never be decided and the rule never fired. A hand with
  19+ and six of a major had no rebid over a 1NT response. The 1NT
  alternatives now have contexts of their own, without the `when`.
- A minimum with a five-card minor and no reverse was rebidding the
  minor ahead of 1NT (the 1NT fallback was priority -3, the minor rebid
  -2). BBA rebids 1NT on those (1♣-1♠ with 1-4-3-5 and 13), and so do
  most players: the minor rebid is now -4. Worth +66 calls on its own.
  The 1NT fallback was tightened to 12-14 at the same time, to keep
  Rick's ruling that the 1NT rebid is 12-14: a 15-16 with 5-4-2-2 still
  rebids the minor. (Leaving it at 15 agreed with BBA 28 calls more
  often; the ruling won.)

Also new: **the fourth suit at the one level** (1♣-1♦-1♥-1♠, natural on
this card) had no third call for opener at all — he raises with four
(jump with 16-18, game with 19+), rebids 1NT or 2NT by strength, or
repeats a six-card suit.

### Evidence

BBA's own meanings for the 64 `1♦-1♥-1♠-1NT` positions in Basic_*:
**56 passes** (12-15 HCP), five 3♦ (6+ diamonds, 14-17), one 5♦ (seven),
one 5♣, one 2NT (17). So passing is the rule and a jump in the long suit
the exception, which is what the block above does — except that we make
the jump at 16-18 and BBA from 14. After responder's preference (51
positions) BBA passes 18 times with 11-15, raises responder's major to
three with 13-14, and bids game with a six-card major and 13-17.

### Numbers (Basic-Bridge cards, 24 scenarios, 11,656 boards)

| | before | after |
|---|---|---|
| calls agreeing | 89,437 (85.1%) | 89,506 (85.1%) |
| identical auctions | 41.3% | 41.4% |
| same contract | 53.5% | **54.3%** |
| par, net IMPs vs BBA | -7,574 | **-6,969** |
| no rule in a live auction | 5,989 | **5,238** |
| uncontested no-rule points | 925 | **10** |
| trump fit under 7 cards | 176 | 119 |

Whole corpus (342 scenarios, 170,161 boards), with responder-rebids.bid:
calls 1,331,086 (74.9%) → 1,332,454 (75.0%); identical auctions 14.9% →
15.0%; same contract 27.0% → **27.7%**; no rule 165,221 → **156,108**;
short fits 3,617 → 2,786; par -244,279 → **-232,422** IMPs. Two counts
went the wrong way, both small and both outside these auctions:
"passed a forcing auction" 1,809 → 1,836 and "contradicts earlier calls"
20 → 28, on cards the comparison does not cover.

### Accepted differences from BBA

- **The one-more-try jump is 16-18, BBA's is 14+.** After
  1♦-1♥-1♠-1NT with six diamonds and 14-15 BBA bids 3♦; we bid 2♦ when
  partner has not shown support, and pass otherwise. Rick's ladder puts
  a jump rebid at 16-18 and this is the same call one round later.
- **Game opposite a signoff needs 19.** BBA bids 4♥ with a six-card
  major and 13-17 opposite a weak preference; we pass or try.

### Tried and rejected

- Lowering the bands after a simple raise (pass ≤15, invite 16-17, game
  18+, against the present ≤16 / 17-18 / 19+): -41 calls, contracts
  54.2% → 54.0%, par +43 IMPs. Not worth it; the present bands stay.

### Open questions

- ~~`when asked invite(M)` lives in jacoby-transfers.bid~~: moved here
  2026-09-30 ("The major invitation without transfers").
- Opener's 2NT at the third call: BBA bids it with 17 and 4-4-1-4 after
  1♦-1♥-1♠-1NT. We have no rule for it (a 17-count that has already
  shown two suits). Is 2NT right, or is pass?

## Opener's rebid once they come in (2026-09-23)

Everything above is written as `after 1x (P) 1y (P)` and its relatives,
so none of it fired once the opponents acted: **opener had no second
call in any contested auction**. On the Basic-Bridge cards that was 911
dead boards, and across the corpus about 46,000 — the largest cluster
of dead auctions left anywhere. It was also the largest source of
`passed a forcing auction`: 1,438 of the 1,838 were opener with no
answer to partner's forcing free bid at the two level.

### The shape of the solution

Opener's problem after interference is the same problem as before it.
What he does with his own hand — raise partner, rebid his suit, bid the
game — does not depend on what they bid, so the new blocks are written
with `(*)` for the opponents' calls and with **relative calls**
(`cheapest(x)`, `jump(x)`, `4{z}`) so the level looks after itself.
Seven contexts replace what would otherwise have been a few dozen
eight-call patterns, one per (their call × partner's call × level):

| block | when | what opener does |
|---|---|---|
| `1x (*) 1z (*)` | partner's one-level free bid | raise, rebid, second suit, notrump |
| `1x (*) 2z (*)`, `3z`, `4z` | partner's two-level-or-higher free bid | raise, rebid, pass a minimum |
| `1x (*) 2x (*)` / `3x (*)` | partner raised | the uncontested ladder |
| `1x (*) 1N (*)` | partner bid notrump | pass, rebid, jump |
| `1x (X) XX (*)` | partner redoubled | rebid or leave it to him |
| `1x (*) P (*)` | partner passed, they keep bidding | a six-card suit, else pass |
| `1x (1y) P (P)` … | they bought it, partner passed | reopen: double, second suit, 2NT |

Two things do depend on their call, and neither needed a pattern
variable for it:

- **Never bid a suit they have shown.** `maybe lho.S<=4, maybe rho.S<=4`
  reads "neither of them has shown five spades". It is false after a
  spade overcall (the overcall showed 5+) and true after a takeout
  double (which showed 3+), so one rule is right over a double, an
  overcall, a cue bid or a jump alike. Knowledge does the work a `y is
  not S` guard would have done, and it does it in a `(*)` context where
  there is no `y` to name.
- **Never compete against a strong notrump.** `maybe lho.hcp<=14, maybe
  rho.hcp<=14` is "they have not shown the balance of the pack". Without
  it, opener kept rebidding his six-card suit over a 1NT overcall and
  its Stayman, and that alone cost 157 calls in the five
  `We_Overcall_NT_*` scenarios.

The only place a pattern still names their suit is **notrump**, which
needs `stop(y)`; those rules sit in small blocks of their own, with a
copy for the takeout double where there is no suit to stop.

Rick's ladder is unchanged, because partner's free bid is worth about
what an uncontested response is worth: 1NT 12-14, a jump rebid or jump
raise 16-18, a reverse 17+ with the first suit longer, a jump in a new
suit 19+, and over a raise pass to 16 support points, invite with 17-18,
game with 19.

Every minimum rebid sets `ask=signoff` and every one-more-try sets
`ask=invite(suit)`, so the state blocks written in the last wave answer
them without a single new pattern.

### Evidence (bba-cli --all-meanings, Basic-Bridge scenarios)

Twenty-two scenarios were re-bid with meanings; the positions are thin
one auction at a time, so the rules follow the shape rather than the
exact boundaries.

| position | BBA |
|---|---|
| `1x (1y) 1z (P)` | **39 calls, no pass**: raise partner's four 12-14, 1NT 12-14 with a stopper, rebid six 12-15, 2NT 18-19, jump raise 14+ |
| `1x (X) 1y (P)` | **49 calls, no pass**: a new suit at the one level 11-15, 1NT 12-16, jump rebid 15-17, raise partner's four 12-14 |
| `1x (1y) 2z (P)` | pass 8, rebid six 10-15, raise partner's five 14, game 18-20 |
| `1x (1y) 2x (P)` | pass 23 (12-15), invite 6 (12-17), game 5 (14-17) |
| `1x (2y) 2x (P)` | pass 22, game 11 (14-18), invite 6 (15-17) |
| `1x (X) 2x (P)` | pass 32, game 3 (17-19) |
| `1x (1y) P (P)` | **reopen**: double 11 (a singleton or doubleton in their suit), a five-card suit 11, rebid six 8, pass only 6 |
| `1x (2y) P (P)` | rebid six 13, a five-card suit 10, reopening double 10, pass 19 |
| `1x (X) P (2y)` | pass 48, rebid six 18, jump with six 16-17 |
| `1x (X) XX (1y/2y)` | rebids and second suits; **never a penalty double** on these cards |
| `1x (X) P (P)` | pass, 8 of 8 |

So: opener always answers a one-level free bid, may pass a two-level
one, passes most of what partner's pass leaves him, and reopens more
often than he passes when they have bought it cheaply.

### Numbers

Basic-Bridge cards (24 scenarios, 11,656 boards), before → after, with
`responder-rebids.bid`:

| | before | after |
|---|---|---|
| calls agreeing | 89,583 (85.2%) | **89,841 (85.4%)** |
| identical auctions | 41.1% | **41.5%** |
| same final contract | 54.6% | **56.2%** |
| par, net IMPs vs BBA | -5,806 | **-4,971** |
| no rule in a live auction | 4,941 | **3,863** |
| passed a forcing auction | 1 | 5 |
| trump fit under 7 cards | 127 | 128 |
| contradicts earlier calls | 0 | 1 |

Whole corpus (342 scenarios, 170,161 boards):

| | before | after |
|---|---|---|
| calls agreeing | 1,334,882 (75.1%) | **1,340,690 (75.4%)** |
| identical auctions | 15.0% | **15.4%** |
| same final contract | 28.8% | **30.1%** |
| par, net IMPs vs BBA | -213,199 | **-200,197** |
| no rule in a live auction | 147,686 | **112,025** |
| passed a forcing auction | 1,838 | **102** |
| trump fit under 7 cards | 3,143 | **2,949** |
| contradicts earlier calls | 28 | 43 |

The two tables above are measured against the tree these files were
written from (78cb267). Re-measured on top of the notrump-under-
interference work that landed while they were being written (dbe10ec),
the same six files give the same picture: subset calls 89,635 (85.3%) →
89,892 (85.5%), same contract 54.6% → 56.2%, no rule 4,890 → 3,825;
corpus calls 1,336,873 (75.2%) → 1,342,617 (75.5%), identical auctions
15.1% → 15.5%, same contract 28.9% → 30.2%, par -214,172 → -201,138
IMPs, no rule 143,210 → 108,381, passed a forcing auction 1,838 → 102,
short fits 3,239 → 3,020.

258 scenarios moved, +5,808 calls and +2,152 contracts in all. Biggest
movers: Competitive_Doubles +303 calls, Trap_Pass +254,
Snapdragon_Double +176, Trap_Pass_Maybe +157, Double_Showing_2_Suits
+149, Robot_Free_Bid +136, Opps_Takeout_X +131, WB5_Collante +125.

Every contested opener-rebid cluster on the subset went to zero: the
seven the competitive notes listed (68, 65, 60, 55, 51, 50, 48 boards)
and thirteen more, 911 points in all. Corpus-wide the `1x (…)` clusters
of 200 boards or more fell from 46,309 to 7,100, and what is left there
is `1x (1N)` (5,584, their 1NT overcall — not written anywhere) and
`1x (P)` (782, responder with no call at all).

No divergence point in these contexts appears in the twenty most
expensive by IMPs, on the subset or corpus-wide.

### Accepted differences from BBA

- **Opener invites over a contested raise where BBA passes.** The ladder
  is the uncontested one (pass to 16 support points, invite 17-18), and
  partner's contested raise shows a point or two less than an
  uncontested one, so we invite on a handful of hands BBA passes: +11
  new disagreements at `1x (2y) 2x (P)` and `1x (X) 2x (P)`. In exchange
  the same two auctions lost 14 where BBA bid game and we had no rule.
  Keeping one ladder is worth more than the eleven calls.
- **We pass a two-level notrump rebid that BBA also passes, but we rank
  it differently.** Over partner's two-level free bid a 12-15 balanced
  hand with a stopper is ranked *below* the pass (priority -5), so the
  2NT rebid only appears when our own rules have made the auction
  forcing. That is what BBA does in practice and it is worth 8 calls.
- **Opener never doubles them for penalty after partner's redouble.**
  BBA does not either on these cards, and the redoubler is better placed
  to judge; opener passes and leaves it to him (`responder-rebids.bid`
  then doubles with four of their suit).
- **A 15-17 balanced hand with no fit, no six-card suit and no reverse
  rebids 2NT** (priority -4, so only when nothing else fits). Under
  Rick's 12-14 ruling 1NT would be a lie. On a card whose 1NT opening is
  15-17 the hand never arises; it appears in the strong-club scenarios,
  where it was 279 of the corpus's broken forces.

### Tried and rejected

- **New suits by opener when they have bid again.** The second-suit
  rules were first written in the `1x (*) 1z (*)` context, where they
  also fired after `1x (1y) 1z (2y)` and produced three-level bids BBA
  passes. They now live in the trailing-`(P)` context only: opener shows
  a second suit when partner's free bid is still unanswered, and
  competes with a fit or a big hand when they have bid again.

### Gaps and open questions

- **Their 1NT overcall** was the largest single hole left after this
  work (5,584 boards: `after 1x (1y)` binds a suit, so nothing fired
  after `1x (1N)`). It was closed independently by
  `competitive/their-1nt-overcall.bid` (dbe10ec) while these blocks were
  being written, which is why the merged corpus numbers above are better
  than either change on its own.
- **For Rick.** Opener's reopening double (`1x (2y) P (P) X`) is written
  as 12+ with a doubleton or shorter in their suit and three cards in
  each other suit, or 16+ with any shape. BBA reopens with 12-17 and
  0-2 in their suit. Is the three-card requirement in every other suit
  right for an opening bidder, or should a long suit of his own reopen
  with the double as well?
- **For Rick.** Over partner's two-level free bid opener raises with
  three cards when partner has promised five (`1x (1y) 2z (P) 3z`). BBA
  does the same with 14, but on the cards where the free bid shows only
  8 total points this gets high quickly. Is three-card support enough at
  the three level?
- Opener's third call in a contested auction is answered only through
  `ask=signoff` and `ask=invite`. The calls that set neither — the
  reopening double, the second suit at the one level — are answered by
  the new blocks in `responder-rebids.bid`, but only for the patterns
  that occur often; the long tail is still open.
- `contradicts earlier calls` went 28 → 43 corpus-wide. About eleven of
  the new ones are in these contexts: `when asked signoff`'s "raise with
  the fit" fires for a player who has already denied the length. The
  rule needs a `maybe` on its own shown length, which is
  `rebids.bid`'s to fix in the next pass.

## Opener's jump to 4M (Rick, 2026-09-23)

With six or more of the major and 19-21, opener jumps to game after a new
suit (1♥-1♠-4♥) or 1NT. The 19 counts a full point for each card beyond
four, as the opening does (`hcp+length_points`), not the half point of
`suit_points`: BBA's jumps in Basic_* are 13-17 HCP with six or seven
hearts. Measured: +239 IMPs vs par on the corpus, +15 on Basic_*. One
case changed: `T32.AKQ732.A7.A4` after 1♥-2♣ now bids 4♥, not 3♥.

## BBA treatment (2026-09-24)

Rules under `when style is bba` (module param `style = general.style`);
the default is unchanged (every corpus board bids the same with and
without them). Probes: `rbb probe`, Basic-Bridge both sides, dealer S,
None, MP, opener South with the auction forced up to his rebid; honours
added one at a time, no tens.

**Raising responder's major** (`1♦-1♥`, four hearts):

| Opener (♠-♥-♦-♣) | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|
| 1-4-5-3 (small singleton ♠) | 2♥ | 2♥ | 4♥ | 4♥ | 4♥ | 4♥ |
| 2-4-5-2 | 2♥ | 2♥ | 3♥ | 3♥ | 4♥ | 4♥ |
| 3-4-5-1 (singleton ♣K) | 2♥ | 3♥ | 3♥ | 3♥ | 3♥ | 4♥ |
| 3-4-4-2 | 2♥ | 2♥ | 3♥ | 3♥ | 3♥ | 4♥ |
| 1-4-4-4 (small singleton ♠) | 2♥ | 2♥ | 4♥ | 4♥ | 4♥ | 4♥ |

In the corpus (Basic_*, 1♦-1♥, 1♣-1♥, 1♣-1♠, 1♦-1♠, 1♥-1♠) BBA bids 3M
with 16-17 and a singleton honour and with 16 and a small singleton about
as often as 4M (`AJ74.A742.4.AKT8` 3♥, `AK94.KQ94.A983.7` 4♥), and 2♥
with 13-14 and 4-4-4-1. What fits the corpus best: 2y up to 14 HCP plus a
point a card beyond four (`hcp+length_points`, no shortness); 3y 15-17 on
the same count; 4M with 18 HCP, or 17 and 19 support points. The probes'
jump to game with 15 and a small singleton in the unbid major is not
modelled (it would gain 3 corpus calls and lose 2).

**Rebidding a six- or seven-card major** (`1♥-1♠`): six hearts 12-14 2♥,
15-18 3♥; seven hearts 4♥ from 13 (2-7-2-2) or 15 (1-7-3-2). Corpus: six
hearts, no four-card side suit and 16-18 HCP bids 3♥ 15 times of 15 (we
bid 4♥ on 17-18, `hcp+length_points >= 19`); seven and 13-15 bids 4♥.
After 1M-1NT a six-card major and 16-18 bids 3M 19 times of 19. Rules: 3x
6+ and 15-18 HCP; 4M with seven and 13+, or six and 19+ (after a
one-level response, a 2/1 and 1NT).

**1♣-1♦** (BBA's 1♦ is "Walsh style", and `--all-meanings` gives opener's
1NT as "balanced, 11 to 16 total points, 2-4 cards in each major"):

| Opener | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 |
|---|---|---|---|---|---|---|---|---|
| 4-3-1-5, 3-4-1-5, 4-2-2-5, 4-1-3-5 | 1NT | 1NT | 1NT | 1NT | 1NT | 1NT | 2M | 2M |
| 4-3-0-6, 4-1-2-6, 4-2-1-6 | 2♣ | 2♣ | 2♣ | 2♣/3♣ | 3♣ | 3♣ | 2M | 2M |
| 4-1-4-4 | 1NT | 2♦ | 1NT | 1NT | 3♦ | 3♦ | 2♠ | 2♠ |
| 1-4-4-4 | 2♦ | 2♦ | 2♦ | 2♦ | 3♦ | 3♦ | 2♥ | 2♥ |

In the corpus BBA's 1♥ here always has both majors (13 of 13), and 1NT
covers 12-17 with one four-card major (13 hands where we bid the major).
Rules: 1NT 12-17 with one four-card major, clubs no longer than five and
no singleton unless clubs are five; 1♥ only with both majors; 1♠ never;
2M jump shift from 18 HCP.

**1♦-1M with 4-4 in the minors** (balanced, no four-card major): 1NT
with 12-13 (15 of 15 corpus hands), 2♣ with 14 (20 of 20, with or
without tens). Rule: 1NT 12-13 balanced with
four clubs, priority 1 over 2♣.

**After 1M-1NT**: BBA's jump shift into hearts (1♠-1NT-3♥) is 17 HCP with
5-4 (4 of 4) or 15-17 with 6-4 (4 of 4); with 15-16 and 5-4 it bids 2♥
(3 of 3). Into a minor it bids 2m with 5-4 and 15-17 (27 of 27 after
1♠-1NT and 1♥-1NT) and jumps with 18 or more (8 of 8). Rules (priority 1): 3♥ with 17+ suit points, 3♣/3♦ with 18+;
4♥ with 5-5 in the majors and 16+ (2 hands).

**Opposite a single raise** (1♠-2♠, probes):

| Opener | 13 | 14 | 15 | 16 | 17 | 18 |
|---|---|---|---|---|---|---|
| 5-3-3-2 | P | P | P | 3♠ | 2NT | 4♠ |
| 5-4-2-2 | P | P | P | 3♠ | 4♠ | 4♠ |
| 5-4-3-1 (singleton ♣K) | P | P | P | 3♠ | 4♠ | 4♠ |
| 5-3-4-1 (singleton ♣K) | P | P | P | 3♠ | 4♠ | 4♠ |
| 6-3-2-2 | P | 3♠ | 3♠ | 4♠ | 4♠ | 4♠ |

Corpus: BBA passes every 15-count with five trumps (16 of 16, singletons
and 5-5 included), where our tp-based try asked with 17-18 support points;
16 with a small singleton or six trumps bids game. Rules: pass up to 15
(13 with six trumps), 3M on 16 (14-15 with six), 4M on 17, or 16 with six
trumps or 19 support points. The 1m-2m rules are unchanged.

**Measured** (Basic_* uncontested NS, `--set general.style=bba`, calls
agreeing at opener's rebid, before → after):

| Auction | positions | before | after |
|---|---|---|---|
| 1♣-1♦ | 143 | 115 (80.4%) | 128 (89.5%) |
| 1♣-1♥ | 109 | 98 (89.9%) | 100 (91.7%) |
| 1♣-1♠ | 98 | 87 (88.8%) | 89 (90.8%) |
| 1♦-1♥ | 241 | 217 (90.0%) | 230 (95.4%) |
| 1♦-1♠ | 143 | 123 (86.0%) | 131 (91.6%) |
| 1♥-1♠ | 127 | 100 (78.7%) | 116 (91.3%) |
| 1♠-1NT | 157 | 132 (84.1%) | 153 (97.5%) |
| 1♥-1NT | 51 | 43 (84.3%) | 48 (94.1%) |
| 1♠-2♠ | 80 | 55 (68.8%) | 71 (88.8%) |
| 1♥-2♥ | 59 | 42 (71.2%) | 53 (89.8%) |

All of opener's rebids after an uncontested one-level response: 79.1% →
85.5% (1,747 positions). Totals with the response treatment are in
responses.notes.md.

**Our default against BBA's, by par** (each BBA rule made the default in
a scratch copy, corpus net IMPs vs BBA, default −173,271; Basic_* −1,926):

- 1♦-1M 1NT with 4-4 minors and 12-13: corpus −172,937 (**+334**),
  Basic_* −1,904 (+22). **Question for Rick**: adopt it as the default?
- 1♣-1♦ as BBA (1NT 12-17 with one major, jump shift 18): corpus −173,839
  (−568), Basic_* −1,901 (+25). Not better.
- 1M-2M as BBA (pass to 15, 3M on 16): corpus −175,070 (−1,799), Basic_*
  −1,943 (−17). Our default is better.

## Rick, 2026-09-24: Walsh after 1C-1D, 1NT after 1D-1M

- **1C-1D: the Walsh treatment is the (modern) default.** A balanced
  12-14 rebids 1NT even with one or both four-card majors (responder
  bypasses diamonds with a major and a weak hand, so opener's majors can
  wait). `standard`: a four-card major up the line, balanced or not.
- **1D-1M with a balanced 12-14: 1NT, not 2C**, even with four clubs.
  BBA does this on 12-13 and bids 2C on 14; measured as a default before
  the ruling: +334 IMPs on the corpus.

Together with the weak-two opening and the standard feature answers,
the default went from -173,271 to -172,679 IMPs against par on the
corpus (+592), Basic_* -1,926 -> -1,893, uncontested -838 -> -820. The
BBA style is unchanged.

## Balanced 16-17 passes 1NT (2026-09-25)

After 1M-1NT (not forcing), BBA passes a 5-3-3-2 with 16-17
(`probes/major-rebid-1S-1N.toml`, 1,500 hands, 87% agreement); we
rebid the five-card suit. Opposite 6-10 there is no game, so balanced
hands up to 17 HCP now pass. Corpus: -167,152 -> -167,116 (+36).

## 2NT and the game raise before a jump shift (2026-09-25)

Probed after 1D-1S and 1C-1H (`probes/rebid-1D-1S.toml`, `1C-1H`;
2,000 hands each; 86-87% agreement). BBA rebids 2NT with 18-19
balanced and raises to game with four trumps, where we made a jump shift
or reverse on descriptiveness. Both now outrank the jump shift. 5-4-2-2
hands still jump, as Rick's tests have them.
- Distance from par: +220.
- To the side that bids: +373.
- Rick's support-point raise ranges (2y up to 15, 3y 16-18, 4M 19+)
  against BBA's HCP-and-length ranges: BBA's lose 325 by distance and
  333 to the bidding side (224 boards). Ours stay.

## No-rule gaps: after a jump shift and after a reverse (2026-09-25)

Found by the no-rule scan of Basic_* N/S auctions.

- **1M-3m (the invitational jump shift on Basic-Bridge).** 3NT needed a
  doubleton or less in responder's suit, so a 14+ opener with a fit for
  the minor had no call (Basic_Major 44, 121, 241). 3NT now allows a
  minor fit, and opener bids game in a seven-card major, or six with
  four of the top five honours.
- **1x-1NT-2z (reverse)-3x.** Opener had no third call. 4M with 19+
  suit points in a major; with a minor 3NT from 19 HCP, 5m with six and
  20; otherwise pass.

Basic_* N/S: vs BBA +30, +44 by side (7 boards). Full corpus: +267 by
par distance, +327 by side (174 boards).

More gaps closed the same day: 1m-3m with an unbalanced hand
now bids 5m from 14, as 3NT does balanced (it had no call; Basic_Minor 35, 5-5 with 14, where BBA
passed), and after 1x-1NT a 4-4-4-1 18+ with nothing to reverse into
bids 3NT (Basic_Minor 78, BBA 3NT). Measured with the responder and
transfer fixes below: full corpus +807 by par distance, +1,168 by side.

## Strong rebids after an overcall (2026-09-25)

In the overcall quality A/B, the side yardstick's "gain" for light
overcalls was mostly our opening side stopping short after them. Two
contested rebid blocks had no strong call: after a one-level free bid
opener with 19+ and no fit repeated a five-card suit, and after a
two-level free bid 17-18 with their suit held did too. Now: 3NT with a
stopper (19+ over a one-level response, 17+ over a two-level one),
else a cue bid of their suit, forcing to game. Also responder raises
opener's reopening notrump (18-19) to 3NT with 7+
(responder-rebids.bid). Full corpus +257 by par distance, +346 by side
(131 boards); Basic_* competitive -12 / -18 (13 boards).

## The simple raise at the three level (2026-09-26)

Over a two-level overcall 1♦ (2♠) 3♦ is the cheapest raise (7-10), but
the contested raise block read every three-level raise as preemptive,
so opener passed with 16-21. For a non-jump raise (`!partner.jumped`)
opener now bids 3NT with 16+ and their suit held, 4M with 17 support
points, 5m with 18. Full corpus +127 by par distance, +303 by side.

Over partner's contested 1NT (6-10, their suit stopped) opener now
invites with 16-17 (2NT) and bids 3NT with 18+, any shape; not after a
takeout double, where 1NT has no suit to stop (that lost). Full corpus
+95 by par distance, +89 by side.

## No jump when opener is not forced (Rick, 2026-09-27)

Basic_Takeout_Double 193: 1♥ (X) P (2♥), opener KQ84.AKQ973.Q.94 jumped
to 4♥ ("six or more, 16-18"); BBA bid 3♥. Rick: the 16-18 jump rebid
is for when partner's response forces opener to bid (1♥-1♠-3♥). When
partner has passed and they keep bidding, opener is free to pass, so
bidding again at all shows extras, and there is no need to jump; with
16 and a singleton queen, 3♥ is the least lie. The block "partner
passed and they kept bidding" now has one rebid of a six-card suit,
13-18 suit points, and no jump.

| free rebid | full corpus (par / side) | Basic_* (par / side) |
|---|---|---|
| up to 18, jump removed | -35 / +746 | -25 / +57 |
| 13-18 | +191 / +119 | -16 / +40 |
| 14-18 | +529 / -1,504 | -12 / +11 |

13-18 kept: the only one where both yardsticks gain on the corpus. Four
rebids.test cases that expected the jump now expect the free bid. It
also changes what opener's rebid tells the others: E's 3♥ now reads
13-18, which is what lets North place the doubler below 18 by deck
arithmetic (the Law of Total Tricks work that follows).

## No jump to game over a game force (2026-09-30)

"19+ with six or more M: game" also matched 1M-2y where 2y is a two-over-
one or a strong jump shift, both game forcing: 1H 2S 4H with 20 HCP
facing 15+, and responder passed. Over a game force the jump to game is
the minimum (fast arrival), so the rule now needs `!we.gf`; opener raises
or rebids and the slam machinery takes over (slam-entry.notes.md).

**For Rick:** the minor twin, "18-21 with six or more m: 3NT", was
changed the same way and measured both ways. Without it, random deals
gain +112 and the corpus loses -1,027 (465 boards of 1m-2y-3NT where
responder's 6NT counted opener's 18-21; without the rule opener has only
base.bid's bare 3NT after a jump shift over a minor). Kept for now. The
proper fix is opener's natural rebids after a minor-suit jump shift
(repeat the suit, raise, 2NT), which do not exist yet.

## Over a forcing 1NT (2026-09-30, 2/1 game force)

A forcing 1NT (6-12) may not be passed: a balanced minimum bids its longer
minor, three cards if need be; 18-19 balanced bids 2NT; 2M is six, or five
with no three-card minor (5-4-2-2 with the other major), one rule so that
responder reads either (reading it as six contradicted the five).

## The major invitation without transfers (2026-09-30)

On the vanilla SAYC random set (`.rbb-cache/random/README.md`: BBA's bare
SAYC card, transfers off on our side) opener had no rule after
1♦-1♥-2♥-3♥, 1♠-1NT-2♠-3♠, 1♣-1♠-2♠-3♠ and every other invitation in
a major: about 3,000 of the 4,675 no-rule boards. Responder's invitations
set `ask=invite(M)`, and the only answer to that question was in
jacoby-transfers.bid, a module a card without transfers switches off. The
two state rules (`when asked invite(M)` and responder's pass after the
decline) now live here, unchanged.

Two fixes came with it, because the transfer answer had never seen a suit
auction:

- **A raise shows support points.** Responder's 3M raise shows
  `tp(M)=11..12`, not `points`, so `points>=24-partner.points.min` read
  responder as the 6 of the one-level response and opener never accepted.
  New rules ahead of it, for invitations that showed 10+ support points
  (`partner.tp(M).min>=10`): game from 25 support points between us, 14
  opposite 11-12. BBA's decisions on the vanilla set agree at that line:
  it declines AJ2.KT94.Q543.Q2, AQ52.Q83.KJ9.JT4, AQ76.Q54.A76.J74 (12-13,
  no shortness) and accepts KJ73.KQ75.A642.8, KQ98.K5.985.AQ42,
  Q8.KQ97.AJ652.J3 (14+ counting shortness).
- **1M-1NT-2M-3M** was read by the "3+ {x}, maximum for the 1NT response"
  rule, which a 1M-1NT responder (two at most) cannot hold, so opener
  saw no fit. That rule is now for minors (responder-rebids.bid).

Measured (vs BBA, double-dummy par as the yardstick):

| set | before | after | change |
|---|---|---|---|
| vanilla SAYC, 95,558 boards | −45,508 | −42,209 | **+3,299** |
| corpus (342 scenarios) | −95,102 | −93,855 | **+1,247** |
| 21GF random, 100,000 boards | −44,476 | −43,948 | **+528** |

The move alone changed nothing on the corpus or 21GF (both play
transfers); the gains there are the two fixes. No-rule boards on the
vanilla set 4,675 → 1,641.

## Up the line without Walsh (2026-09-30)

Rick's Walsh ruling (2026-09-24) made the 1NT rebid after 1♣-1♦ hide a
four-card major on every card that was not `standard`. BBA reads its own
switch, `minor_openings.walsh.play`, as exactly this choice for opener:

- **Switch on** (Basic-Bridge, 21GF-GIB, Precision; probe
  `probes/rebid-1C-1D-walsh.toml`): balanced hands with one major rebid
  1NT, 1♥ only with both majors (as the BBA treatment above).
- **Switch off** (bare SAYC, 21GF-DEFAULT and most 21GF cards; probe
  `probes/rebid-1C-1D-21GF.toml`; the vanilla SAYC set): a four-card
  major up the line, balanced or not. On the vanilla set BBA's 1NT never
  holds a four-card major (0 of 363); 1♥ has 1,037 hands (12-14 HCP 797),
  1♠ 667, none of them with four hearts.

Rule: the Walsh 1NT applies when the card plays Walsh
(`walsh = minor_openings.walsh.play`, default on, so a card that does not
say keeps Rick's default); with it off every style bids the major up the
line and 1NT denies one, which is how responder reads it (`S 0-3 H 0-3`).
Rick confirmed this reading of his ruling (2026-09-30): a card that
turns Walsh off, 21GF-DEFAULT included, bids up the line.
The `standard` style is unchanged (always up the line). The `bba` style
follows the switch too: its 1NT with one major only when Walsh is on.

Responder had no game after **1♣-1♦-1♥-1♠** and opener's minimum: 1NT
and 2♠ set `ask=signoff`, so a 16-count passed 1NT. Rare while 1♥
promised both majors; common once it does not. Responder now bids 3NT
(13+) or 2NT (11-12) over 1NT, 4♠ or 3♠ over the raise, and 3NT over 2♣
(responder-rebids.bid). BBA's own answer over 1NT on the vanilla set:
pass 30, 3NT 15 (13-17 HCP), 2NT 6.

Measured (vs BBA, double-dummy par as the yardstick; main f2954c7 →
this change):

| set | before | after | change |
|---|---|---|---|
| vanilla SAYC, 95,558 boards | −38,490 | −37,952 | **+538** |
| corpus (342 scenarios) | −93,830 | −92,854 | **+976** |
| 21GF random, 100,000 boards | −43,892 | −43,589 | **+303** |

The up-the-line rebid alone (measured on the previous main, before the
responder fix) was −55 on the vanilla set (+163 on 1♠, −218 on 1♥,
mostly 1♣-1♦-1♥-1♠-1NT passed out with game values), +209 on the corpus
and +28 on 21GF; the responder fix makes up the rest. Calls agreeing on
the vanilla set 82.4% → 82.5%.

Not this change: the "calls read as a higher rule" pair 1NT
`rebids.bid:55 (-3) -> :51 (0)` (735 on the vanilla set, unchanged;
also `-> :133` 274, `-> :122` 124) is mostly openers with 11 HCP (992 of
about 1,570 calls) and a few 12-14 hands with a singleton, rebidding
1NT through the "Minimum, no better rebid" fallback, which partner reads
as the 12-14 balanced rebid. After 1♣-1♦ the same 102 calls are now read
by the no-major 1NT on a non-Walsh card instead of the Walsh one.

## Opposite a raise to 12 (2026-09-30)

On a card without the limit raise 1M-2M is 6-12 support points
(responses.notes.md, "A card without the limit raise"). Opener reads it
from `partner.tp(M).max` and invites from 15 instead of 17: 3M 15-18,
pass up to 14 (majors only; the minors' raise is unchanged). Of the
invitation ranges tried on the vanilla set, 15-18 with responder still
accepting from 9 scored best (+359 over no change); measured with the
widened raise there.

## Notrump jumps stop at 3NT (2026-10-03)

`nt_jump_to_game`, defined at the top of rebids.bid, keeps every natural
`jump(N)` (here, in responder-rebids.bid, after-interference.bid and
support-doubles.bid) at 3NT at most: past it a jump is 4NT, which with
no notrump bid by us is keycard (Rick, 2026-10-03). Evidence and
figures: responder-rebids.notes.md, "Notrump jumps stop at 3NT".

## Semi-forcing 1NT (2026-10-05)

`major_openings.one_nt_response.semi_forcing` (2/1 cards, instead of
the forcing 1NT; responses.bid bids it 6-12 as the forcing one, without
`forcing=round`). Opener passes only a balanced minimum (12-14,
including 5-3-3-2); every other hand rebids as over the forcing 1NT
(`semi_1nt(x)` gates the natural passes and opens the forcing-1NT
rebids). Cases at the end of rebids.test. The Gavin_Semi-Forcing_NT
scenario with the switch set shows no problems at these calls (BBA plays
the forcing 1NT there). Question for Rick: 15-17 balanced with a five-card
major (no 1NT opening on such a card?) bids its three-card minor, as over
the forcing 1NT; decision taken.

## Self A/B: semi-forcing 1NT

Semi-forcing 1NT, self A/B (2026-10-05; `probes/tools/self_ab.py --batch
probes/self-ab.toml --only semi-forcing-1nt`): the forcing 1NT and the
semi-forcing one are a choice on the card, so the variant turns
`forcing` off (with both on the forcing 1NT wins, and nothing changed).
Gavin_Semi-Forcing_NT_with_Fit and Forcing_NT: 29 boards changed; actor
contract +9, other side doubling +22, double-dummy -12, halves -14/+23
(z +0.3): neutral.

## Read as the hand holds (2026-10-09)

The Brill report's "own-misdescribed" flag (probes/tools/brill_report.py
on probes/fixtures/brill/field.pbn, card 21GF-GIB) found two of our calls
describing hands they do not hold: `1S (2H) X (P) 2S` on five spades,
read as "six cards, minimum", and `1D (1H) 2H (P) 3D` on four diamonds,
read as "rebids diamonds: six or more". Both are the kind compare counts
as "calls read as a higher rule than chose them" (docs/JUDGMENT-LAYER.md
§4): a fallback rule bids the call, partner reads the natural rule above
it. Every such call fails the higher rule's `when` or its `shows`; only
the second misleads partner, so the measure here is the `shows` failures
(a script asks `rbb call` why each hand did not take the read-as rule).

Fixed, with the selection unchanged where it could be:

- **Opener's suit rebid read as five or more.** Where a five-card rebid
  with nothing better to say exists below the six-card one (the answer
  to a negative double, after-interference.bid; partner's free bid at
  the one or two level, here; 1m-1y-2m, here), the six-card rule now
  `shows x>=5` with `when x>=6`: six-card hands still bid it there, and
  partner reads "five or more (usually six)". Standard practice: after
  a negative double opener with no four-card major, no stopper and no
  second suit rebids a five-card suit; 1m-1M-2m may be five when 5-4 is
  too weak to reverse. The majors uncontested stay 6+ (no five-card
  major rebid reaches that call).
- **A cue bid is not a free bid.** The free-bid block (`1x (*) 2z (*)`)
  also caught partner's cue-bid raise of their suit, so opener's sign-off
  in his suit there read as "six or more". It now needs
  `partner.named(z)`: artificial calls are answered where they are
  defined (after-interference.bid, two-suited-overcalls.bid, whose seven
  cue-bid raises are now marked `artificial` as they are).
- **Minors over a forcing 1NT** (2/1): the four-card 2C/2D was read "4+"
  and the three-card one (standard 2/1: opener's forced minor may be
  three) bid the same call. Over a forcing or semi-forcing 1NT both now
  read "three or more"; the natural 4+ rules stand aside there.
- **Responder's 2NT after a reverse** (responder-rebids.bid) is the
  forced minimum (6-10, no fit); it was read as 11-12 and opener
  accepted. 11+ with no fit now bids 3NT, and opener bids 3NT opposite
  the forced 2NT with 16+ HCP (new block "After a reverse and responder's
  forced 2NT"): the reverse is 17+ suit points, so 23+ between us.
  Without that rule opener passed 2NT with 17-21 (27 boards, -96 IMPs by
  errors at --limit 50).
- **Responder's preference after a reverse over a 6-12 1NT** read as the
  three-card limit raise (the 2/1 block now stands aside after a reverse),
  and **8-10 with a doubleton raising 1M-1NT-2M to three** read as 11-12
  on 2/1 cards: the raise is now SAYC-only (a 6-10 1NT); on 2/1 cards
  responder invites with 11-12 (+17 IMPs on 5 boards).

### Numbers (compare --limit 50, all scenarios)

- Read-as calls: 2,194 -> 2,052; of them, hands failing the read-as
  rule's `shows` (misdescribed): 1,465 -> 1,173. Full corpus read-as:
  22,523 -> 20,907.
- Tripwire: 96 of 17,105 boards changed in 54 scenarios, all at the calls
  above or the calls partner makes on their new reading.
- Errors on the changed boards (errors_diff.py): -41 (contract -52,
  doubling +11), distance from par -81. Where it comes from: responder no
  longer corrects 3NT to 4M or raises opener's rebid suit with a
  doubleton, since the rebid now reads five or more (-22 on 6 boards,
  -6 on 4); responder no longer competes to 4m over a sign-off after his
  cue-bid raise that used to read as six (-22 on 4 boards, most of it a
  later penalty double by opener that went wrong); opener after a
  reverse and the three-level preference (-14 on 2 boards: 3NT by the
  misreading, now passed). Full corpus against BBA: errors -97,969 ->
  -98,106 (contract -77,114 -> -77,438, doubling -20,855 -> -20,668),
  par distance -71,558 -> -72,026. Honest meanings cost those boards; the
  calls that won them were bid on a misreading. Decision taken: keep
  the meanings honest (question for Rick below).
- Tried and dropped: excluding the "18-21 with six or more of the minor"
  3NT and the 2/1 block's 3NT 18-19 after a strong jump shift (130
  misdescribed calls: base.bid's bare 3NT read as them). Responder then
  passed the bare 3NT where he had bid 6NT (-33 IMPs on 89 boards): the
  rebids after a strong jump shift need writing first (work queue).

### Work queue: calls still read as a rule they do not fit

Counts are misdescribed calls at --limit 50 (v. 1,173 in all).

1. **Opener's bare 3NT after a strong jump shift** (base.bid's catch-all,
   read as rebids.bid's "18-21 with six or more {m}" or the 2/1 block's
   "18-19 balanced"): 130. Opener has no rebids at the three level after
   1x-2y (jump): write them (a suit rebid, a raise, 2NT/3NT by range),
   then let the 3NT rules stand aside there.
2. **Weak-notrump and Precision cards** (Mathe, SCS16_*): "15-17
   balanced, no other rebid" 2NT read as 18-19 (42), and the 1NT rebid
   ranges assume a 15-17 1NT opening. Rebid ranges from the card's 1NT
   range.
3. **1NT "minimum, no better rebid"** (a singleton in partner's suit)
   read as "12-14 balanced" (40 + 13 + 5 + 5): widen the 1NT reading to
   the 5-4-3-1/4-4-4-1 minimum with a singleton in partner's suit, or
   give those hands another rebid. Standard 2/1 practice allows the 1NT
   rebid with a singleton in partner's major; question for Rick.
4. **Pass of 1x-1NT "minimum, nothing more"** read as "balanced, no game
   opposite 6-10" (35): the unbalanced minimum passes too; the two
   passes need one reading.
5. **2m too weak to reverse with 16-18** (27 + 10 read-as, 12
   misdescribed on points) and the 2/1 rebid 2M "five or more, too weak
   to reverse" up to 18 (6): read as a minimum. Needs a decision on the
   5-4-2-2 15-18 minor hand (2NT? 2m?).
6. **The free-bid rebid at the four level** (`cheapest(x)` reaching 4M
   over a three-level free bid, read as "Game: 19+"): 5.
7. Outside base/ (flagged, not touched): competitive/total-tricks.bid's
   LoTT raises read as natural rebids (30+), after-interference.bid's
   three-card major for the negative double read as four (6) and its
   "nothing better" 1S/2S read as four spades (9), opener's 5m read as
   16+ after the cue-bid raise (8), and responder's pass after the
   negative double with 11+ unbalanced read as 10 or less
   (responder-rebids.bid:466, 13).

### Questions for Rick

- Honest "five or more" readings cost about 30 IMPs at --limit 50
  (responder with a doubleton no longer counts on six). Kept; the
  alternative is a "usually six" reading the engine cannot express.
- 1NT rebid with a singleton in partner's suit (queue item 3): allow it
  in the reading, or rebid something else?

## A major rebid is six or more (Rick, 2026-10-16)

Brill daily, Rick 2026-10-16, board 8: P 1♠ (3♥) X (P) 3♠ (P) 3NT on
93.875.AK42.AKQ8 opposite six spades, no heart stopper; par 4♠. Rick:
"North has promised 6+ spades here", then widened: "When opener opens
1M and rebids that M, it should be treated as 6+ in any context, even
though there will be some times where it's the 'least lie' and there
isn't a 6th card in the suit." This revises the 2026-10-09 "read as the
hand holds" change above for **major** rebids only:

- every major rebid's reading is six or more: the free-bid rebids
  (`1x (*) 1z (*)`, `1x (*) 2z (*)`), the answer to the negative double
  (after-interference.bid), 1M-2x-2M (was "5+, minimum"), and 1M-1NT-2M
  over a forcing or semi-forcing 1NT (was "six, or five with no
  three-card minor"). Uncontested 1M-1y-2M and 1M-1NT-2M (6-10) were
  already six.
- the five-card hands keep the call as a lower-priority least lie
  ("five, nothing better to say (read as six)"), read by the six-card
  rule. Those are read-as calls by design: compare's "calls read as a
  higher rule than chose them" rose 2,052 -> 2,186 at --limit 50, the
  rise being these.
- minors keep "five or more (usually six)"; Soloway's 3x and
  fourth-suit-forcing's "Five or more {x}" (a convention's own answer)
  are unchanged (questions below).
- 1M-2x-2M: the 15-17 2NT moved from priority -2 to -3 so a 5-3-3-2
  with 15-17 still rebids the major (now the -2 least lie).

Knock-on: with the rebid read as six, responder counts a doubleton as
the fit (responder-rebids.bid "A doubleton opposite opener's six-card
rebid is a fit", 2026-10-02) and his slam count (slam-entry.bid) grows,
so after 1M-2x-2M he agrees the major (3M, slam interest) or asks for
keycards where he bid 3NT. serious-3nt.test's opener hands were five
spades; they are six now and its strength examples moved (the 3S raise
says more, opener's 3NT less).

### Numbers (compare --limit 50, all scenarios, base main 2358856)

- Tripwire: 78 of 17,105 boards in 36 scenarios: 1M-2x-2M continuations
  (3NT -> 3M/4NT, slams), the negative-double fit and stopper rules
  (responder-rebids.bid), keycard asks after the six-card rebid.
- Errors on the changed boards (errors_diff.py): -60 (contract -16,
  doubling -44, halves +14 / -74), distance from par -10 (+22 / -32).
  The biggest loss is `1M-2x-2M` 3NT -> 3M on 7 boards (-62): the
  five-card least lie read as six puts responder in a 5-2 major or a
  slam try. The gains: 2NT -> 3M or 4NT after the six-card rebid (+37 on
  11 boards), and the board's kind (4M for 3NT after the double).
- Brill dailies replay (`brill_replay.py --card Brill`, 224 boards,
  2026-10-08..14): one more board changed (IMP -0.02); week IMP +0.53,
  MP +0.8% before and after. Board 8 of 2026-10-16 is not in the cache;
  it is a `.test` case (responder-rebids.test, after-interference.test).
- Kept: Rick's ruling, not a measured choice. Question below.

### Questions for Rick (2026-10-16)

- 1M-2x-2M on a 5-3-3-2 minimum is the least lie that costs most (the
  -62 above). Many 2/1 players rebid 2NT there (12-14 or 15+). Rebid
  2NT with a minimum 5-3-3-2 and keep 2M for six, or keep 2M as now?
  **Answered for the pure 2/1 game force** (Rick, same day): 2M is the
  default rebid, five or more (next section). Still open for the other
  two treatments.
- Minor rebids: same "six in any context" for 1m-1y-2m, or keep "five or
  more (usually six)"? (Kept five or more.)
- Soloway jump shift (opener's 3x "five or more, no support") and
  fourth-suit forcing (opener's cheapest rebid of his suit "five or
  more"): the conventions' definitions say five. Keep as defined?

## 1M-2x-2M in a 2/1 game force: the default rebid (Rick, 2026-10-16)

*Later the same day this became one of three styles, the **Lawrence**
style, and Bergen the default (next section). What follows describes
it as first written.*

Rick, refining the ruling above the same day: "For 2-over-1 sequences,
1M - 2x - 2M is the default response, not promising 6+ for one of the
three treatments we have for 2/1. That is a special case for 2/1."

The card has three 2/1 treatments: `two_over_one.game_force` (a pure
2/1 game force), `two_over_one.game_forcing_except` (game forcing
except when responder rebids his suit), and neither (forcing one
round). Read as: in the pure game force (`gf21` and `we.gf`, so not
after a passed hand's 2/1) 1M-2x-2M is opener's default, waiting
rebid: five or more, any strength (the auction is already forcing to
game), the cheapest call, which saves room. The other rebids (a new
suit, the raise, 2NT 15-17, 3NT 18-19, the 3M jump) keep their
meanings and come first when they fit; 2M is priority -1 below them.
The five-card least lie is gone there (it is no lie). In the other two
treatments 2M stays six or more with the five-card least lie, as
above.

- `game_forcing_except` is read by no rule today (no stock card sets
  it; the rules know only `game_force`), so treatment (2) bids as (3).
  Decision: (2) keeps the six-card reading, as the ruling says one of
  the three; question below.
- Responder (responder-rebids.bid): the "no fit" game bids after
  1y-2x-2z (3NT in a round force, fast-arrival 3NT and the 16+ 2NT in
  the game force) now count opener's shown length,
  `y+partner.y.min<=7`, in place of `y<=2`. Under the game force that
  is the same doubleton (opposite five); in a round force two cards
  opposite the six-card 2M is the fit, so 13+ bids 4M, not 3NT (until
  now the two rules tied and 3NT usually won on score). The
  invitational 2NT keeps `y<=2` (there is no three-level major invite
  for it to give way to). Two responder-rebids.test expectations on
  Basic-Bridge moved 3NT -> 4S with it (JT.QT62.QT.AK876 and
  T4.AT943.K5.KJ76 after 1S-2C/2H-2S).
- serious-3nt.test (21GF-DEFAULT) goes back to its five-card opener
  hands of before d24a9f6.

Which cards: every stock 21GF card but 21GF-MSTandMSS plays
`game_force`, and so does Brill (21GF-GIB based); Basic-Bridge, SAYC,
Natural, Natural-4CM and 21GF-MSTandMSS do not.

- Over responder's 16+ 2NT (no fit) opener with six and no extras
  bids 3M, the sixth card (new). Tried first with every six-card
  hand: errors -66 on the 72 changed boards (0 without that), the
  4NT/6NT notrump count lost
  to a 3M that responder then left in 3NT; so only without extras
  (`points + partner.points.min <= 30`), and with extras he counts
  slam in notrump as before.

### Numbers (compare --limit 50, all scenarios, base main d24a9f6)

- Tripwire: 51 of 17,105 boards in 23 scenarios: the 2/1 game-force
  continuations after 1M-2x-2M (responder's 16+ 2NT for the old
  3M/4NT with a doubleton opposite "six", 3M slam-interest agreements
  then 4M where 4NT came at once, the sixth-card 3M), and on round-force
  cards (Basic-Bridge, Precision) 3NT -> 4M with a doubleton opposite
  the six-card 2M.
- Errors on the changed boards (errors_diff.py): +0 (contract +2,
  doubling -2; halves +1 / -1), distance from par +2 (+7 / -5). The
  round-force 3NT -> 4M part is -7 by errors on 8 boards (3NT -> 4S -13
  on 4, 3NT -> 4H +6 on 4); the game-force part +7. The d24a9f6 loss
  (3NT -> 3M on 7 boards, -62) did not come back here: on the 2/1
  cards responder's doubleton already bid 3NT at that base (3NT and 4M
  tied and 3NT won), so those boards were not game-force ones.
- Brill dailies replay (`brill_replay.py --card Brill`, 224 boards,
  2026-10-08..14; Brill plays `game_force`): no board changed by this
  work; week IMP +0.53, MP +0.8%, as before.
- Kept: Rick's ruling; neutral on the corpus.

### Questions for Rick (2026-10-16, the 2/1 default rebid)

- Treatment (2), "game forcing except when responder rebids his suit":
  1M-2x-2M is then also inside a forcing auction (only responder's own
  rebid can stop short), so the 2/1 texts' waiting-bid logic applies
  there as well. Kept as six (your ruling names one treatment); make
  it the default rebid there too? (No rule reads the field yet.)
- Sources disagree on the pure 2/1 default: Larry Cohen's 2/1 material
  carries an appendix "Rebid of a Major Promising 6+" as an option, and
  his forcing-1NT notes make 1M-1NT-2M six; Bridge Club Live's 2/1
  article calls 1M-2x-2M the default that does not promise six. Kept as
  your ruling.
- Round-force cards: with 2M read as six, responder's 13+ doubleton now
  bids 4M, not 3NT (the 6+ reading followed through; -7 by errors on 8
  boards at --limit 50, mostly five-card least lies). Keep, or let
  3NT stay the doubleton's game there?

## Three 2/1 rebid styles: Bergen, Lawrence, Schuler (Rick, 2026-10-16)

Source: Vic Quiros, "Vic's Views: Building a new partnership – part 1",
ACBL Bridge Bulletin, September 2026, p. 70. Three common versions of
opener's rebid after a 2/1 game force (his example 1♥-2♦):

| | Bergen | Lawrence | Schuler |
|---|---|---|---|
| default bid (says nothing) | 2NT | 2♥ | 2♥ |
| 2♥ shows | 6 hearts | 5+ | exactly 5 |
| 2♠ shows extras? | no | yes | yes |
| 3♣ shows extras? | no | yes | yes |
| 2NT shows | nothing | stoppers | 6+ hearts |

Rick: "We should label them as treatments, and use the Bergen treatment
as our default 2/1 treatment", and "we should have rules for all three,
so play my card will work as desired." The card field is
`major_openings.two_over_one.rebid_style` (`bergen` | `lawrence` |
`schuler`, default `bergen`; convention-card PR #60, bc21394; no `.bbsa`
key, so every imported card plays Bergen).

The rules (rebids.bid, `after 1M (P) 2x (P)`; defines `bergen21`,
`lawrence21`, `schuler21` = the 2/1 game force in force and the style):

- **Bergen** (default): 2NT is the default rebid, priority -1, shows
  nothing beyond the opening (by negative inference partner reads five
  in the major and no four-card side suit: 5-3-3-2, 11-21 HCP); 2M is
  six or more, any strength, priority 1, so a 6-4 hand shows the six
  first (and the 3M jump, also priority 1 there, keeps 16-18); with
  three or more of responder's major the raise comes first. A reverse
  (1♥-2♣/2♦-2♠) and a new suit at the three level (1♥-2♦-3♣, 1♠-2♦-3♣,
  1♠-2♥-3♣/3♦) are natural, four or more, no extras.
- **Lawrence**: 481e3ad's structure: 2M the default, five or more,
  priority -1; the reverse 17+ and the three-level suits 16+ (the
  existing "extras" rules); 2NT balanced, at most 17 HCP, the two unbid
  suits stopped, no three-card fit for a major 2/1 (Quiros: "stoppers";
  strength not given, so decided: any balanced minimum to 17, 18-19
  keeps the 3NT rebid). Over responder's 16+ 2NT the sixth card (3M) is
  Lawrence only now: Bergen's 2M already showed six, Schuler's denies it.
- **Schuler shift**: 2M exactly five, the default (priority -1); 2NT
  six or more, any strength below the 3M jump; new suits with extras as
  in Lawrence.
- Every style: a lower suit at the two level (1♠-2♣-2♦/2♥, 1♠-2♦-2♥,
  1♥-2♣-2♦) natural without extras, the raise of responder's suit, the
  3M jump (six, 16-18) and 3NT (18-19 balanced) as before.
- Outside the game force (a round-forcing 2/1, a passed hand's 2/1) none
  applies: 2M is six or more with the five-card least lie (d24a9f6), 2NT
  15-17 balanced.
- The styles also apply after 1♥-2♠ (a strong jump shift; we.gf), as
  481e3ad's 2M did; not separated.

Responder (responder-rebids.bid) needed no new rules: his fit tests
count `partner.M.min`, which each style sets (Bergen 2M six, 2NT five;
Lawrence 2M five; Schuler 2M five, 2NT six). Over opener's 2NT fit.bid
bids 4M with an eight-card fit, slam-entry agrees below game with more,
and otherwise "Game: the two-over-one was 11+" bids 3NT.

### BBA's and Brill's styles

- **BBA** (`probes/rebid-style-1H-2D.toml`, `rebid-style-1S-2C.toml`,
  21GF-DEFAULT, 28 hands): a hybrid. 2NT is the default, "minimum, 11
  to 15 total points", exactly five in the major, any 5-3-3-2 including
  no stopper and 5-4 minimums (Bergen); 2M six minimum, 3M six 15+
  (Bergen with a strength split); but 2♠ over 1♥-2♦ needs 15+ and a
  four-card club suit with 16 still bids 2NT (Lawrence's extras).
  1♠-2♣-2♥ natural 11-20; 1♠-2♣ with five-four in diamonds jumps to 3♦
  (not explained; noted, not followed). 5-3-3-2 with 17+ bids 3NT
  (17-20 total). Our default (Bergen) is unchanged by it.
- **Brill** (the /explain cache, `.rbb-cache/brill-service/explain/`):
  the same hybrid. 2M "M >= 6" at priority 0 with a "M >= 5" least-lie
  fallback at -1; 2NT "hcp <= 14 and balanced" at priority 20 (above
  2M); 2♠ over 1♥-2♣ "S >= 4 and hcp >= 14"; 3♣ over 1♥/1♠-2♦ "C >= 4
  and hcp >= 14"; 3♣/3♦ over 1♠-2♥ "totalpoints >= 15". Lower suits at
  the two level natural, 4+. The defaults (2NT balanced minimum, 2M six)
  are Bergen's, the new suits Lawrence's. `cards/json/Brill.json` sets
  `rebid_style = bergen` explicitly: the defaults decide what responder
  reads about the major; the new-suit difference is a question below.

### Numbers

- Tests: rebids.test (the same hands under the three styles on
  21GF-DEFAULT with `rebid_style=lawrence` / `=schuler`; Brill; SAYC
  and the card without the game force unchanged), responder-rebids.test
  (responder's reading of 2M and 2NT per style), serious-3nt.test (the
  six-card hands back for Bergen, the five-card ones under Lawrence).
- Tripwire (`compare --limit 50`, base main 481e3ad with the same
  binary): 173 of 17,105 boards in 48 scenarios, every first change at
  opener's rebid after 1M-2x or the call after it (Misfit6-5 17,
  Two_Over_One 17, 1M-3N_Picture_Bid, Serious, BART, Vics_2C_Relay, ...).
- Errors on the changed boards (errors_diff.py): +121 (+124 / -3),
  contract +78 (+81 / -3), doubling +43 (other side), distance from par
  +70 (+72 / -2). Before the six-first priority for Bergen's 2M the run
  was contract +21: showing the six-card major before a four-card side
  suit was worth the rest.
- Self A/B (`self_ab.py`, both sides, 8 scenarios x 500: Two_Over_One,
  Reverse_After_Two_Over_One, 1M-3N_Picture_Bid, Serious, Misfit6-5,
  Vics_2C_Relay, Misfit_13-Plus, Slam_After_Major_Fit; information,
  not a verdict):
  - Bergen -> Lawrence: 992 boards changed, contract -708 (halves -480 /
    -228), par -657. Most of it 1♥-2♣-2♥, responder 3♥ -> 2NT (-188 on 28
    boards) and the like: responder's doubleton opposite the
    five-or-more 2M goes 16+ 2NT and notrump where Bergen's six-card 2M
    agreed the suit; and 1♥-2♦: 2♠ -> 2♥ (-89 on 53).
  - Bergen -> Schuler: 1,265 changed, contract -225 (-181 / -44),
    doubling +283 (other side), par -274; Schuler's 2NT with six gains
    (+363 on 202 boards of 1♠-2♣: 2♥ -> 2NT), its 2M/2NT split loses
    elsewhere.
  - So Rick's default is also the best of the three here.
- Brill dailies replay (`--card Brill`, 224 boards, cached): no board
  changed by this work; week IMP +0.53, MP +0.8%, as before.

### Questions for Rick (2026-10-16, the three styles)

- Brill and BBA both play a hybrid (Bergen's 2NT and six-card 2M,
  Lawrence's extras for a reverse or three-level new suit). Brill.json
  says `bergen`, so our Brill partner bids 2♠/3♣ on a minimum where
  Brill's would not. Add a fourth value (`hybrid`, or BBA's name for it)
  to the field, or take Bergen as close enough?
- Bergen's 2NT has no upper limit below the 3NT rebid (18-19). BBA caps
  its 2NT at 15 total points, Brill at 14 HCP. Keep "says nothing"?
- Lawrence's 2NT strength: decided any balanced hand to 17 with the
  unbid suits stopped. Is that Lawrence's meaning, or 12-14 / 15-17?
- Over Bergen's 2NT, responder with 16+ and no fit bids 3NT (no
  quantitative or slam try written for it); opener's range is wide, so
  slam can be missed. Worth a rule?
- The styles apply after 1♥-2♠ (strong jump shift) too. Keep?

## The reopening double on 5-4-2-2: tried, not kept (2026-10-15)

Brill daily 2026-10-14 board 1 (MP): P P 1♠ (2♦) P (P), Rusty South
AT543.AKJ5.J6.Q7 passed (2♦ made); the double would have found 2♠
(+45.8 MP on the replay). The reopening double (`1x (2y) P (P) X`)
wants three cards in every unbid suit or 16+; standard negative-double
practice reopens with two or fewer of theirs and most shapes, partner
holding the trap pass. Tried on the full corpus (`compare --par`,
errors_diff against main a12e72e):

| variant | boards | contract | doubling | par |
|---|---|---|---|---|
| no singleton, no six-card suit, short in theirs, 1y/2y only | 215 | -365 | +50 | -390 |
| 5-4 in the majors, 2-2 outside, 1y/2y only | 67 | -175 | -21 | -191 |

Both lose (par decides): the advancer's takeout of a double opener
made light, at the two and three level, costs more than the penalty
passes win. Not kept; the board is a `.test` case for the pass. The
gap is likely in the advance (responder-rebids.bid's answers to the
reopening double), not the double; for Rick with the question above
("should a long suit of his own reopen with the double as well?").


## Over responder's 4m after the jump rebid (2026-10-20)

Brill daily 2026-10-20, board 7: 1D P 1S P 3D P 4D P, opener
83.Q5.AKQ972.AQ6 had no rule. Field: 5D x7, 3NT x6; par NS 3NT=, and
five diamonds makes only ten tricks double dummy. Opener now accepts
the invitation (5m) with 17+ HCP unless two side suits are bare (no ace
or king: `two_bare_suits`, slam-entry.bid), and passes otherwise: this
hand, with 83 and Q5, passes 4D (+130; the 5D tables were -100). 3NT
is past. Over responder's forcing 3M (five cards): 4M with three, else
3NT. Standard practice, not yet cited; the bare-suit test is our
judgment, for Rick to check.

## Opener's notrump once they come in (Rick, 2026-11-06)

Bridge-Classroom bug reports (bridge-classroom-bug-artifacts #90 and
#93, NT Ladder; Rick sat South, Rusty the other three seats, Rick's
card stood in by 21GF-GIB with modified Jacoby 2NT and Kokish):

- **#90**, `1D P P (1H) 1NT` with AKJ.AT.JT43.AJ97: no rule, so Rusty
  had no meaning for it. Rick: "Shows 18-19 HCP and a stopper." It is
  the same bid as `1D (1H) P (P) 1NT`, which already read 18-19 with a
  stopper: in both, partner has passed, opener has the chance to bid
  again with his hand alone, a balanced 15-17 would have opened 1NT and
  a balanced 12-14 passes. Written as its own block (`1x (P) P (1y) |
  1x (P) P (2y)`): 1NT, or 2NT over a two-level reopening, 18-19
  balanced with their suit stopped. The rest of opener's options there
  (rebid six, pass) stay with `1x (*) P (*)`. No reopening double was
  added: partner's pass showed 0-5, so it would need more than the
  `1x (1y) P (P) X` (12+) shows; left as a gap.
- **#93**, `1D P 1H (2S) 2NT` with K6.AK4.Q985.AQ82: no rule. Rick: "I
  think 2NT here still shows 18-19, but not sure." **Decision taken by
  the controller session, for Rick to confirm**: after `1x P 1z` and a
  two-level overcall (a jump overcall included), opener's 2NT is 18-19
  balanced with their suit stopped, not forcing; a minimum balanced
  opener passes, or doubles where the card plays support doubles that
  high. The card has no Good/Bad 2NT field, so 2NT stays natural; it
  is the 1x-1y-2NT rebid pushed up by their overcall. Opener answers
  responder's 3M (five, forcing) with 4M on three, else 3NT.
  **Superseded 2026-11-07** by Rick's "follow BBA's lead": 2NT 17-18,
  3NT 19-21, and a values double above `through` (next section).
- **The one-level overcall** (`1C P 1H (1S)`) had no notrump rule
  either (found while checking #93): it now shares the `1x (1y) 1z (P)`
  block: 1NT 12-14 with their suit stopped, the jump to 2NT 18-19.
  `support-doubles.test`'s Basic-Bridge case (no support doubles,
  AK3.Q84.J3.KJ652, 1C P 1H 1S) now bids 1NT where it passed; BBA bids
  1NT there too (probe 2026-11-07).

BBA (probe, 21GF-GIB, 2026-11-07): #90's hand doubles 1H, #93's hand
doubles 2S; with 19 balanced over `1C P 1H (1S)` and `1D P 1S (2H)`
BBA jumps to 3NT where we bid 2NT; `1C P P (1S)` 1NT agrees. BBA
style, not taken: the 2NT ladder is Rick's (18-19, partner raises with
7+, as uncontested).

Two small follow-ups found while measuring: over partner's 2-of-a-suit
sign-off after the reopening 1NT (#90's own board: 1D P P 1H 1NT P 2C)
opener passes; the generic sign-off answer bid 3C, "16-18 invitation",
opposite 0-5. And when they compete over opener's 18-19 notrump and
partner doubles, opener passes ("described: partner's double decides";
six no-rule positions in the compare, such as 1C P 1H 2S 2N 3S X 4S).

**Compare** (2026-11-07, `--par-all`, errors_diff verdict = the actor's
contract errors):

| run | boards changed | actor contract errors | all errors | distance from par | no rule |
|---|---|---|---|---|---|
| 15 matching scenarios, full (NT_Ladder, Notrump_18-19, Forcing_NT, Gavin_*_2N_Rebid_*, Balancing, After_Opp_Overcalls, Dealing_with_Overcalls_*, Opps_Weak_Jump_Overcall, Minor_Suit_Opener, 1m-1N, GIB_Sandwich_NT_BPH, Jump_Cuebid_Weak, Bergen_Raises; 7,500 boards) | 120 | +8 | +134 | +162 | 96 → 96 |
| all scenarios `--limit 50` (tripwire) | 32 | -14 | +38 | +36 | 241 → 241 |

Every changed board's first difference is one of the new calls (no
call elsewhere moved). The one loser is the 12-14 1NT over the
one-level overcall of the response (`1C P 1D (1S) 1NT`: -50 actor
contract errors on 18 boards in the matching set, -25 on 7 in the
tripwire); BBA bids the same 1NT on most of those boards (1m-1N 5 and
7: both tables 1NT, down), so it is kept as standard and BBA's style;
the two-level and reopening notrumps gain. Net vs BBA on the matching
set: errors -2,789 → -2,655, par -2,654 → -2,492.

## Opener's notrump and double over their overcall: BBA's style (Rick, 2026-11-07)

Rick, asked whether #93's 2NT is 18-19 balanced with a stopper, not
forcing, and whether a 19-count should jump to 3NT as BBA does: **"we
can follow BBA's lead."** So the controller's 2026-11-06 decision above
is replaced by what BBA does, found by grids of balanced openers 12-21
(`probes/opener-nt-contested_gen.py`, specs `probes/opnt-*.toml`, 160
hands each, 21GF-GIB, IMPs, none vulnerable; tally
`probes/opnt_tally.py NAME [--meanings] [--z] [--rest CALL]`). BBA's
meanings from `bba_alert`:

| position | BBA | ours before | ours now |
|---|---|---|---|
| `1x P 1M (2y)`, support double applies (`1D P 1S (2H)`, `1C P 1H (2D)`, `1D P 1H (2C)`, `1D P 1S (2C)`) | X with three M at any strength; else pass to 16, 2NT 17-18 ("17 to 18 total points"), 3NT 19-21 | 2NT 18-19, 19 bid 2NT | 2NT 17-18, 3NT 19-21 (agree 158-160 of 160) |
| `1x P 1H (2S)`, above `through` (#93) | X "15 to 21 total points, 0-3 hearts": 15+ with three hearts, 17+ with two; 2NT 17-18 mostly with four spades; 3NT 19-21; pass 12-14 and most 15-16 with two hearts | 2NT 18-19, else pass | X 15-18 balanced (three M, or 17+ with two), at most three of theirs; 2NT 17-18 with their suit stopped (in practice four of it); 3NT 19-21 (agree 145 and 137 of 160, was 113 and 115) |
| `1x P 1z (1y)` (`1C P 1H (1S)`, `1C P 1D (1S)`) | 1NT "11 to 16 total points", but a balanced 12 passes; jump 2NT 17-18; 3NT with 19 (some 18) | 1NT 12-14, 2NT 18-19 | 1NT 13-16, 2NT 17-18, 3NT 19+ (agree 155 of 160 over 1H; 95 over 1D, BBA's double there not taken) |
| `1C P 1D (2H)` (minor response, jump) | X 15+ with three-four spades, 2NT 17-18, 3NT 18-19 | 2NT 18-19 | 2NT 17-18, 3NT 19+ (no double: open question) |
| `1D P P (1H)` reopening (#90) | X with 18 balanced (8 of 9), 1S with four spades, never 1NT but once | 1NT 18-19 | unchanged: Rick's #90 ruling |
| `1C P P (2H)` | 2NT 18-21, X 14+ | 2NT 18-19 | unchanged |

In practice the 17-18 2NT is 18 and the 19-21 3NT is 19: a balanced
15-17 opened 1NT and 20-21 opened 2NT. #93's hand
(K6.AK4.Q985.AQ82, `1D P 1H (2S)`) now doubles, as BBA, where it bid
2NT.

**Responder** (responder-rebids.notes.md, same date): over the values
double BBA passes with four of their suit, bids three of a five-card
major with 6-9, a minor with four, 2NT 8-9 and 3NT 10+ with a stopper,
the cue bid with 10+ and none (`probes/opnt-r-1D-1H-2S-X.toml`,
`opnt-r-1C-1H-2S-X.toml`: ours agree 62 and 73 of 120 hands, BBA's
choice among the minors and the three-level major is loose). Over the
cue bid opener bids 3NT with a stopper, else four of the major with
three, else four of his minor. Over the 2NT and 1NT the continuations
did not change (BBA raises 2NT from 7-8 and bids 3NT with a five-card
major where we bid 3M, forcing: kept as the standard 1x-1y-2NT ladder;
`opnt-r-1D-1H-2S-2N.toml`, `opnt-r-1D-1S-2H-2N.toml`).

A side fix found by the test of 1D P 1H (2S) 2NT P: base/fit.bid's
"game in the fit only I can see" placed 4S in their spade suit (opener
now shows four spades by not doubling); it now needs the suit not shown
by either opponent.

**Compare** (2026-11-07, `--par-all`, base = the 2026-11-06 round;
errors_diff verdict = the actor's contract errors; the double also by
`--judge doubling`):

| run | boards changed | actor contract errors | actor doubling errors | all errors | distance from par | no rule |
|---|---|---|---|---|---|---|
| 22 matching scenarios, full (the 15 above with all five Minor_Suit_Opener* and Gavin_* sets, plus Support_Double; 11,000 boards) | 24 | +9 (halves -8 / +17, differ) | -4 | +18 | -9 | 125 → 126 |
| all scenarios `--limit 50` (tripwire) | 10 | +19 (halves +1 / +18, agree) | +17 (agree) | +40 | +16 | 241 → 241 |

Every changed board's first difference is one of the changed calls.
The sample is small (the positions are rare) and the matching-set
halves disagree: no measurable loss, a small gain, kept on Rick's
ruling. Gains: the 12-count's pass over `1C P 1D (1S)` (+25 on 7
boards, the loser of the last round), the values double (penalty
passes, +20 all errors in the tripwire). Losses: the 12-count's pass
over `1C P 1D (1H)` (-7 on 4 boards). vs BBA on the matching set:
errors -5,769 → -5,751, par -4,341 → -4,350. The one new no-rule
position is a passed-hand sequence after the 12-count's pass (not
traced).

### Rick's answers (2026-11-07)

- **Reopening 1NT** after `1D P P (1H)`: Rick: "yes i think this is
  standard". The 18-19 1NT with a stopper (#90) stays, although BBA
  doubles there with 18 balanced (8 of 9, `probes/opnt-1D-P-P-1H.toml`).
- **The double over a minor response**: Rick: "yes". After `1C P 1D`
  and their overcall in a major, opener's double shows the other major
  (BBA's `bba_alert`: "14 to 21 total points ... 3 to 4" of it):

  | overcall | BBA (`probes/opnt-1C-1D-*.toml`) | ours |
  |---|---|---|
  | (1S) | X 14+ with four hearts, 15+ with three (14 with three: 1NT) | X 14-16 balanced (17-18 without a spade stopper), H=4 or 15+ |
  | (1H) | 1S with four spades (12-16), 2S jump 15+, X with three spades 14+ | X 14-16 with three or four spades |
  | (2H) | X 15+ with three or four spades | X 15-16 (17-18 without a stopper), 3-4 spades |
  | (2S) | X 15+ with four hearts, 17+ with three (most 15-16 with three pass) | X 15-16, H=4 (17-18 without a stopper) |

  Two of BBA's calls were tried and not kept (measured on the matching
  scenarios, 2026-11-07, first pass): the natural 1S over (1H) with four
  spades and the jump to 2S lost -46 actor contract errors on 13 boards
  (responder has no continuations after opener's 1S once they have
  bid: 3NT on 9 counts, 4D), and the double with 17-18 and their suit
  stopped lost -17 on 4 of 4 boards (responder's minimum answer, 2C or
  2H, was passed out where the 2NT it replaced reached 3NT). So with
  four spades over (1H) opener doubles, and 17-18 with a stopper bids
  2NT as before (both built after all, with the rules around them:
  next section). 19+ balanced bids 3NT (BBA reverses into 2H with four
  hearts over 1S: not taken). No card field covers this double
  (support doubles are for a major response), so it is the default for
  every card. Responder: responder-rebids.notes.md. Questions 3 and 4
  (responder's 3NT with a
  five-card major over 2NT; the 13-16 1NT) stay open: Rick asked
  whether BBA's 3NT with five is shape-dependent and noted people
  "normally transfer then bid 3NT".

Agreement with BBA (`probes/opnt-1C-1D-*.toml`, 160 hands each): over
(1S) 95 → 116, (2H) 122 → 137, (2S) 132, (1H) 78 (BBA's 1S with four
spades, which we double). Responder (responder-rebids.notes.md): 84
and 85 of 120.

**Compare** (2026-11-07, `--par-all`, base = 8ce8a5f, the PR branch
with the first round merged):

| run | boards changed | actor contract errors | actor doubling errors | all errors | distance from par | no rule |
|---|---|---|---|---|---|---|
| 22 matching scenarios, full (11,000 boards) | 8 | +7 (halves +9 / -2, differ) | +4 (agree) | +5 | +10 | 126 → 126 |
| all scenarios `--limit 50` (tripwire) | 5 | -8 (halves -6 / -2, agree) | +2 | -7 | 0 | 241 → 241 |

Small either way, as the positions are rare: kept on Rick's "yes".
Every changed board's first difference is the new double. The
tripwire's losses are a 14-count's double over (1S) (-2 on 2 boards)
and 1m-1_2_or_3_NT 46, where the double and the cue bid reach BBA's own
3NT, down, while the base had passed 1H out (-6).

## Opener's natural spades and the strong double after 1C P 1D (overcall) (Rick, 2026-11-07)

Rick, on building the two BBA treatments the last round dropped for want
of the rules around them: **"yes to 1 and 2"**.

**1. 1C P 1D (1H): 1S with four spades, 2S with 16+.** BBA
(`probes/opns-1C-1D-1H.toml`, 160 hands with four spades, 11-20 HCP,
generated by `probes/opener-newsuit-contested_gen.py`): 1S "11 to 21
total points ... 4 to 5 spades" on every hand up to 15, before 1NT and
the double; the jump 2S "15 to 21 total points" with five clubs from 15
or 16+ (18 balanced with a heart stopper too). Ours now: 1S four
spades, 11-15 total points; 2S four spades, 16+, forcing one round;
the double over 1H shows exactly three spades. Before, we passed most
of these hands (12 with four spades and no heart stopper: no rule).
Agreement with BBA: 0 → 149 of 160; the balanced grid
(`opnt-1C-1D-1H.toml`) 78 → 133.

Responder (responder-rebids.notes.md): his own block after 1S and
after 2S (BBA, `probes/opns-r-1C-1D-1H-1S.toml`, `-2S.toml`), and a
block for when they compete over 1S. The losing boards of the first
pass were responder's: the generic block for opener's new suit over
their call bid its cheapest notrump with no stopper and no range (3NT
over 3H on 9 points, 1m-1N 186).

**Neighbours** (Rick asked to check them; grids `probes/opns-*.toml`):
BBA bids a natural new suit nowhere else at a low level.

| position | BBA with the new suit | ours | built |
|---|---|---|---|
| `1C P 1D (2H)`, spades | 2S only with 19+ (7 of 160); 15-18 doubles or passes | 3NT / pass | no |
| `1C P 1D (1S)`, hearts | 2H only with 19+ (a reverse) | 2S cue / 3NT | no |
| `1C P 1H (1S)`, diamonds | support double, 1NT, pass; 3D jump with 18+ | the same, but 18-20 pass | no |
| `1D P 1H (1S)`, clubs | 2C with five clubs and five diamonds, 13-17 (9 of 160) | pass / 3D | no: rare, open |
| `1D P 1S (2C)`, hearts | 2H 19+ (1 of 160); 2D / 3C rebids | the same | no |
| `1C P 1S (2H)`, diamonds | 3D with 18+ (5 of 160) | pass | no: a gap |

The strong hands (18-20 unbalanced) that BBA shows with a jump shift
over a one- or two-level overcall of the response pass with us: a gap
for later, not a natural low-level new suit.

**2. The double with 17-18 and their suit stopped.** BBA doubles with
17-18 whether or not it holds their suit (`probes/opnt-1C-1D-*.toml`).
What sank the double last round was opener's third call: there was
none, so responder's weak answer (2C, 2H) was passed out. BBA's opener
with 18 over a weak answer (`probes/opnt-o-1C-1D-*.toml`, generated by
`probes/opener-nt-contested_gen.py --third`, 100 hands each, 14 or 18
HCP): mostly the cue bid of their suit ("17 to 21 total points, raise
or better" in clubs), 3NT over the major answer with three of it and
their suit held, 2S cue with four of it. Ours, more natural: 4M with
four opposite four; with their suit held 2NT inviting over 2C / 2D
(responder 0-9), 3NT over the major (up to 11) or a three-level answer;
else the cue bid, forcing (responder: 3NT 7+ or 2NT with a stopper, the
major with four, five diamonds, clubs). 14-16 passes, as before (BBA
bids on with some 14s: 2D with three diamonds, the raise to 3H; not
built). Then the 17-18 hands with a stopper double too. Agreement over
(1S) 116 → 123, (1H) 133, (2H) 137 → 146, (2S) 132 → 141; opener's third
call over 1S 19 → 31, over 2H 35 → 46 of 100 (BBA's 14-count calls and
its cue bid where we bid notrump account for the rest).

One bug found on the way (responder-rebids.bid): when they raised over
the double, responder's "four of the major, competing" bid it at any
level, 4H over 3S on 7 HCP (SCS_Impossible_Negative 27); now the three
level at most.

**Compare** (2026-11-07, `--par-all`, base = 0c25606, the PR branch;
22 matching scenarios, all 500 boards, as listed above; errors_diff
verdict = the actor's contract errors, doubling beside it):

| change | run | boards changed | actor contract | actor doubling | all errors | distance from par | no rule |
|---|---|---|---|---|---|---|---|
| 1: 1S / 2S + responder | matching (11,000) | 23 | -3 (halves 0 / -3) | +18 (agree) | +30 | +20 | 126 → 125 |
| 1 | all scenarios `--limit 50` | 7 | -8 (halves 0 / -8) | 0 | -3 | +2 | 241 → 241 |
| 2a: opener's third call only | both | 0 | | | | | |
| 2b: then the 17-18 double | matching | 11 | +1 (halves 0 / +1) | -5 (halves -5 / 0) | -4 | -3 | 125 → 125 |
| 2b | all scenarios `--limit 50` | 4 | 0 | 0 | 0 | 0 | 241 → 241 |

Every changed board's first difference is one of the new calls. Kept,
both: neither half shows a loss in either set (one half 0 each time).
Part 1's losers are the 1S on auctions BBA bids the same (Jump_Cuebid_Weak
133, 364: -3), 2C (no heart stopper) where 1NT went one down less
(Minor_Suit_Opener 271, -3), and one accepted invitation (Negative_Double
39: 1S (2H) 3S 4S, one down, -8); the gains are penalty doubles left in
and par. Part 2 changes little: the third-call rules fired on none of
these boards by themselves; with the switch, 2NT-3NT auctions become
X-2C-2NT-3NT to the same contract, and responder's free 3S over their
3H (instead of a penalty double after 2NT) costs the doubling -5.
vs BBA on the matching set: errors -5,678 → -5,652, contract -3,974 →
-3,963.

### Rick's answers (2026-11-07, second round)

- **1.** Opener's new suit and the strong double stay on: **"keep 1 and
  2"**. This covers opener's third call too: natural 2NT / 3NT with a
  stopper and the cue bid without one, where BBA cue-bids.
- **4.** Responder's notrump over opener's 1S needs a heart stopper:
  **"require a stopper"** (responder-rebids.notes.md).
- **3, 5, 6:** **"3: yes. 5: yes 6: yes"**: build BBA's 14-count calls
  after the double, the strong jump shifts and reverses over an
  overcall of the response, and 1D P 1H (1S) 2C with five-five. Built
  below.

**3. 14-16 after the double and a weak answer.** BBA (grids
`probes/opnt-o-1C-1D-*.toml`, the 14-count rows): over the club answer,
three diamonds with four of the other major (2D, or 3D over 3C; with
three of the major it passes); over four of the major, the raise with
four (3H over 2H, invites); over 1S 1NT with their suit held; over 2H
2NT with three hearts and a spade stopper (invites). Ours the same.
Agreement (100 hands each): over 2C 49 → 56, over 2H 34 → 51, over 1S
(after 1H) 31 → 39, over 2C (after 1H) 59 → 65, over 3C 52 → 68.

**5. Strong hands over an overcall of the response.** BBA (grids
`probes/opnj-*.toml`, 120 hands each of 17-21 HCP, unbalanced, with a
new suit; generated by `probes/opener-newsuit-contested_gen.py
--strong`):

| position | BBA | ours before | ours now |
|---|---|---|---|
| `1C P 1D (2H)`, spades | 2S "19 to 21", five clubs (47); X with three-four spades and 15+ (34) | pass | 2S reverse, 19+, game forcing (45 of 120 agree, was 7) |
| `1C P 1D (1S)`, hearts | 2H 19-21 (44); 2S cue 17+ (27); 2NT 17-18 (21) | 2S cue, 3NT, 3D | 2H reverse (45, was 11) |
| `1D P 1S (2C)`, hearts | 2H 19-21 (25); 2NT 17-18 (45); 3D jump (19) | pass | 2H reverse; 2NT (81, was 43) |
| `1C P 1H (1S)`, diamonds | 3D jump 18+ (11); 2NT / 3NT (67) | 2S cue, pass | 3D jump, game forcing; notrump with a stopper (103, was 69) |
| `1C P 1S (2H)`, diamonds | 3D 18+ (20); 2NT / 3NT (56) | pass | 3D, game forcing; notrump (95, was 34) |
| `1C P 1H (2S)`, diamonds | 3D 18+ (27); 3NT (40); X (31) | pass | 3D; notrump (60, was 1) |
| `1D P 1H (1S)`, clubs | 3C jump 18+ (16); 2C 13-17 five-five (7); notrump (59) | pass, 2S | 3C jump; 2C (item 6); notrump (87, was 60) |
| `1D P 1H (2S)`, `1D P 1S (2H)`, clubs | 3C "13 to 19", four clubs, natural, not forcing (78, 51); 3NT | pass | 3C 13-19 with five diamonds (72 and 96, were 0 and 22) |

Ours: a reverse into a major at the two level with 19+ total points and
the minor longer; diamonds over clubs, or clubs over diamonds with a
jump over a one-level overcall, at the three level with 18+; all forcing
to game (`ask=rev`), not with a balanced hand, the minors not with their
suit stopped (BBA bids notrump then), none with three of partner's
major (the support double first). With their suit stopped the 2NT
(17-18) and 3NT (19-21) no longer need a balanced hand, only no suit
longer than six, as BBA (it bids them on 5-4 and 6-3-3-1 hands). After
responder's answer opener bids game: in the major responder raised, 3NT
with their suit held, else five of the minor. BBA's 4NT keycard asks
and 4m slam tries are not built. Still different: BBA's double with
15-21 unbalanced and three-four of the other major over `1C P 1D (2H)`
and `(1S)` (ours: the reverse or notrump), BBA's cue bids with 17-21.

**6. 1D P 1H (1S) 2C**: five clubs and five or more diamonds, 13-17,
not forcing (BBA "13 to 17 total points", 7 of 120 strong and 9 of 160
other hands). Responder: responder-rebids.notes.md.

Two no-rule positions found by the compare and closed: `1D P 1H (2S) 3C
(3S)` (responder: 4C with four clubs, 3NT, else pass) and opener after
partner's 4C there (pass).

**Compare** (2026-11-07, `--par-all`, base = 709fb19, the PR branch with
the first round merged; verdict = the actor's contract errors):

| run | boards changed | actor contract | actor doubling | all errors | distance from par | no rule |
|---|---|---|---|---|---|---|
| 22 matching scenarios, full (11,000) | 13 | -6 (halves -11 / +5, differ) | +27 (agree) | +18 | +21 | 125 → 124 |
| all scenarios `--limit 50` | 6 | +31 (halves +7 / +24, agree) | 0 | +36 | +36 | 241 → 241 |

By item (first differing call; boards too few for halves):

| item | matching | tripwire |
|---|---|---|
| 5: reverses 2H / 2S | +9 on 2, -4 on 1 | +15 on 1 |
| 5: 3D / 3C (18+) | -15 on 2, +2 on 1 | +7, +9, +3 on 3 |
| 5: notrump on unbalanced hands | +4, 0, 0 on 3 | 0 on 1 |
| 5: 3C 13-19 | 0 on 1 | -3 on 1 |
| 3: the 14-count raise 3H | -5 on 1 | none |
| 6: 2C | 0 on 1 | none |

All kept. The two 3D losses are BBA's own first call (Gavin_Transfers
_after_2N_Rebid_Bal 182: BBA stops in 4C over responder's preference,
we go on to 5C, down; _Unb 492: they compete and responder's 3NT goes
down). The 3H raise is BBA's too (Minor_Suit_Opener 190: 3H one down
where 2H made). Single boards; no half shows a loss. vs BBA: matching
errors -5,652 → -5,634, tripwire -7,729 → -7,693. The 14-count 2D was
narrowed (four of the other major, as BBA) after this run; it changed no
board in it.

### Rick's answers (2026-11-07, third round)

- **Item 3 and the 13-19 3C:** Rick asked for example auctions
  (Minor_Suit_Opener 190, GIB_1N5422 13); kept on for now.
- **Responder's 4m after opener's jump shift:** Rick: **"opener JS
  normally sets up a GF. If responder raises 4m some people play that
  passable. many play minorwood where that will be keycard. for our
  default, let's make it forcing."** Built: after the strong new suit in
  competition and after the uncontested jump shift (`ask=js`, every
  minor-opening jump shift in this file) responder's 4m is forcing,
  three or more of the minor with 7+ ("slam interest"; 3m with less when
  there is room). Opener bids 5m without slam values, else 4NT keycard.
  With Minorwood on the card, 4m once the minor is agreed is
  minorwood.bid's ask: not touched.
- **"4: yes"**: BBA's double with 15-18 (HCP; BBA "15 to 21 total
  points") unbalanced over `1C P 1D (1S)` / `(2H)`, three or four of the
  other major, clubs longer (five): built beside the balanced double,
  same responder answers (`ask=minor_x`) and third calls. The reverses
  there now need 19 HCP, or 19 points with six of the minor or five of
  the major (BBA doubles its 17-18 with five clubs and four of the
  major, `probes/opnj-1C-1D-1S.toml`, `-2H.toml`). Agreement with BBA
  over (2H) 45 → 79 of 120, over (1S) 45 → 58.
- **"5: yes"**: the keycard asks after the strong new suit. Responder
  asks (4NT, RKCB on the card) with a fit and 32 between us on opener's
  floor (in the uncontested jump shift a minor needs four cards: opener's
  1C may be three); opener asks after the raise of his major (8+) with
  29 support points between us on responder's floor, and after 4m with
  30. The answers and the rest are rkcb-1430.bid's. BBA's agreement over
  1C P 1D (2H) 2S (P): 48 → 65 of 120.

Before this the uncontested jump shift after a minor opening had no
answers of its own: the generic two-level new-suit block read 1C-1D-2S-3C
as invitational and 4C had no rule (opener passed it). `ask=js` gives it
the same answers as the contested strong new suit (raise, minor
preference or try, my own suit, 3NT with no fit, keycard).

**Compare** (2026-11-07, `--par-all`, base = 01177e6, the branch head):

| run | boards changed | actor contract | actor doubling | all errors | distance from par | no rule |
|---|---|---|---|---|---|---|
| 22 matching scenarios, full (11,000) | 38 | -3 (halves -1 / -2, agree) | +4 | -4 | -1 | 124 → 124 |
| all scenarios `--limit 50` | 49 | +78 (halves +39 / +39, agree) | 0 | +83 | +76 | 241 → 241 |

By first differing call: the keycard ask after the raise -24 on 2
matching boards (Gavin_Transfers_after_2N_Rebid_Unb 466, 499: 6S down
on DD with one keycard missing; BBA stays in 4S) and +13 / +28 on 3
tripwire boards; the minor try 4m against 3NT -5 on 6 matching boards,
+18 / +3 on 3 (and +14 tripwire); the uncontested jump shift's other
answers +9 (3H), +1 (3D); the unbalanced double -10 on 2 and -1 on 2
matching boards, +1 tripwire (Gavin_Transfers_after_2N_Rebid_Weak 201
and _Unb 335: BBA's own double). The matching set's -3 agrees in both
halves but is small against the tripwire's +78; all kept. The 4m try
and the double are the parts that lose: for Rick.

### Rick's answers (2026-11-07, fourth round)

- **"1 yes"**: keep the 4m slam try and the unbalanced double over
  1C P 1D (overcall), the two parts that lost above. Kept as built.
- **"2 yes"**: the keycard thresholds after the strong bids (32 between
  us for responder, 29 / 30 for opener) are accepted.

## With a weak notrump (Rick, 2026-11-07)

Rick's card plays 1NT 14+-17 vulnerable and 11+-14 not (one-nt.notes.md,
"Range qualifiers and the alternate range"). Not vulnerable, a balanced
15-17 now opens a minor, and the rebids had nothing for it: 1♦–1♠ jumped
to 2NT "15-17" (rebids.bid's fallback for a strong-notrump card, where
1NT would be a lie) and 1♦–2♣ had no rule on Basic-Bridge. Asked:
"With a weak notrump, should opener rebid 15-17 balanced as 1NT after
1m–1M, with 2NT for 18–19? What over a 2/1 or a 2♣ response?" Rick:
**"3 yes and after 2/1 a jump to 3NT shows 15-17, 2NT shows 12-14 or
18-19, same as for opening strong 1NT."**

Built, wherever the range in force for opener's seat and vulnerability
tops at 14 or less (`weak_nt`, one-nt.bid; on Rick's card not
vulnerable, never vulnerable):

- **After a one-level response** (every `1x 1y` context, 1♣–1♦ with
  Walsh or up the line, 1♦–1♥/1♠): 1NT shows the balanced hands above
  the range in force up to 17 (`above_weak_nt`: 15-17 opposite 11+-14,
  13-17 opposite 10-12, and the top of the weak range judged out of it,
  a 14 worth 15 against "11+-14", `weak_nt_top_out`), 2NT stays 18-19.
  The 12-14 1NT and the 15-17 2NT fallback stand aside. Partner reads
  the 1NT as 14-17 (a good 14 to 17, as the card writes "14+-17"):
  first built as 15-17 with the good 14 read in by a lower-priority
  rule, it lost -56 against the old rules on the self A/B below, mostly
  from responder pushing to game opposite 14-counts read as 15+; read as
  14-17, -28 there. "Minimum, no fit" (a 12-14 with no other rebid)
  still rebids 1NT as the least lie, read as the rest (moving it below
  the minor's five-card rebid lost -40 more: tried, not kept).
- **After 1♦–2♣**: the jump to 3NT is 15-17 balanced (the good 14 jumps
  too, read as 15-17: a 17 opposite needs the 15 floor for the
  quantitative 4NT), 2NT 12-14 or 18+, forcing to game (responder's scheme after a 2/1, #91, mirrored).
  Over the 2NT responder counts slam on its minimum (6NT with 33, a
  quantitative 4NT with 31: responder-rebids.bid); over responder's
  3NT opener's strong branch bids a quantitative 4NT. The minor's
  "18-21 with six or more" 3NT stands aside there (it made the 3NT read
  15-21 and the slam counts failed). Opener's major 2/1s are unchanged:
  1M–2x–2NT/3NT keep their meanings (the 15-17 with five hearts is a 1M
  opening on either range).
- **In competition**: the cheapest notrump over their overcall of the
  opening (`1x (1y) 1z`, `1x (X) 1z`) and over their overcall of the
  response (`1x P 1z (1y)`: 1NT a good 14 to 17, the jump 18-19 instead
  of BBA's 13-16 / 17-18), and the 1NT answer to a negative double
  (after-interference.bid), all to 17.
- **Responder** counts against opener's shown minimum, a three-point
  range: game with 25 between us, invitational 23-24 (`nt_rebid_*`,
  responder-rebids.bid): opposite 12-14 the old 10 / 11-12 / 13,
  opposite a good 14 to 17 8 / 9-10 / 11. The same for two-way NMF
  and XYZ after 1NT (Rick's card) and NMF (its answers 2NT / 3NT now
  read minimum and maximum of the shown range); the contested 1NT and
  the negative-double answer have their own weak blocks. Unchanged for
  every stock card (tripwire below).

Positions (Rick's nine notrump fields on 21GF-DEFAULT; the same on his
own card, `rickcard/rick.json`, except as noted):

| hand | auction | not vul before | not vul after | vul (unchanged) |
|---|---|---|---|---|
| AJ5.Q74.AJ63.K82 (15) | 1♦–1♠ | 2NT | **1NT** | (opens 1NT) |
| AQ5.K74.AJ63.K82 (17) | 1♦–1♥ | 2NT | **1NT** | (opens 1NT) |
| AQ5.K74.AQ63.K82 (18) | 1♦–1♠ | 2NT | 2NT | 2NT |
| AJ5.Q74.K82.AJ63 (15) | 1♣–1♥ | 2NT | **1NT** | (opens 1NT) |
| AQ5.K74.K82.AQ63 (18) | 1♣–1♥ | 2NT | 2NT | 2NT |
| AJ5.Q74.AJ63.K82 (15) | 1♦–2♣ | 3NT (Rick's card: no rule, pass) | **3NT** 15-17 | (opens 1NT) |
| AQ5.K74.AQ63.K82 (18) | 1♦–2♣ | 3NT | **2NT** | 3NT 18-19 |
| KJ5.QT4.AJT3.K82 (14, two tens) | 1♦–2♣ | 2NT | **3NT** | (opens 1NT) |
| KJ5.Q74.A963.K82 (13) | 1♦–2♣ | | (opens 1NT) | 2NT 12-14 |
| responder KJ64.Q73.82.Q642 (8) | 1♦–1♠–1NT | P | P | P |
| responder KJ64.K73.82.Q642 (9) | 1♦–1♠–1NT | P | **2♣** NMF (Rick's card: 2♣ xyNT relay) | P |
| responder KJ64.K73.K2.Q642 (12) | 1♦–1♠–1NT | 2♣ NMF (Rick's card: 2♣ relay) | 2♣ NMF (Rick's card: **3NT**) | 2♣ |
| responder KQ4.Q73.K2.AQJ62 (17) | 1♦–2♣–3NT | 6NT | **4NT** | 6NT |
| responder KQ4.J73.K2.AJ642 (14) | 1♦–2♣–3NT | 4NT | **P** | 4NT |

Measured (2026-11-07). Tripwire: `compare --limit 50`, all 342
scenarios (17,105 boards), base 45dde97 (this branch's parent) against
this change: **0 auctions changed** (the Precision 13-15 card is not a
weak notrump by this test, max 15; counting responder's invitation on
opener's maximum had changed Weak_NT_11-16 board 30, so the counts read
the minimum only). Self A/B of Rick's nine notrump fields for
North-South (`--ns-set`, all 500 boards of Basic_What_To_Open,
Basic_Minor, Basic_NT, Basic_Openers_Rebid, 1C_WalshStyle,
Minor_Suit_Opener, Open_and_Rebid, 1m_1x_2m, New_Minor_Forcing,
3N_Rebid_by_Opener; base the plain 15-17), actor's contract errors:

| run | boards changed | actor contract (halves) | z |
|---|---|---|---|
| 15-17 → Rick's fields, old rules (45dde97) | 1,111 | -189 (-68 / -121) | -1.5 |
| 15-17 → Rick's fields, these rules | 1,233 | -228 (-96 / -132) | -1.9 |
| old rules → these rules, Rick's fields | 286 | **-39** (-28 / -11) | -0.7, neutral |
| the same, the four scenarios of one-nt.notes.md | 153 | +15 (-20 / +35) | |

By first differing call (old → new): 1♦–2♣ now answered +43 (P or 2♦
→ 3NT, 13 boards), 1♣–1♦–1♥ → 1NT +16 and other rebid changes about
+30; against them the 15-17 1NT instead of a 1♠ bid up the line with
four spades after 1♣–1♦ (Walsh, -16 on 28), 1NT instead of 2NT -15 on
25, and responder's game and invitation over the 1NT about -55 on 40
(on double dummy a 25-count 3NT opposite 14-17 goes down more often
than it makes on these boards). The weak notrump itself (1N → 1♦ on
the 15-17 hands that no longer open 1NT) is still the large cost of the
card: -84 on 159 boards against the plain 15-17 (it was -136 with the
old rebids). Neutral by the verdict; built as Rick ruled.

Gaps: Checkback and Roudi after the 1NT rebid keep their 12-14
thresholds (neither is on Rick's card); inverted minors' 2NT 12-14 /
3NT 18-19 and Transfer Walsh's rebids are untouched; on Rick's own card
a vulnerable 1♦–2♣ with a hand judged out of 14+-17 (a 17 worth 18) still
has no rule, as before.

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

- Opener after partner's signoff (`asked signoff`): `suit_points<=15`,
  the tries' floor (GIB 12-15 total after 1♠ 1N 2♦ 2♠; 11-14 HCP after
  1♦ 1♥ 1♠ 1N). Points and HCP open tops 1,061 + 792 call-boards -> 0;
  GIB's length inferences there (no three-card heart preference, etc.)
  are left.
- Opener after partner's free bid and RHO's call, 1x (*) 1z (*): 15
  declarer points, the minimum rebids' top (GIB 12-14). 1,447 -> 0 in
  points; length differences left.
- Opener after 1x (*) P (*): the one-level openings' new points top
  (base.bid) already closes it (4,630 -> 891, lengths only).
- Opener after 1x (*) P (*), second pass (2026-11-26, the top 20,000
  positions): the 22 of the opening was still GIB's 12-17 by five
  ("pts open-top" at 1D (2C) P (P), 1D (1H) P (2D), and carried on to
  1D P P (1H) P (1S) P (P)). The pass is now read as at most 17
  declarer points: opener's stronger hands have the reopening double
  (16+ short in their suit), 2NT 18-19, a five-card suit from 14 and
  the six-card rebid to 18; an 18+ hand with none of those passes by
  the unread fallback. Measured (top 20,000, 2026-11-26): the open top (1,429 call-boards) closed; the first run also capped the pass over a balancing double (1x P P (X) P), 7,295 call-boards narrower than GIB's 12-22, so that pass is left uncapped.
- Opener declining responder's minor invitation (`asked invite(m)`,
  1S 1N 2C 3C P): at most 17 declarer points (GIB 12-16). 18 HCP bids
  5m, a balanced 14+ 3NT; an unbalanced hand short of 18 HCP still
  declines, by the unread pass. Measured: 857 call-boards with an open top -> 0.
- Left (2026-11-26), with the calls they need: GIB reads 8- total
  points for a defender's pass in the pass-out seat after their part
  score (1S P 2S P P P, 1N P 2D P 2H P P P; about 11,500 call-boards of
  competitive/advances.bid "No further bid"). That pass ends the
  auction, nobody reads it, and we have no balancing rule over their
  fit (total-tricks.notes.md: BBA's balancing there lost on the errors
  yardstick, 2026-10-02), so our top is the earlier pass's (16 or 20).
  The fourth seat after 1M P 1NT (2,080) has no overcall or double at
  all (overcalls.bid covers 1x P 1y only), and advancer over their
  raise of partner's double (1S X 2S/2NT/3S) has no four-card major or
  game bid: tops there need those calls first.

## Shape after a pass of a known auction (GIB tree, 2026-11-26)

At 1♦ 1♥ 1♠ 1N P (and 1♣ 1♥ 1♠ 1N P) we read opener with ♥0-4 and
♣0-4 where GIB says ♥2-3, ♣2-6 (2,054 call-boards on the pass, 2,019
on the 1♠ rebid itself). The engine carries the earlier calls' shape;
the gap was in the rule: the 1♠ rebid's "four hearts: raise first" was
a `when`, which partner does not read (docs/CONTRACT.md: `when` only
for what is not promised). It is now a `shows`; no hand bids
differently. After 1♦ 1♥ 1♠ 1N P opener reads ♠4 ♥0-3 ♦4-5 ♣1-4.
Measured (top 20,000): the 1S rebid's diamond and heart limits (1,208 call-boards each on 1D-1H-1S) -> 0; the later pass's diamond floor 1,240 -> 903. The spade top (ours 4-5, GIB 4+) is a licence difference.

Left as the licence: GIB's two or more clubs there (GIB rebids 2♦ with
4=3=5=1; we pass 1NT with it) and the four-card diamond floor of
1♦ 1♥ 2♣ 2♦ P (we open 1♦ with four-four in the minors).

## The long hand counts its own points (Rick, 2026-11-25)

Rick (2026-11-25): support points (HCP plus shortness) belong to the hand with the shorter trumps, the one raising; the hand with the long trumps counts its own points, HCP plus length (`hcp+length_points`, the engine's "decl"). The long trump hand counting support points "isn't normally done" (engine repo docs/BIDDING-MODEL.md, 3.3).

- After 1M-2M opener's ladder is GIB's: pass up to 15, invite (3M, the
  tries) with 16-17, game with 18 (GIB's tree after 1♠-2♠ and 1♥-2♥: pass
  12-15, 3M and the tries 16-17, 4M 18-22 total points). Before, 16 / 17-18
  / 19 support points. Opposite a raise that can hold 11-12 (no limit
  raise on the card) the invitation still starts at 15.
- After 1M-3M: accept with 15, decline with 14 or less (GIB: 4M 15-20,
  pass 12-13). The number stayed.
- Over interference (1x (*) 2x): the uncontested ladder, 15 / 16-17 / 18
  (GIB: after 1♠-2♥-2♠ 3♠ 16-18 and 4♠ 17-22; after 1♠-X-2♠ 4♠ from 19).
  After the preemptive 1x (*) 3x game from 18 (GIB after 1♠-2♥-3♠: 4♠
  18-22); after the cheap 1x (2y) 3x game from 17, as before.
- BBA style's "16 with shape" (4M) and "16, no shape" (3M) were written
  with tp(M); they are `shortest<=1` and `shortest>=2`, the same hands.
- Left in support points: the minor raises (1♣ may be three cards
  opposite five), opener raising responder's suit (four opposite four),
  the major invitation answered after a raise (`partner.tp(M).min>=10`,
  four-four), the keycard ask after responder raised opener's strong
  suit.
- Tests moved: `1S P 3S P` with AK432.J.T62.AJ42 (13 HCP and a
  singleton, 14 with length) now declines.

## Second calls in competition, the opener's side (2026-11-27)

Rick ("go", 2026-11-27): the missing second calls first, at the bottom;
the Brill problem boards F1 and F14 (rusty-bidding-bot
`docs/reviews/2026-11-27-brill-gaps.md`). Here, after their takeout
double and partner's answer:

| board | hand | auction | before | now | field |
|---|---|---|---|---|---|
| 2026-11-18 MP-strong 2 | K4.AQ7.AKJT42.J7 | 1D (X) 1N (P) | P | 3NT | 3NT 11/21 |
| 2026-11-16 MP-strong 8 | AKJ9653.A2.Q9.A9 | 1S (X) P (3C) | P | 3S | 3S 8, 4S 7 |
| 2026-11-10 MP 3 | 4.AQT9.KJT32.KT4 | 1D (X) 1H (2S) | 4H | 4H | 3H 16/19 |
| 2026-10-18 MP 6 | Q5.8653.AKT43.A3 | 1D (X) 2S (P) | 3D | 3D | P 10/14 |
| 2026-10-10 IMP-strong 3 | AQT2.AJ543.T4.KJ | 1H (P) 2H (X) | 3H | 3H | P 7/10 |

- **1D (X) 1N**: 3NT with 18+ and a long minor (partner's 1NT over the
  double is 6-9; GIB's tree 3N 18-21).
- **1S (X) P (3C)**: the free six-card rebid had a top of 18 suit points;
  above it no rule bid. No top now (GIB's tree 3S 15-22 total points).
- **1D (X) 1H (2S)**: tried, 3z for the 16-18 when their bid makes 3z the
  cheapest raise. It lost (below), so the 16-18 still jumps to game and
  the board stays 4H; 3z there is now read as up to 18, inviting.
- **1D (X) 2S (P)**: not the rules. Brill's 2S is weak (6+ spades, 6-9),
  and the Brill card does not set `vs_to_double.jump_shift=weak`, so we
  read it as a fit-showing jump. With the setting opener passes. A card
  change in rusty-bidding-bot, for Rick.
- **1H (P) 2H (X)**: unchanged. 3H with 16 total points is GIB's own
  range (3H 16-17 total points, a game try); the field's pass is judgment.

**The measurement**: 100,000 random deals (rusty-bidding-bot
`.rbb-cache/random/pbs`, 21GF), base pack `bottom-review`, the opener's
contract errors (errors_diff.py VERDICT), with after-interference.bid's
changes: +532 IMPs over 628 changed boards (+0.85 a board; halves +198 /
+334, agree); all errors +936, distance from par +487. By rule here:
- the open-top six-card rebid after partner's pass: +47 (the 19+ major
  jumping to game instead: -87 against it);
- 3z read as the invitation where it is the cheapest raise: +52
  (partner accepts with a maximum);
- 3z with the 16-18 itself: -65, dropped (it jumps to game as before).

## Opener after 1M-1NT-2NT and responder's three-level bid (Rick, 2026-11-27)

Game forcing (responder-rebids.notes.md). Opener bids 4M over 3M, raises
a natural three-level major with three, and otherwise bids 3NT, which
is also the answer to a call no rule reads. Brill 2026-11-24 MP-strong
b6 (AK763.43.K63.AKQ over Brill's 3H): 3NT, where we passed.

## Holes from the call grid: opener's answers (2026-11-28)

- Over responder's forcing new suit after opener's rebid (1D-1S-2D-2H):
  three of responder's suit, then four of the new suit, then 2NT (a
  balanced minimum) or 3NT (a balanced 15+), else more of opener's suit.
- Over 1C-1D-2NT-3M: four of the major with four, else 3NT.
- After a 2/1, opener's rebid and responder's new suit: support for
  responder's first suit, a raise of a new major, 3NT, more of opener's
  suit.
- Opener's jump shift after a two-over-one (1S-2C-3H, 1H-2C-3D): five of
  each, 15+ HCP, the ace or king in both suits (GIB "5+ H, 5+ S, 15-21,
  KQ in each, forcing to 3NT"); responder shows three of opener's major,
  four of the new major, else 3NT.

## Par test: the long-hand thresholds of 71ad51d (2026-12-02)
BIDDING-MODEL §8 item 7. 71ad51d moved opener's ladder after a raise of his major to GIB's numbers when the count became HCP plus length: pass up to 15, invite 16-17, game 18 (uncontested 1M-2M, the competitive 1x (*) 2x (*) ladder, 4M after their call and our jump raise, maximal doubles, game tries' `try_values`). The variant keeps the count and restores the old numbers, one point higher: 16 / 17-18 / 19 (local branch `par7`, df74bac, from bottom-review 541067b). 100k random deals, 662 boards changed: the acting side's contract errors **−319 IMPs** (halves −37 / −282, agree), distance from par −621 (−200 / −421). **GIB's numbers stay.**

## Opener after a strong jump shift over a minor (2026-12-02)

Until now opener had no rebid after 1C-2D/2H/2S or 1D-2H/2S (non-Soloway
cards): the only candidates were base.bid's forced-game 3NT, read by
partner as the 18-21 six-card 3NT, and the slam-entry raise. Responder
then jumped to 6NT on 15-16. In the BEN checkpoint (10,000 Pavlicek
boards, Rusty on 21GF-GIB against BEN GIB-BBO), the auction 1m-2y-3NT-6NT
was most of the 63 jump-shift boards that differed in the first four
calls: -187 IMPs in Rusty's contract errors.

The new rebids are natural, at the cheapest level: a four-card side suit,
the minor with six, 2NT with no fit (and no better call), 3NT 18-19
balanced. Raises are unchanged: 3y with slam interest (slam-entry.bid),
the jump to game with a minimum (fast arrival). Self-play on the 86
jump-shift boards, both sides 21GF-GIB: 79 auctions change, +122 IMPs
closer to par. On 100,000 random deals, with the cue-raise change
(e5664ee): 1,268 boards changed, the actor's contract errors +2,143 IMPs
(halves +1,148 / +995, agree), distance from par +1,597. Left for the slam work: responder now often stops in 3NT
after opener's natural rebid with slam values (5517, 6564, 8311 in the
checkpoint), which is responder's slam judgment, not this rebid.

Soloway cards (Basic-Bridge, 21GF-DEFAULT) keep soloway.bid's
continuations. GIB on BBO plays Soloway; 21GF-GIB has it off (BEN's
GIB-BBO card explains its jumps as Soloway). A card question for Rick.

## Grid round and Brill gaps (2026-12-02)

- 1m–2NT–3m: a minimum with six of the minor plays three of it (GIB: 6+ clubs, 11-12).
- 1M–3m (invitational jump shift)–3M: a minimum with six of the major and a singleton in responder's suit, to play.
- Opener's second suit after their balancing double, at the one level only: five-four, 14+ suit points. The two-level version over a double, 1NT or an overcall (F5: Brill's field 2D 12 of 19, 2H 10 of 20, 2C 3 of 7) lost about 220 IMPs on the opener's contract errors on 100,000 random deals (2026-12-02), so opener still passes there: par over the field.
- Not the Walsh 1NT rebid on the Brill system: 1♣–1♦ with a four-card major bids it (F17: Brill's field 1H 19 of 20). Other cards keep Walsh.
- 1x (1y) 1♥ (P): 1♠ with four, before the 1NT rebid, on the Brill system and GIB's style (F17: field 1S 19 of 24; GIB's tree 1S). Other cards keep BBA's 1NT (rebids.test, Basic-Bridge).
- Not done: 1x P P 1y 1NT with a 20-count that isn't balanced (F5, 1 board); raising a free 1♠ with three (F17): our free 1♠ shows four, Brill's five.
## The Brill card's 1M-1NT-2NT (2026-12-02, brill-conv)

On the Brill card (`general.system = brill`) opener's 2NT after 1♥/1♠-1NT is 17-18 HCP with exactly five of the major (Brill: "Invitational", `hcp >= 17 and hcp <= 18 and Ma == 5`), not 18-19 balanced; 19 bids 3NT. Over responder's artificial good raise (3♦ over 1♥, 3♥ over 1♠) opener shows the bottom (17: 3♥ / 4♠) or the top (18: 4♥ / 3♠, slam interest); over 3♣ (six diamonds) 3♦ is the minimum. Over 1♠-1NT-2NT-3♦ (five hearts) opener raises to 4♥ with three, else 3NT. Responder's side is in responder-rebids.notes.md. The older Brill test (2026-11-24 MP-strong b6, 19 HCP opposite Brill's 3♥) now expects 3♠: the 3♥ is the three-card raise.

## Opener's six-card major over the invitational jump shift (2026-12-02, rebal-placement)

Over 1M-3m (10-12, six of the minor, at most two of the major), 14+ with six of the major and a singleton or void in the minor bids 4M, not 3NT (rusty-bidding-bot BIDDING-MODEL 3.12: the six-card major before notrump). On 100,000 random deals, 1S-3D 3NT -> 4S +62 IMPs of opener's contract errors on 18 boards, 1S-3C -21 on 10 (6-1 fits): kept as one principle for both minors, the clubs sample is small. Responder's half is in responder-rebids.notes.md.

## Game thresholds (rebalance step 2, 2026-12-02, rebal-games)
Opener's game decisions after a raise of his major were a point too high at double dummy. Analysis of the 100k random deals (base pack 07028bb, `bcc-worktrees/rebal-games-runs/`, scripts `games.py`, `fit.py`, `gfit2.py`, `m2fit.py`): uncontested, a major-suit game pays from about 22 combined HCP, and we bid it only 41% at 22 and 62% at 23. The biggest single leak was opener passing the limit raise: 1M-3M passed lost ~640 IMPs (side IMPs) for want of 4M, and opener with 14 points made 4M 57% of the time (EV +2.6 IMPs a board). Notrump is the other way: 3NT on 23 combined HCP makes 22% and we bid it 42%, but the losses spread over many auctions (no group worse than −74 IMPs), so it is left alone.

Built (the count stays HCP plus length, Rick 2026-11-25):
- 1M-3M: opener accepts from 14 (was 15). Bergen's limit raise already said 14.
- 1M-2M and the competitive single raise (1x (*) 2x (*) after their call): game from 17 (was 18), invite or try with 16 (16-17 before), pass up to 15. `try_values` is 16.
- Responder after a short-suit or help-suit try: accepts from 9 support points (10), or 7 with help in the try suit (8); asks where the shortness is with 7-8 (7-9).

Variants on 100k random deals against `rebal-placement-runs/f8c51b6.json` (the acting side's contract errors, halves; distance from par):
| variant | boards | contract errors | halves | par |
|---|---|---|---|---|
| V1 1M-3M accept 14 | 242 | +435 | +344 / +91 | +502 |
| V1t accept by tp(M)>=14 (shortness) | 462 | +481 | +305 / +176 | +643 |
| V2 V1 + 1M-2M game 17, try 16 | 435 | +555 | +444 / +111 | +633 |
| V3 V2 + try answers 9 / 7 with help | 462 | +583 | +442 / +141 | +673 |
| V4 V1 + 1M-2M game 17 only with shortness | 365 | +512 | +406 / +106 | +578 |
| V5 V4 + try answers | 395 | +540 | +404 / +136 | +622 |
| **V6 V3 + competitive raise game 17** | 577 | **+791** | +571 / +220 | +929 |

V6 is built. The par test of 71ad51d (above) went the other way, one point higher, and lost 319: the same direction.

Open for Rick: shortness for the long hand. Counting opener's singleton or void (tp(M)>=14 opposite the limit raise) gained a little more (+481 against +435) on twice as many boards; the side-IMP figure (+943 against +638) says the extra games are break-even once a failing game is taken as doubled. Kept to HCP plus length, as ruled.

## Opener's free six-card rebid at the three level (rebalance step 3, 2026-12-02)

`after 1x (*) P (*)`, partner silent and they bid: the rebid of a
six-card suit with 13+ suit points lost at the three level over their
natural bid. Static double dummy (rebid against passing their contract,
cue bids of our suit and notrump left out): six cards -3.4 to -4.3 a
board at 13-14, -1 to -2 at 15-16, even at 17+; seven cards not
vulnerable +1.4 to +2.1; at the two level 13+ gained not vulnerable and
vulnerable only from 15. Now: two level 13+ (15+ vulnerable); a free
three-level rebid needs seven cards (15+ vulnerable) or six with 17+ not
vulnerable; the reopening seat, their cue bid of our suit and their
four-level bid keep the old 13+ rebid.

Measured (100k random deals, acting side's contract errors):
- the coarse first cut (V2, 17+ not vulnerable at the three level):
  **+919** (halves +295 / +624), doubling -643, par +23;
- seven cards and the cue-bid exception (V2b): +154 more (halves +96 /
  +58);
- **the doubling loss:** -724 of it is boards where we used to play our
  own contract undoubled and now let theirs go down undoubled (a
  penalty double we no longer convert, step 5's business); only -60 is
  their doubles of contracts we no longer reach. Where their bid was at
  the four level both columns lost (contract -75, doubling -140), so the
  old rebid stays there (V2d). A first gate on our four-level rebid
  (V2c) hit the wrong boards: -395.

## 3NT with a known eight-card major fit (2026-12-06)

See responder-rebids.notes.md, the section of the same name: the 3NT here now leaves a known 8-card major fit to 4M (two opposite six is the fit over the invitational jump shift and after responder's 3M).


## The Brill card's Lawrence extras (2026-12-06)

The Brill card plays `two_over_one:rebid_style = lawrence` (Brill:
1S-2H-3C 4+ clubs and 15+ total points, 1S-2D-3C 14+ HCP; a minimum
rebids 2S, five or more and any strength; rusty-bidding-bot
docs/reviews/2026-12-06-brill-card-for-thorvald.md item 7). Our new suit
at the three level read `suit_points>=16`, about 16 HCP with five-four:
two points above Brill. The floor is now
`tuning.rebids.two_over_one.new_suit_extras_min` (16; brill 14, about 14
HCP with five-four, matching both of Brill's floors). Other cards
unchanged. Not changed: Brill's 2NT is 12-14 balanced, ours balanced
with the unbid suits stopped up to 17.

## The Law's compete read as opener's game (2026-12-06)

Opener's 4M "19+" after partner signs off, 4x "17+" after a raise over
their call and 4x "18+" after a jump raise over their call also read
the Law's compete to four (`lott_live`, `lott_four`, total-tricks.bid):
over their bid that call is to play, weak or strong. The game tries and
the 3x invitation do not read the three-level compete: that made the
try ambiguous and lost the acceptances. Measurement and the held-out
variants: total-tricks.notes.md, "Read as opener's game".

## A rebid that does not raise denies four of responder's suit (2026-12-07)

1H-1S-2H read 0-5 spades. With four spades opener raises at some level
(2S to 15 support points, 3S 16-18, 4S 19+), so 2H denies four, but the
automatic denial of each raise is a disjunction on support points
("fewer than four spades or more than 15") that the range summary cannot
collapse. The same gap was in 1m-1M-2m, the two-level new suits
(1D-1S-2C, 1H-1S-2D), the reverses and jump shifts (1C-1S-2D, 1D-1S-2H,
1C-1H-3D), and the contested blocks (1D (1H) 1S (P) 2D, 1D (X) 1H (P)
2D, a new suit there). Each of those rules now says `denies y>=4`
(`z>=4` in the contested blocks): reading only, no call of opener's
changes (the rules' `shows` and descriptiveness are untouched; a first
try put `y<=3` in `shows`, which raised the one-level new suit's
descriptiveness above 1NT's and moved a call, rebids.test:99). Where a
reverse outranks the raise, opener with four of responder's suit is
0-4-4-5 with a void and 19+ support points, which bids 4M (priority 1),
so the denial stays sound. Now 1H-1S-2H reads 0-3 spades, 1C-1H-2C 0-3
hearts, 1D-1S-2C 0-3 spades. (GIB's tree agrees: "3- !S" on 2C, 2D
after 1D-1S.)

**Measured (rbb 374ba1b, against bottom-review 4efb510):** bid test
3,936 pass (one new case: random deal 3694). 100,000 random deals
(Random_Pavlicek_21GF, EW `preempts.vul_one_honour=true`): 20 boards
changed, all the same position, opener's reverse or new suit then 3NT,
which responder with four hearts now takes to 4H (the heart fit is
known once opener has denied four spades); the acting side's
p-weighted contract errors +127.9 IMPs (+6.40 a board; halves +76.0 /
+51.9, agree), distance from par +125. Scenario tripwire
(`compare --limit 50`, all scenarios): 3 boards changed, the same
position, +9.0 (halves agree). The 10k BEN match (21GF-GIB, meanings):
identical to the base, -1.168 a board both. Adopted.
## Walsh style: 1m-1H-1NT may hide four spades (card setting, 2026-12-07)
`bidding_conventions/walsh:one_nt_hides_spades` (a treatment of Walsh,
off by default). With it on and Walsh on, opener's balanced 12-14 rebids
1NT over 1H even with four spades (`define hides_sp`; the 1S rule's
`when` steps aside for that hand), so partner reads 1NT as 0-4 spades
(the denial of 1S carries the `when`), and 1S is an unbalanced hand or
one outside the 1NT range. With a weak notrump nothing changes.
Responder finds the 4-4 spade fit through New Minor Forcing: the ask
also takes four of each major, opener answers 2S with four spades and
at most two hearts, and responder invites or bids game in spades with
four (new-minor-forcing.bid). Checkback, two-way NMF and XYZ cards are
not taught the spade answer yet: on those cards the setting hides the
fit (question for Rick below).
**Who plays it.** No stock robot: BBA with Walsh on (Basic-Bridge) bid
1S with four spades on all 40 balanced 12-14 hands of
`walsh1n-1C-1H-Basic-Bridge` (4=3=3=3 17, 4=3=2=4 9, 4=2=3=4 6, 4=2=2=5
8); GIB's tree reads 1C-P-1H-P-1N as 2-3 spades; Brill ranks 1S (priority
95) above its 1NT (80) and its 1NT denies the natural 1S (`/explain`,
cache). So the setting is on for no card; the stock cards and the
default card are unchanged.
**Default unchanged (checked, rbb 374ba1b against bottom-review
4efb510):** 100,000 random deals (Random_Pavlicek_21GF, EW
`preempts.vul_one_honour=true`) and `compare --limit 50` over every
scenario: no auction changed. bid test passes with the new cases.
**With the setting on (both sides, Walsh on for both runs, 100,000
random deals):** 973 boards changed (487 even, 486 odd), nearly all
1m-1H-1NT instead of 1S (784) and responder's New Minor Forcing ask
with four of each major. The acting side's p-weighted contract errors
+120.0 IMPs (+0.12 a board; halves +70.8 / +49.2, agree), +129 taken as
doubled, distance from par +123. BEN match with it on (21GF-GIB):
-1.168 a board, total -11,678 against -11,680 with it off: even (205 new BEN positions, a handful of boards). So it pays on random deals, but no robot plays it and the
default card is Rick's to change: off everywhere for now.
Question for Rick: turn it on for the default card (or a robot card),
given the gain? (Walsh itself is off on 21GF-DEFAULT's .bbsa; the
setting needs Walsh on.)

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 28 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.
- 48 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Game after partner's signoff: a strength band (2026-12-11)

Brill daily 2026-12-10, IMP strongest-hand, board 4 (all vul, dealer W):
P P 1♣ X P 3♠ P, South A63.AKJ9852.Q5.K. North's 3♠ (Brill: "5+
spades, 12-14 spade points") was read by total-tricks.bid as the Law's
compete, 5-6 HCP and six spades, `ask=signoff`. South's game cuts in
`when asked signoff, !partner.opened` were `suit_points>=19`, the read
pass `suit_points<=15`; no try was left below 3♠, so South's 18 suit
points fell into the gap and passed by the unread fallback. NS make
eleven tricks in ♠, ♥ or NT, par 5NT=, 28 of 30 tables bid game; about
11 IMPs lost.

The two 4M cuts are now strength bands against partner's likely floor
(Rick: primitives, not named values): the own six-card suit by
`strength(hcp+length_points, hcp) >= game`, a fit by
`strength(tp(M), hcp) >= game`. Against the usual signoff floor of 6
HCP the own-suit cut is 19 HCP plus length, a point lower than the old
19 suit points for a six-card suit and a point and a half lower for a
seven-card suit; the fit counts shortness. The read pass stays
`suit_points<=15`: a 16-18 hand that the tries do not fit and that is
not game still passes by the fallback (an open question: whether that
pass should be read as "not game" instead). The reading of 3♠ after a
takeout double is fixed separately (takeout-double.notes.md).

## Fast arrival over a game-forcing 2♥ (Rick, 2026-12-14)

1♠-2♥ in a game force: 4♥ is the minimum with no slam interest, 3♥ the
raise with extra values, the slam try (Grant and Rodwell, "Two Over One
Game Force"; Rick 2026-12-14). Before, 3♥ was any raise and 4♥ "game
raise, 14-17 suit points", the opposite. The cut is 16 support points
(`tuning.rebids.two_over_one.raise_slam_interest.support_points_min`):
opener is the short-trump hand. The generic "raise, 4+" 3x is off there
(`!(we.gf, x is H)`), so 3♥ reads one way. Opener's splinters (4♣/4♦,
splinters.bid) and the six-card 2♠/3♠ rebids still come first. A 2♥
that forces one round keeps the old pair. GIB's tree: 4♥ "balanced
minimum, no minor control", 12-15 total; 3♥ 12-22. responder-rebids.notes.md
has the whole design and the measurements.

## The primitive for the 1S-2H cut (Rick 2026-12-14)

`minimum(tp(H))` (rusty-bidding-bot #183: support points in the bottom
40%, rounded up, of the likely total-points range shown) replaces the
tuning value 16: a 1S opener (likely 12-19) is a minimum at 15 or less,
the old cut. Measured with the #183 binary against bottom-review
4b0c704 on the 2,000 fast-arrival deals and the tripwire: no board
changes (the migration is call for call). The first version, the bottom
third (14 or less), lost -65.1 (halves -37.0 / -28.1, agree): the
15-support-point openers tried with 3H and responder drove on over the
narrower 4H. Rounding the third up gave the same 14 and the same loss.

## The three-card raise before a least lie; least lies accepted by design (Rick, 2026-12-14)

Thorvald's round robin 2026-12, board 4: W's 2C on J98.KQJ6.J7.KJ98 after
1C (1D) 1S (P) was the least lie ("Rebids {x}", priority -6), read by the
5+ rules (-1/-4) and announced as five clubs. Rick chose: raise partner's
freely bid major with three before a four-card minor rebid. The new rule
(opener's block after a one-level free bid and their pass) shares the
four-card raise's priority 0, so partner reads the raise as three or
more, and needs no five of opener's own suit. The ruling of 2026-10-09
stands: a minor's rebid shows 5+. **Every other least lie is accepted by
design** (Rick, 2026-12-14): a call made by a fallback with nothing
better to say is read by the rule it imitates, as the five-card major
rebid read as six already is (2026-10-16).

Measured (targeted, `errors_diff.py`, merge base 99fe8df vs this branch,
`compare --par-all`), 1,000 deals each from `rbb select`: N 11-15 with
three of the major S bids freely over E's overcall and four of a minor.

| Pool | Card | Changed | VERDICT | per changed board | per population board | halves |
|---|---|---|---|---|---|---|
| spades | 21GF-DEFAULT | 29 | +54.3 | +1.87 | +0.054 | +26.2 / +28.1 agree |
| hearts | 21GF-DEFAULT | 21 | +17.6 | +0.84 | +0.018 | +10.8 / +6.7 agree |
| spades | Brill-GIB-BBO | 32 | +65.5 | +2.05 | +0.066 | +29.3 / +36.2 agree |
| hearts | Brill-GIB-BBO | 18 | +3.5 | +0.20 | +0.004 | -3.2 / +6.7 differ |

## The minimum notrump rebids read the card's opening floor (Rick, 2026-12-14; held for a decision)

Round robin 2026-12, board 16: N's 1NT rebid on J85.K43.AT953.K3 (11
HCP, a 5-3-3-2 opening on the normal 12-total-point floor) was made by
the "Minimum, no fit" fallback and read by the 1NT rebid as 12-14. Rick
chose (option a): the floor follows the card's own opening floor. The
uncontested minimum notrump rebids (1NT 12-14 and 12-13, the Walsh
12-17, the 2NT over a two-level response, `hides_sp`) show
`hcp+length_points>=min_open` (general.min_hcp_open, 12 total points)
instead of `tuning.rebids.opener.rebid.band.hcp_min` (12 HCP): the
board's 1NT reads 11-14. Kept: the contested 1NT rebids keep the tuning
floor (the wider floor made the stopper 1NT less descriptive than a
one-level suit: rebids.test, 1C 1D 1H P); below the old floor opposite a
passed hand the 1NT gives way to the pass (Rick 2026-12-11,
`nt_min_rebid`, a hand condition).

Measured (merge base 99fe8df, `errors_diff.py`, 2,000 deals a pool):
- N 10-11 HCP 5-3-3-2, S 5-12: 83 changed, +42.0 (+0.51 per changed
  board, +0.021 per board, halves +33.7 / +8.3 agree), the same on
  21GF-GIB and Brill-GIB-BBO.
- N 11-14 balanced, S 9-13 (responder after every 1NT rebid): 21GF-GIB
  255 changed, -110.9 (-0.44 per changed board, -0.055 per board,
  halves -1.4 / -109.5 agree); 21GF-DEFAULT 245 changed, -82.0 (-0.33,
  -0.041, halves +6.6 / -88.5 differ). Opener read from 11, responder
  invites where he bid game: `P 1N P: 3N -> 2N` -109 on 54 boards,
  `P 2S P: 4S -> 3S` -60 on 19.
- Five responder-rebid `.test` cases change the same way (fit.test:15,
  responder-rebids.test:11, 114, 115, 480) and are left failing here.

Below Rick's -0.1 line: held. Options: responder's game cuts read the
1NT rebid's likely range rather than its floor; or the floor change on
the light-opening cards only.

**Second round (Rick, 2026-12-14: option a, responder's cuts must not
lose).** responder-rebids.bid's 1NT-rebid cuts (`nt_rebid_*`, the 3M/4M
raises) read opener at the nominal floor for the call,
`t_nt_rebid_floor` (12), never below his honest floor: points +
max(partner.hcp.min, 12), written out with released terms. #183's
`minimum(tp(x))` / `maximum(tp(x))` do not fit here: they place the
caller's own hand in its own range, not partner's. Four of the five
responder tests pass again. Measured with rbb main 46d5824, merge base
4b6ec07, 2,000 deals a pool:

| Pool | Card | Changed | VERDICT | per changed | per board | halves |
|---|---|---|---|---|---|---|
| N 10-11 5-3-3-2 | 21GF-GIB | 50 | +6.5 | +0.13 | +0.003 | -1.6 / +8.1 differ |
| N 10-11 5-3-3-2 | 21GF-DEFAULT | 49 | +12.5 | +0.26 | +0.006 | +4.4 / +8.1 agree |
| N 11-14 bal., S 9-13 | 21GF-GIB | 120 | -27.6 | -0.23 | -0.014 | +27.8 / -55.4 differ |
| N 11-14 bal., S 9-13 | 21GF-DEFAULT | 118 | -29.6 | -0.25 | -0.015 | +27.8 / -57.4 differ |

The `3N -> 2N` loss is gone. What remains runs through `strength(...)`'s
*likely* floor, which the engine put at 13 for the 12-14 reading and puts
at 12 for 11-14 (a nominal 12 cannot restore a 13): new-minor-forcing.bid's
game cuts after 1x-1S-1NT-2m-2S (`P 2S P: 4S -> 3S`, -60 on 19 boards)
and fit.bid's `fit_game_values` (responder-rebids.test:114 still
invites, left failing). No halves-agreeing loss.

**Ruling (Rick, 2026-12-14, option c): accepted as is.** The minimum
1NT rebid reads 11-14 honestly (the card's opening floor). Responder's
1NT-rebid cuts keep the nominal 12 floor (`t_nt_rebid_floor`). The NMF
loss through `strength(...)`'s likely floor (`1x-1S-1NT-2m-2S: 4S -> 3S`,
-60 on 19 boards) is accepted, and responder-rebids.test:114 now
expects the invite. After merging bottom-review 88bbc25 two newer tests
showed the same drop in new-minor-forcing.bid's continuation cuts
(new-minor-forcing.test:92 fell to "No rule applies"; fit.test:26 to a
2NT "no fit" with six spades opposite two), so those cuts read opener's
minimum 1NT at the nominal 12 too (`strength(points, hcp,
t_nt_rebid_floor)`), as responder-rebids' do.


## Opener's repeats and pattern completion over 2NT (Rick, 2026-12-15)

The reveal inventory listed five calls with no rule, so the engine read them
as nothing. Rick approved natural rules, lowest priority (-8), 2026-12-15:

- 1H-1S-2C-2NT-3C, 1D-1S-2H-2NT-3H: the second suit again, five or more of
  each suit (5-5, or 6-5 with the first suit longer). Engine reading after
  1H-1S-2C-2NT-3C: hearts 5, clubs 5 (before the rule: no rule, then 5-7 and
  5-6); after 1D-1S-2H-2NT-3H: hearts 5, diamonds 7, HCP 15. The engine
  also drops the hands a higher rule would have bid otherwise (a sixth heart
  rebids 3H as the six-card rule, a sixth diamond 3D, 16+ bids 3NT), which
  is why a rule at -8 reads narrower than it says. A caution for the
  priority, not a defect of the rule.
- 1H-1NT-2S-2NT-3S (the reverse, the minimum 2NT): spades again, 5+ spades,
  hearts 6+ (a reverse has the first suit longer).
- 1D-1S-3C-3D-4C: the jump-shift suit again at four, five or more of each.
- 1S-2C-2H-2NT-3D (after a 2/1, responder's game-forcing 2NT): the other
  three-card suit, with a singleton or void in responder's suit: the 5-4-3-1
  completed (the cheapest suit that is not responder's, opener's or his new
  suit, three or more, responder's suit at most one).

These are standard practice, not yet cited; they sit below every rule that
claims the same calls, so no call that had a rule changes. Four of the five
are reading-only in effect: a pass, 3NT or the six-card rules outrank them
for every hand (`bid test` showed 3NT, 3NT and Pass chosen for the natural
hands), so only the reverse 3S (1H-1NT-2S-2NT) is ever chosen; the others
make partner's reading of the call carry the two suits, which is the point.

## The 5-5 repeats made choosable, and what the paired test kept (Rick, 2026-12-15 follow-up)

Rick approved making the repeat rebids choosable so a 5-5 opener makes them
instead of passing or bidding 3NT. Measured on 2,000 deals selected for the
four positions (`rbb select` on the Pavlicek index, 500 each, opener North;
base = pack at origin/bottom-review, 24953d7, same binary; compare --par;
`errors_diff.py`, p default, the bidding side's contract errors):

- Everything at priority 1: **-124.9 IMPs** (87 boards, halves +11 / -136,
  differ). By first differing call: 1S-2C-2H-2NT 3NT -> 3D -98 (39 boards),
  1H-1S-2C-2NT 3NT -> 3C -51 (19), 1D-1S-2H-2NT 3NT -> 3H +14 (21),
  1D-1S-3C-3D 3NT -> 4C +9 (2), pass -> 3C +6 (4).
- Kept (final): 3H over the reverse's 2NT (priority 1), 4C after the jump
  shift (priority 1), 3C when not a maximum (`strength<=invite`, instead of
  the pass; priority 1). 3C with a maximum and 3D stay at -8: partner reads
  them, no hand chooses them. **+24.0 IMPs** (20 boards, halves +23 / +1,
  agree; p = 1: +37, halves +24 / +13). The 3NT of the 5-4-3-1 and of the
  maximum 5-5 stays as before.
- Tripwire: 15 scenarios, 750 boards at --limit 50, 0 auctions and 0
  readings changed; "(no rule)" mentions 5 before and 5 after.

## Sources

- **Fast arrival** (1♠-2♥-3♥/4♥, 2026-12-14): Grant and Rodwell, "Two
  Over One Game Force"; Rick, 2026-12-14. The cut is ours (16 support
  points).
- **Call grid, 2026-11-28** (rusty-bidding-bot `docs/reviews/2026-11-27-call-grid.md` and `tables.md`, branch `undefined-calls`): the "basic" holes, calls GIB's tree (BBO `gibrest`, archived) and a named Brill rule set (`/explain`) both define where we had no rule. Rick, 2026-11-28: fill the grid, uncontested families first; one-point range differences stay (BIDDING-MODEL 3.10). Meanings: standard practice, cross-checked with GIB and Brill; Brill-only conventions left for the Brill-card pass.
- **Rick's rulings**, dated in the sections above; 6-4 over 1NT shows
  the lower four-card suit first, 2026-11-09.
- **BBA evidence:** the Basic_* and 21GF corpora, `bba-cli --all-meanings`
  and the probes named in each section; the vanilla SAYC random set for
  the major invitation (2026-09-30); for 1♣-1♦ without Walsh the vanilla
  set and `probes/rebid-1C-1D-21GF.toml` / `rebid-1C-1D-walsh.toml`
  (2026-09-30), which show BBA's `walsh.play` switch deciding opener's
  rebid, not responder's. The invitation opposite a raise to 12 has no
  BBA evidence (BBA does not widen its raise): it is measured on the
  vanilla set (2026-09-30).
- **Book practice:** 1♣-1♦ then a four-card major up the line is
  standard SAYC practice, not yet cited to a book; the Walsh 1NT that may hide a major
  is Rick's modern default (2026-09-24).
- **Corpus measurements:** the par figures given with each change.
- **Brill daily 2026-12-10, IMP strongest-hand, board 4:** the signoff
  gap (section above); the adoption figures are in the PR.
- **Book practice:** opener's rebids (Standard American: 1NT 12-14, the
  jump rebid and jump raise 16-18, reverses 17+, accepting a limit raise
  with 14 or more) are standard practice, not yet cited to a book.
- **Rick, 2026-10-03:** 4NT with no notrump bid by us is keycard, so a
  natural notrump jump stops at 3NT.
- **Semi-forcing 1NT:** Robert S. Todd, "2 over 1 Game Forcing:
  Responder's Rebids after 1NT Semi-Forcing Response", Advancing in
  Bridge #375 (https://www.advinbridge.com/this-week-in-bridge/375),
  cited by convention-card `semi_forcing_1nt.toml`: opener passes a
  balanced minimum, otherwise as over the forcing 1NT.
- **Read as the hand holds (2026-10-09):** opener's five-card rebid after
  a negative double and the three-card minor over a forcing 1NT are
  standard 2/1 practice, not yet cited to a book; the Brill report's
  own-misdescribed flag (probes/tools/brill_report.py) and compare's
  read-as counts for the evidence.
- **Rick, 2026-10-16** (Brill daily board 8): opener's rebid of his major
  is six or more in any context; a five-card one is the least lie.
- **Rick, 2026-10-16** (refinement): in a 2/1 game force 1M-2x-2M is
  the default rebid, five or more. Background, as found by a web search
  (texts not read in full): Bridge Club Live, "Two Over One Game Force"
  (https://members.bridgeclublive.com/MembersArticles/TwoOverOneGameForceforBCL_v2.pdf),
  the default rebid not promising six; Larry Cohen's 2/1 workbook
  (https://www.larryco.com/uploaded/product/03569baa-88a2-4cbb-b338-e047536f3368.pdf),
  "Rebid of a Major Promising 6+" as an appendix option. Max Hardy's
  2/1 books, not checked.
- **Vic Quiros**, "Vic's Views: Building a new partnership – part 1",
  ACBL Bridge Bulletin, September 2026, p. 70: the Bergen, Lawrence and
  Schuler rebid styles after a 2/1 game force (the table in "Three 2/1
  rebid styles"). **Rick, 2026-10-16:** rules for all three, Bergen the
  default. Where we differ from the table: Lawrence's 2NT strength (to
  17) and Bergen's six-card 2M before a four-card side suit are our
  decisions; BBA and Brill evidence in that section.
- Brill daily 2026-10-20, board 7 (field and DD table); the answers
  to 4m and 3M after the jump rebid: standard practice, not yet cited;
  the bare-suit hedge: our judgment (2026-10-20).
- **Rick, 2026-11-06** (bridge-classroom-bug-artifacts #91): responder's
  2NT after a 2/1 and opener's two-level rebid is 12-14 or 18+, and
  forcing. Opener's slam count over it uses responder's minimum
  (responder-rebids.notes.md).

- **Rick, 2026-11-06** (bridge-classroom-bug-artifacts #90): opener's
  1NT after partner passed and they reopened shows 18-19 and a stopper.
  #93's 2NT over a two-level overcall of the response: the controller
  session's decision (2026-11-06), Rick's own guess ("still shows
  18-19, but not sure"); an open question for him. The 1NT 12-14 /
  2NT 18-19 over a one-level overcall of the response: standard
  practice, not yet cited; BBA agrees on the 1NT (probe 2026-11-07).
- **Rick, 2026-11-07** (on #93): "we can follow BBA's lead". The
  ranges and the values double after `1x P 1z (overcall)` are BBA's, from
  the grids `probes/opnt-*.toml` (21GF-GIB, 2026-11-07); where they
  differ from BBA, the section says so. Not cited to a book.
- **Rick, 2026-11-07** (answers): the reopening 1NT "yes i think this
  is standard"; the double after 1C P 1D (overcall) "yes" (BBA's, grids
  `probes/opnt-1C-1D-*.toml`). Not cited to a book.
- **Rick, 2026-11-07**: "yes to 1 and 2" (opener's 1S / 2S over
  1C P 1D (1H), and the double with 17-18 and a stopper, each with the
  rules around them). BBA's calls and meanings from the grids
  `probes/opns-*.toml` and `probes/opnt-o-*.toml` (21GF-GIB,
  2026-11-07); our third-call style (2NT / 3NT where BBA cue-bids) is
  our decision. Not cited to a book.
- **Rick, 2026-11-07** (second round): "keep 1 and 2"; "3: yes. 5:
  yes 6: yes". BBA's calls from the grids `probes/opnt-o-*.toml` (14-count
  rows), `probes/opnj-*.toml` and `probes/opns-1D-1H-1S.toml`
  (21GF-GIB, 2026-11-07). The forcing level (game) after a strong new
  suit over their overcall is BBA's reading of its 18-21 ranges and our
  decision. Not cited to a book.
- **Rick, 2026-11-07** (third round): 4m after the jump shift "for our
  default, let's make it forcing"; "4: yes", "5: yes". BBA's double and
  keycard asks from `probes/opnj-*.toml` and `probes/opns-r-*.toml`; the
  keycard thresholds (32 / 29 / 30 between us) are our decision, below
  rkcb-1430.bid's 33 for the shortness a known fit adds. Not cited.
  Fourth round: "1 yes" (keep the 4m try and the unbalanced double),
  "2 yes" (the thresholds accepted).
- **Rick, 2026-11-07** (weak notrump): "3 yes and after 2/1 a jump to
  3NT shows 15-17, 2NT shows 12-14 or 18-19, same as for opening strong
  1NT." The 1NT rebid above a weak notrump is standard weak-notrump
  (Acol-style) practice, not yet cited to a book; deriving its range
  from the card's range in force (top + 1 to 17), the competitive
  rebids and the 2NT-then-3NT quantitative follow-up are our decisions.
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- **Rick, 2026-11-25**: the long-trump hand counts HCP plus length, never support points (engine repo docs/BIDDING-MODEL.md 3.3); GIB's bidding tree (`probes/tools/gib_tree.py show`, engine repo) for the ranges it states.
- **Rick, 2026-11-27**: second calls in competition at the bottom first
  (Brill problem boards F14); GIB's tree (`gib_tree.py show`) at
  1D-D-1N-P, 1S-D-P-3C, 1D-D-1H-2S, 1H-P-2H-D, as a check; 100,000
  random deals for the verdicts (section of that date).
- Opener after 1M-1NT-2NT-3x: standard practice, not yet cited; Rick's
  ruling of 2026-11-27.
- BEN checkpoint 2026-12-02 (`.rbb-cache/match/ck-bottom541067b-meanings-vs-ben-pavlicek-5000000-10k/`, early-diffs, responses:108/110/64): opener's rebids after a strong jump shift. Standard practice (natural rebids after a game-forcing response), not yet cited.

- Call grid, 2026-11-27 (rusty-bidding-bot docs/reviews/2026-11-27-call-grid.md, branch `undefined-calls`): GIB's tree and Brill's named rule sets define the call; Rick, 2026-12-02: fill the basic holes before the rebalance.
- Brill problem boards, docs/reviews/2026-11-27-brill-gaps.md (rusty-bidding-bot), families F5, F13, F17; BIDDING-MODEL 8.14(e)-(f); Rick 2026-12-02.
- Brill's `/explain` (brillservice.aalborgdata.dk, cached in rusty-bidding-bot `.rbb-cache/brill-service/explain/`), fetched 2026-12-02 for the brill-conv branch; Rick 2026-11-28: the Brill card follows Brill (grid fill-in decisions); docs/reviews/2026-11-27-call-grid.md and 2026-11-27-brill-gaps.md in rusty-bidding-bot.
- Rebalance step 1 (placement), 2026-12-02: BEN checkpoint ck-bottom541067b (rusty-bidding-bot .rbb-cache/match/), 100k random deals (Random_Pavlicek_21GF) against pack 2078ae6; GIB's tree (gib_tree.py) for the meanings; rusty-bidding-bot docs/BIDDING-MODEL.md 3.12.
- Rebalance step 2 (2026-12-02): 100k Random_Pavlicek_21GF deals at double dummy, runs in bcc-worktrees/rebal-games-runs/ (pack branch rebal-games).
- Rebalance step 3 (2026-12-02/03, pack branch `rebal-compete`): static double-dummy scans of the 100k random-deal base (`bcc-worktrees/rebal-compete-runs/tools/`), measured on 100k random deals by `errors_diff.py` against `rebal-games-runs/b4dac89.json`; the BEN match ck2/s1p1/s2 (`.rbb-cache/match/` in rusty-bidding-bot).
- Rick, 2026-12-06 (through the measurement session): fix the rules that bid 3NT with a known 8-card major fit; source rusty-bidding-bot 40a8e5c, docs/reviews/2026-12-06-sim-offline-check.md; measured on 100,000 random deals and the BEN match ("3NT with a known eight-card major fit" above, responder-rebids.notes.md).
- Brill (local service, image 326fa2343a1b, 2026-12-06): `/explain` and `/bid` of 1S-2D-3C and 1S-2H-3C; rusty-bidding-bot docs/reviews/2026-12-06-brill-card-for-thorvald.md item 7.
- The Law's compete read as opener's game (2026-12-06): the readings check (rusty-bidding-bot docs/reviews/2026-12-06-readings-competitive.md) and total-tricks.notes.md.
- Rebids deny four of responder's suit (2026-12-07): standard practice (opener raises with four), not yet cited; GIB tree `gib_tree.py show 1D-P-1S-P` for the agreement; 100k random deals and the BEN match (section above).
- Walsh style 1NT (2026-12-07): Larry Cohen, "Walsh Style" (larryco.com) and Robert S. Todd, "Thinking and Responding: Walsh and Extended Walsh" (advinbridge.com), cited in conventions/bidding_conventions/walsh; whether the 1NT rebid bypasses a four-card spade suit is a partnership agreement, so a card setting. Evidence that the robots do not play it: BBA grid `walsh1n-1C-1H-Basic-Bridge` (bcc-worktrees/q3-runs/grid, 2026-12-07), GIB tree `gib_tree.py show 1C-P-1H-P`, Brill `/explain` cache.
- Rick, 2026-12-15 (approved): opener's second-suit repeats and pattern completion over 2NT (standard practice, not yet cited); gap found by the KK reveal inventory (rusty-bidding-bot docs/slam-reveal-inventory.md, 2026-12-15, sections 2d and 2e).
- Rick, 2026-12-15 (follow-up approval): make the repeat rebids choosable; the paired test above decides which stay (rusty-bidding-bot probes/tools/errors_diff.py).

## 1x P 1M P 4M shows 18+ support points (Rick 2026-12-11, revised 2026-12-12)

Opener's jump to game over a one-level major response is 18+ support
points with at least 15 HCP in standard bidding: responder may hold only 6.
Brill's data: all 161 such calls held 18+ HCP (minimum 18), but Rick rules
on support points (2026-12-12): about 15 HCP and a singleton is enough. We
read the floor as 14 HCP and 19 support points; on Brill board 6 the wrong
reading made 6H fail `hcp+partner.hcp.min>=30`. Now `hcp>=15, tp(M)>=18` on
both 4M rules (1x P 1M P and 1x P 1y P 1z P 1M P); the reading is 15-21 HCP,
18-26 support points. The 3M jump raise takes tp 16-17, and 14 HCP with
tp 18+ (below the 15 HCP floor). The BBA-style card keeps its probed 17 HCP
with 19 support points. Brill board 6 (A5.AK52.KT532.A6, 1D P 1H P) still
bids 4H. Gazzilli's 17-HCP hand stays 4S. Consequence for RKC (not edited
here): rkcb-1430.test:115 expected 4NT on "partner's 19" (34); on 18 it is
33 and the ask no longer fires.

## 1M-1NT-2z-3m: opener accepts the long-minor invitation with game in his second major (2026-12-22)

`when asked invite(m)` answered only 3NT (balanced) and 5m. With the Brill
daily 2026-12-21 hand (AJT52.AKJ5.K.Q92, 1S-1NT-2H-3D) opener passed. New
rule: `4z`, four or more of his second major (`z` is H or S) with 18+ HCP
and responder's shown length at least two in it: game in the 4-2 fit,
double-dummy par on that board. The invitation itself is read only where
`three_minor_invitational` is on (responder-rebids.notes.md, same date).
Measured with that reading (Brill cards, 258 changed boards, -44.2 IMPs
for the pair of changes; the first differing calls were responder's).
Cases: `responder-rebids.test`. Sources: Rick's ruling 2026-12-22 (approval
of the Brill daily 2026-12-21 fixes).


## Opener after `1x P P (overcall)`: the reopening call and the decision after partner's answer (Rick 2027-01-01)

Constructed Competition board 33 (`1H P P 2D`, North QT7.AKJ64..AK954,
17 HCP, five hearts, five clubs, a void in their suit) had no call for
opener but the catch-all pass: the only candidates were 2NT (balanced),
the six-card rebid, and a pass that reads "at most 17 declarer points".
Partner is a passed hand (0-5 HCP), so they own the contract and
opener is the only one who can still compete. Gap closing only; no
existing range, floor or priority changed.

**Opener's second call** (`after 1x (P) P (1y) | 1x (P) P (2y)`, rebids.bid):

- new suit, natural, five or more, from the suit-point floor the
  `1x (1y) P (P)` block already plays (`t_band_suit_points_min`, 14),
  chosen before the double: board 33 bids 3C, not the double. Rick
  2027-01-01: "3C is most likely, but a double is more flexible";
  responder is limited and the penalty pass will rarely pay, and the
  natural suit names the fit to play (decision: 3C);
- the reopening double, short in their suit (two or fewer) with 16+
  (`t_reopening_double_short_16_hcp_min`, the double's existing 16+
  form), priority -2 so the six-card rebid and a second suit come
  first; no support-for-the-unbid-suits form, because partner passed and
  the 12-15 support double belongs to `1x (1y) P (P)`, where partner
  may hold a trap pass;
- strong hands: the cue bid of their suit from 19 (the reverse-shape
  floor `t_reverse_longer_hcp_min`), forcing a round; the jump rebid of a
  six-card suit with 16-18 suit points, invitational (`ask=invite`, the
  existing invitation band); four of a major with six cards and game
  strength (`strength(hcp+length_points, hcp)>=game`). 2NT 18-19 and the
  six-card rebid were already there.

**Responder's answers** (responder-rebids.bid): over the double, pass for
penalties with four or more of their suit and `quality(y)>=good` or
`top5(y)>=3` (South's AJT54 of diamonds over 2D), else his best four-card
suit, else back to opener's suit; over the new suit, preference to opener's
first suit with three, else pass; over the cue bid, preference, a four-card
suit, notrump with a stopper. All are weak (`ask=signoff`); the cue bid is
forcing.

**Opener's decision after a weak answer** (`after 1x (P) P (1y|2y) * (P) Nz (P)
when asked signoff`): `4z` where `we.game(z, likely, mid) is bid`, the
cheapest raise where it is `try` and there is room (a level below game and
partner's HCP not pinned to one number), a pass otherwise, each by the game
primitive and not the catch-all. The try is measured against partner at
`mid`, not `top`: a passed hand that has already answered has shown his
top, so the default anchor asked him for what he could not have. Board 33's
pass after `2H` (Rick: "that pass is right, but it must be a calculated
decision") is now `we.game(H, likely, mid) is try` with partner's HCP
shown as exactly 5: a pass, by the last rule.

**Over their double** (`1x P P X`): checked, nothing added. The second suit
at the one level and the six-card rebid exist, the pass over a double
waiting for partner is Rick's/GIB's earlier ruling (comment at the
catch-all), and a redouble has no meaning in the card. Passing is a
decision by that ruling, not a gap.

**Judgment questions for Rick** (nothing changed for them):

1. South's first pass with 5 HCP (`responses.bid:604`, "Fewer than 6
   HCP"): Rick's style would be 1NT forcing then 2H as a weak raise
   (limping). For phase 1.
2. The three-level second suit (`1H P P (2D) 3C`) plays from 14 suit
   points, the one-level floor; with a passed partner it may want more.
3. Rick's ruling that the final pass is right depends on the anchor
   words: with `top`, board 33 tries 3H.
4. The cue bid at 19+ shares its floor with the reverse; a 19-count
   balanced hand with the stopper bids 2NT instead (existing).
5. Over the one-level overcall the "jump rebid" of a spade opening is 2S
   (the cheapest spade bid over 1D is 1S); a minimum six-card rebid is 1S.

Measured (tripwire, `compare --limit 50`, 345 scenarios, 17,205 boards,
main against this branch, same binary): 37 boards changed their auction,
all of them after `1x P P (overcall)`. Distance from par net -5,327 to
-5,308 IMPs (+19); errors net -6,178 to -6,201 (-23: contract +7, doubling
-30). No board is a regression worth naming on its own: the reopening
double now matches BBA's on Forcing_NT 21, 39 and Weak_2_Bids_Lax 15, and
the 16-18 six-card jump (3S over 2C, 3H over 2D) replaced the minimum
rebid, which partner had been raising to game (Opps_Preempt 13, 4S to 3S).
Verdict: neutral on the whole corpus, a gap closed.

Cases: `rebids.test` ("Opener after partner passed and they balanced").
Sources: Rick's rulings 2027-01-01 (board 33, Constructed Competition
corpus; the calculated pass; close gaps only); ranges and the double from
the `1x (1y) P (P)` block above and BIDDING-MODEL; standard practice, not
yet cited.

## A minor at 19+ after interference, and notrump over their two-suited call (Rick 2027-01-01; Constructed Competition board 386)

**Gap.** Opener's contested rebids had the minimum, the 16-18 jump and
`4M` at 19+ for a major. A minor at 19+ suit points had nothing: it is
not strong enough to jump to 5m (partner may hold only six, and a 5m jump
makes slam hard to find). Uncontested, `3x` at 16+ (priority -4, read as
the jump) already took these hands.

**Fix.** The contested blocks that carry the `4M` 19+ rule, and the
block after their pass, gain a minor `jump(x)` at 19+ suit points,
priority -4, read as the jump (as the major rebid's five-card least lie).
The 16-18 text and floor are unchanged. Over a two-level overcall the
jump is a jump to game level (`4D` over 2H); left as is.

**Notrump over a two-suited artificial call.** `art_shown` (either
opponent's last call is artificial) and `art_stopped` (a stopper in every
suit the call shows four or more of, as `nt_stopped_shown` in
nt-interference.bid, and at least one such suit known) are defined here
and used in responder-rebids.bid. The acceptance of a minor invitation in
notrump (`asked invite(m)`) now needs them when their call is artificial,
and a cue bid of a shown, unstopped suit forces to game. The engine is
unchanged: `stop(they.strain)` is false when their strain is notrump, and
the shown lengths carry the suits.

**Open questions for Rick.**
- Board 386's South (T7.6.AKQT643.KQ5) is 14 HCP, suit points 15, total
  points 18. By the rebid's floor (suit points 16) it is a minimum and
  bids 2D; the 3D Rick would bid is a seven-card judgment (18 total
  points) that no floor change here is allowed to make. Decide: a
  seven-card rebid measured in total points, or the rebid's 16 suit points
  stay.
- A cue bid of their natural suit (game forcing, no stopper) after opener's
  minimum rebid over a later overcall: tried, 10 boards changed in the
  50-a-scenario tripwire, -10 IMPs and contract errors +24 worse (3NT on the
  cue, often down); not written. Decide whether to pursue it with a better
  placement after the cue.
- 3C (a second suit, possibly three cards) as the alternative for 19+
  hands is not written.
- The cue bid of a shown suit is only available below 3NT: after 1D P 1S
  (1NT) 3D, 3C is not a call, and a hand without a club stopper passes
  or cues hearts.

Cases: `rebids.test` ("A minor at 19+ after interference").
Sources: Rick's ruling 2027-01-01 (jump as the least lie for 19+; close
gaps only); nt-interference.bid's `nt_stopped_shown` for the stopper
rule; standard practice, not yet cited.
