# Overcalls (`overcalls.bid`): notes

Simple overcalls of a one-level opening, the weak jump overcall, and the
direct 1NT overcall. Cases: `overcalls.test`. Advancer is in
`advances.bid`; the takeout double is in `takeout-double.bid`.

## Guidance (Rick, 2026-09-22)

- **A simple overcall is always a five-card suit.** No four-card
  overcalls on this card (`overcalls.often_4_cards` is off).
- **8-17 total points at the one level, 12-17 at the two level**, taken
  from BBA's Basic-Bridge meanings, which Rick adopted.
- **Too strong to overcall is a double first, then the suit**: 18+ total
  points doubles whatever its shape (`takeout-double.bid`).
- **A jump overcall follows the weak-two rules**: six cards, 4-9 HCP, and
  vulnerable two of the top three or three of the top five honours. A
  seven-card suit jumps to the three level, as it opens there.
- **The direct 1NT overcall is 15-18 balanced with a stopper**, a point
  wider than our 1NT opening.

## The suit has to be worth bidding (Rick, 2026-09-23)

A one-level overcall needs **two of the top three or three of the top
five honours**, or else **an opening hand**: it takes 12 total points to
overcall on a ten-high suit.

Found from board 120 of Basic_Major, where we overcalled 1♠ on
`J8753.QJ8.A63.Q3` — ten HCP and a jack-high suit. BBA passed, we pushed
the auction and they played 2♥ instead of our 3♦.

It is worth far more than that one board: **+4,520 IMPs against par**
across the corpus, identical auctions 15.4% → 15.6%, same contract 30.1%
→ 30.5%. Two `.test` cases had to change, both of which had encoded the
old behaviour on suits like `AT852` (nine HCP, two of the top five) and
`J87654` (seven HCP).

## Evidence

`bba-cli --all-meanings` on `Basic_Overcall.pbn` and
`Basic_Takeout_Double.pbn` with the Basic-Bridge card on both sides
(4,520 and 4,942 calls with their meanings), grouped by auction prefix:

| call | BBA's meaning | hands it made it on |
|---|---|---|
| (1x) 1y | "bidable suit", 8-17 total points, 5+ | 8-16 HCP, five or six cards |
| (1x) 2y | "bidable suit", 12-17 total points, 5+ | 11-16 HCP |
| (1x) 1N | "NT style", 15-17 total points, 2-5 in every suit | 15-17 HCP, never a five-card major |
| (1x) 2M jump | "Weak natural 2M", 4-10 total points, 6-7 cards | 8-10 HCP, six cards |

Two-level overcalls also want a suit: BBA passes plenty of 11-14 HCP
hands with a ragged five-card suit (A7632, K9865, J9543) at the two
level. We ask for **six cards, or two of the top three honours, or four
of the top five**; that gained a little on calls and more on contracts
(auctions matching 7.8% → 8.8% in Basic_Overcall).

**1NT with a five-card major**: every 1NT overcall in the corpus had four
cards or fewer in both majors, so the rule denies a five-card major and
we show the suit instead. BBA does the same (board 1 of Basic_Overcall
overcalls 1♠ on a balanced 16-count with AJ972).

Scenario effect (Basic-Bridge card, 500 boards each):

| | before | after this module | after the whole competitive slice |
|---|---|---|---|
| Basic_Overcall, calls | 66.1% | 72.0% | 74.1% |
| Basic_Takeout_Double, calls | 59.6% | 60.4% | 71.3% |

## Systems on over the 1NT overcall

`nt_overcalls.direct.systems_on` (default on, which is what BBA plays).
Rather than copy the 1NT family into a competitive module, the `after`
line now takes alternatives (`docs/LANGUAGE.md` section 4), so every
notrump context reads

```
after 1N (P) | (1x) 1N (P) | (1x) P (P) 1N (P) when !they.bid | systems_on
```

and Stayman, Jacoby and Texas transfers, minor-suit transfers,
super-accepts and the natural 2NT/3NT responses all apply after our
overcall, direct or balancing. The continuations were already written
against state (`when answered transfer(M)`), so they needed nothing.

BBA's meanings confirm it plays the same way: over `(1x) 1N (P)` the
corpus has 2♣ "Stayman" (7+), 2♦/2♥ "transfer", 3♣ "1N-3C transfer to
diamonds", 4♦ "Texas", 2NT "8-9" and 3NT "9-15".

| scenario | calls | auctions | contracts |
|---|---|---|---|
| We_Overcall_NT_then_Stayman | 75.3% → **87.3%** | 10.6% → 46.6% | 11.4% → 65.8% |
| We_Overcall_NT_then_Texas | 70.5% → **80.8%** | 0.0% → 18.6% | 0.0% → 22.8% |
| We_Overcall_NT_then_Jacoby | 70.0% → **79.5%** | 0.4% → 20.2% | 1.4% → 26.6% |
| We_Overcall_1N | 74.2% → **80.4%** | 15.0% → 26.2% | 15.4% → 33.4% |
| After_1x_1N | 73.3% → **75.7%** | 13.6% → 16.2% | 13.6% → 19.6% |

## Accepted differences from BBA

- BBA passes some 12-14 HCP hands with a five-card minor over a major
  opening that we overcall at the two level, and overcalls some that we
  pass. The line is not a rule in BBA; it evaluates the hand.
- BBA's weak jump overcall runs to 10 total points; ours stops at 9, the
  same as our weak two.
- BBA sometimes preempts to the three level on a six-card suit.

## Gaps and open questions

The balancing seat is `balancing.bid`; responsive doubles are
`responsive-doubles.bid`.

- Overcalls of a 1NT opening, of a weak two, and of two-level openings.
- Two-suited overcalls (Michaels, the Unusual 2NT) are in
  `two-suited-overcalls.bid` (2026-09-28), when the card plays them
  (Basic-Bridge does not).

## The sandwich seat: (1x) P (1y) (2026-10-07)

No rule covered the fourth hand after opener's partner responded one
of a suit, so it always passed (advances.bid's "Defending: nothing more
to say"), and the conventions that answer an overcall there (support
doubles and redoubles) never came up in our own auctions: the
convention score found switching support doubles off changed 0 boards.

BBA, 21GF-DEFAULT, 600 random 6-17 hands each
(`probes/oc4-1D-P-1H.toml`, `probes/oc4-1H-P-1S.toml`): BBA acts on 186
and 133 of 600: overcalls ("bidable suit": 8-17 at one level, 12-17 at
two), the double ("takeout double": 12+, three or more in both unbid
suits), 1NT 15-17, weak jumps and preempts as in the direct seat, the
Unusual 2NT, and natural bids in responder's suit with six or seven.

What we play: the direct seat's overcalls in the suits they have not
bid (the length tests ignore their suits; up to 18 HCP, since partner
has passed and there is no power double), the weak jumps, 1NT 15-18
with both their suits stopped (not with Sandwich 1NT on, nor by a
passed hand), and the takeout double: eight cards in the two unbid
suits (or 15+), after a five-card suit's overcall; with 15+, four of
each and an unbalanced hand the double comes first. Agreement with
BBA's call 414 -> 525 of 600 and 467 -> 528 of 600 (it was every pass).
Advancing (advances.bid): raise with three (two level) or four (three
level), preempt with four; answer the double in the longer unbid suit.

Not written: the Unusual 2NT there, BBA's natural bids in responder's
suit, and BBA's double on four-three with 12-14 (BBA passes most of
those hands too; we pass all).

Tripwire (`compare --limit 50`, 17,105 boards): 370 changed, all at the
new calls, Impossible 2♠ (impossible-2s.notes.md) and the inverted-minor
gaps. By the errors yardstick on our changed boards (errors_diff.py,
344 scored): contract errors +24 (actor +26), doubling errors -386
(-133 the actor's, -253 the other side's), distance from par -302. The
loss is doubling: overcalls that go down undoubled count against the
side that did not double them, and our penalty doubles of overcalls
are weak (CLAUDE.md: our engine plays both sides). Worst context
1C P 1D 1S (-93 over 38 boards). For Rick: keep the contract-error
gain and look at the opener's side's penalty doubles, or tighten the
one-level overcall here?

## After their 1NT response: (1x) P (1N) (2026-11-26)

Rick, 2026-11-26: "rules for this position should sit high in our
to-do queue". The fourth hand after (1x) P (1N) had no overcall or
double, only the Unusual 2NT (two-suited-overcalls.bid), so it passed
everything else. Responder's 1NT limits their side and denies a fit,
so the seat competes, but more soundly than the sandwich seat: the
hand behind responder defends 1NT well, and partner, who passed over
the opening, has little.

| call | shows |
|---|---|
| 2 of a new suit | six or more (a good suit or six), 11-18 HCP; or five with 16-18 |
| 3 of a new suit | seven cards, 4-10 HCP, a good suit vulnerable (`overcalls.jump = weak`) |
| X over 1♥/1♠ | four of the other major, three of each minor, a singleton or void in theirs, 12+ |
| X over 1♣/1♦ | four-four in the majors, a singleton or void in theirs, 12+ |
| 2 of their suit | Michaels, 12-17 HCP (two-suited-overcalls.bid) |
| 2NT | the Unusual 2NT (unchanged) |
| Pass | read as at most 18 total points; a stronger hand with no call passes unread |

Advancing (advances.bid): the raise of the overcall to three with four
trumps and 6+ or three and 9+; the answers to the double as from the
sandwich seat (the longer unbid suit, a jump with four and 9-11, a
forced three-card answer), and a pass of the double to defend 1NT
doubled with 9+ balanced and their suit held.

**Measured** on the 100,000 random deals (`.rbb-cache/random`,
Random_Pavlicek_21GF: NS 21GF-DEFAULT, EW 21GF-GIB), `compare --rules
<pack> --rules-at bottom-review` against the working tree, judged by
`errors_diff.py` (the acting side's contract errors).

First version (the sandwich seat's values: five-card overcalls from 12
HCP; the double also on balanced hands with a doubleton or three in
their suit, or three-card support with 15+; Michaels with the direct
cue bid's 9+ total points): 615 boards changed, the actor's contract
errors **-407** (halves -170 / -237), distance from par -140, DD IMPs
to the actor +550 (nobody doubled the light overcalls). By hand: the
five-card overcalls with 12-15 HCP -204 over 125 boards (six-card ones
+15 over 182); doubles on balanced hands -168 over 99, with a singleton
or void +18 over 38; Michaels under 12 HCP -43 over 60, 12+ +13 over 33.

Tightened to the table above: 336 boards changed, the actor's contract
errors **+27** (halves +14 / +13, agree), all errors +152, distance from
par +112, DD IMPs to the actor +536. The worst remaining contexts are
small (1♦ P 1NT 2♥ -21 over 17 boards).

Tripwire (`compare --limit 50`, Basic_Overcall, Michaels_Cuebid,
Michaels_and_Unusual, Balancing, Competitive_Doubles,
After_Partner_Overcalls, Basic_Takeout_Double,
Dealing_with_Overcalls_Weak, Minor_Suit_Opener_Balanced_Response; 450
boards, first version): no auction changed (seven boards reach the
position, all passes); the tightened rules act on fewer hands still.

GIB's tree (`gib_tree.py show 1S-P-1N`, 1H-P-1N, 1D-P-1N, 1C-P-1N,
1S-P-1N-D-P, 1C-P-1N-D-P, 1S-P-1N-2H-P; 21GF-GIB) agrees on every call's
kind. Differences, kept:
- the two-level overcall: GIB 13-18 total points ("rebiddable"); ours
  needs six cards, or five with 16+ HCP (the measurement above);
- the double over a major: GIB 4+ in the other major and 2- in theirs,
  13+ total points; ours wants a singleton or void. Over a minor GIB
  says only 13+; ours promises four-four majors and shortness;
- Michaels: GIB 9+ total points; ours 12-17 HCP;
- the pass: GIB 16- over a major, 20- over a minor; ours 18 for both;
- the weak jumps' floor: ours 7 declarer points (4 HCP), GIB 3;
- advancer: GIB raises 2♥ to 3♥ with three and 8-10 total points (ours
  three and 9+, or four and 6+); GIB's 2NT and cue bid of opener's suit
  after the double are not written here.

Open (for Rick): GIB and the books double and overcall lighter here;
the random deals say our engine's light actions lose, by the actor's
contract errors (the opponents do not double them, so DD IMPs favour
acting). The tightened version is the measured one.

Sources: standard practice, not yet cited, for the calls; the values
from the measurement above; GIB's tree for the ranges it states.

## Probed over 1C (2026-09-25, `probes/overcall-1C.toml`)

2,500 hands with a five-card or longer suit and 5-17 HCP over 1C
(Basic-Bridge, default style): 78% agreement before, 82% after.
- **Light overcalls.** BBA overcalls a five-card suit with 8-10 HCP
  whatever its quality (KT853, T976 in hearts...). Dropping our quality
  test, Rick's 2026-09-23 rule, costs **-4,835 IMPs** on the corpus.
  Rick's rule stands, strongly.
- **Weak jump overcalls:** BBA jumps with 10 HCP too. 4-10 instead of
  4-9: +258 (-167,116 -> -166,858).
- **The ceiling:** a six-card suit with 16 HCP has 18 total points, so
  we doubled; BBA overcalls. Capping the overcall at 17 HCP instead of
  17 total points: +229 (-166,858 -> -166,629). The strong any-shape
  double keeps 18 total points: moving it to HCP too cost 971 IMPs.

## Over their 1NT, natural; and judging competitive calls (2026-09-25)

We had no rules over an opposing 1NT. BBA on Basic-Bridge
(`probes/vs-1N.toml`, 2,500 hands) overcalls naturally:
- a five-card suit at the two level with 12+ total points;
- a seven-card preempt at the three level with 4-10.

Our rules now do the same when the card names no conventional defence:
91% agreement.

**Distance from par is the wrong yardstick here.** The corpus par figure
treats both sides alike: a competitive call that works (an overcall that
buys the contract, a preempt that pushes them too high) moves the
result away from par and counts as a loss. On the 237 boards this
change touches:

| Measure | IMPs |
|---|---|
| Distance from par | -825 |
| Double-dummy result to the side that overcalled | +1,007 |

`probes/tools/sideimps.py BASE.json VARIANT.json` computes the second.
Use it for competitive decisions; distance from par stays right for
uncontested auctions.

## For Rick: which yardstick for competitive calls? (2026-09-25)

Today's competitive A/B tests, re-run with both measures. Each row is a
variant against the rules as committed:

| Variant | Distance from par | IMPs to the side that acted |
|---|---|---|
| Reopening takeout double, (1x) X (2x) P P X | -1,741 | -2,478 |
| Advancer's takeout double after (1x) 1N (2x) | -449 | -555 |
| Overcaller's takeout double after (1x) 1y (2x) P P | -203 | -497 |
| Takeout double on 12 HCP (10 with a singleton) | -314 | +232 |
| Ours plus 10 HCP with a singleton | -380 | +163 |
| Two-level overcalls on three of the top five honours | -285 | +768 |
| **One-level overcalls without the quality test (your rule)** | **-4,924** | **+7,429** |
| Weak jump overcalls back to 4-9 (from 4-10) | -229 | +312 |
| One-level overcall cap back to 17 total points | -60 | -620 |
| Natural overcalls of 1NT (committed) | -825 | +1,007 |
| Undo "five-card major before the redouble" after (X) | -452 | +654 |
| Undo "support first over a major" after (X) | -338 | -541 |
| Undo the doubler's rebid when opener competes | -405 | -860 |
| Undo the preempt responses' vulnerability split | -57 | -204 |

Neither measure is clean:
- **Distance from par** counts any move away from par against us,
  including a competitive call that gains.
- **IMPs to the side that acted** plays our engine on both sides. Our
  engine rarely doubles for penalty, so a light overcall is seldom
  punished here as it would be at the table. That flatters bidding.

Kept where both measures agree: the three doubles are rejected, and the
17-HCP cap stays. The rest are for you, above all the quality test on
one-level overcalls: +7,429 by the second measure, -4,924 by the first.
A fair test probably needs penalty doubles on the defending side first.

## Two-level overcalls: the suit test at 15 HCP? (2026-09-27, for Rick)

Ticket basic-weak-2-b51: P 1S, KJ87.QJT76.K7.AJ (15 HCP) passes because
QJT76 fails the two-level suit test (six cards, two of the top three,
or four of the top five). BBA bids 2H; Rick: 2H is more descriptive
than pass. `probes/oc-2H-over-1S.toml` (400 hands with five hearts,
10-17 HCP, at None and EW): with a good suit BBA overcalls from 12;
with a weak one it splits at 12-14 (13 of 32 at 12) and always bids
from 15. Vulnerability makes no difference.

Waiving the suit test from N HCP, all three two-level overcalls:

| waived from | boards | par | side IMPs |
|---|---|---|---|
| 14 | 486 | −203 | −144 |
| **15** | 133 | **−37** | **+31** |
| 16 | 35 | −37 | +4 |

At 15 the yardsticks disagree, both near zero. Not adopted: they do
not agree, and par decides. **For Rick:** adopt at 15 on your judgment
and BBA's evidence, or keep the suit test. The ticket's alternative,
1NT with 5-4-2-2, runs against the 1NT overcall's evidence (no BBA 1NT
overcall held a five-card major), so it was not tried.

## Conventional defences to 1NT (2026-09-28)

The natural overcalls of their 1NT now apply only when the card's
`competitive.vs_1nt_strong.system` is unset or `other` (and not DONT by
`competitive.dont.play`); Landy keeps the natural 2♦/2♥/2♠. The other
defences, the shared answers and the pass are in cappelletti.bid,
dont.bid, meckwell.bid, multi-landy.bid and vs-1nt.bid
(vs-1nt.notes.md). The natural three-level preempts (4-10) are
unchanged.
## The direct-seat pass caps the hand (Rick, ticket b400, 2026-10-02)

Rick: "After N passes 1H, everyone should reduce the top points for N.
With a strong hand, N will normally double then show what they have ...
run a scan on BBA auctions where there is 1M (pass) and see what the max
HCP is for the passer ... if there is an outlier, we shouldn't keep that
in our inference" (also for 1m); "for something where there could be a
trap pass, we should assume it's not a trap pass hand unless and until
they pass advancer's reopening double."

BBA's direct-seat passer over a one-level opening, vanilla SAYC set:

| opening | passers | 99% at most | 99.9% at most | max |
|---|---|---|---|---|
| 1♣ | 11,473 | 16 | 18 | 19 |
| 1♦ | 13,759 | 15 | 18 | 19 |
| 1♥ | 9,519 | 15 | 17 | 18 |
| 1♠ | 11,380 | 14 | 17 | 18 |

`P "No overcall"` now shows `hcp<=one_max` (16 on these cards): the
power double takes every 17+ HCP hand, so the cap never contradicts our
own pass. It needed one hole closed first: a 16-count with a good
six-card suit (A82.76.AKQT85.K3 over 1♥) is 18 total points, over the
two-level overcall's 17, and short of the power double's 17 HCP, so it
passed. Two-level overcalls now also take any hand up to the one-level
maximum in HCP. (Making the power double 18+ total points instead was
tried: the doubler's later minimum calls deny it only in HCP, and the
engine cannot collapse a total-points branch, so advancer lost the
double's shape; takeout-double.notes.md, 2026-09-27, chose HCP for that
reason.)

After the change our direct-seat passes hold at most 16 HCP (315 at 15,
218 at 16, vanilla), with no direct-seat no-rule. Calls that contradict
earlier ones: vanilla 250 -> 185, corpus 412 -> 391, 21GF 377 -> 320.
IMPs about neutral: contract errors +39 / +36 / +30, distance from par
+20 / +28 / +24, errors line +54 / +82 / -6 (vanilla / corpus / 21GF).


## Two-level overcalls: the minimum in HCP (ticket b238, 2026-10-04)

Rick: "on the 2C overcall, how can West have 3 HCP possibly? With a weak
hand and long clubs, they would make a 3C overcall. So this normally
would be a 12-18 total points overcall - preempt when weaker, double
first when stronger. Can we see how BBA judges to make this bid based
on club length, club strength and points?"

BBA over 1D, 1,500 made hands (`probes/oc-2C-over-1D.toml`, Basic-Bridge):
five clubs overcall 2C from 12 HCP (59%; 13: 74%), six from 11 (80%;
10: 21%; 9 or less never), seven from 11 (6-10 preempt 3C), eight from
12 (7-10 bid 5C). No weak two-level overcall; suit quality matters only
at the margin (six clubs, 9-12 HCP: 25% with no top honour, 80% with
all three). So BBA reads the card's "2-level overcall: minimum 12" as
HCP, a point less with six cards.

2C/2D/2H now show `hcp>=two_min | (suit>=6, hcp>=two_min-1)` (was 12
total points): J73.J3.K4.KQ6432 (10 HCP, six clubs) passes, and partner
reads the overcall as 11-16 HCP (13+ with length) instead of 3+.

Measured (vanilla / corpus / 21GF): contract errors +244 / +73 / +463
(corpus halves -26 / +99), distance from par -114 / -396 / +120,
doubling +79 / -258 / +75. The yardsticks disagree: staying out costs
the pressure a light overcall puts on them. **Rick, 2026-10-04: merge;
the overcall shows what partner can count on.** (PR #48, 7ed6129.)

Sources: Rick's ticket b238 (2026-10-04); BBA probe
`probes/oc-2C-over-1D.toml`; the measurements above.

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

The 1NT overcall is 15-17 (the card) and balanced or semi-balanced, so a
five-card major will do ("Overcalling 1Ma with 1N", "15-17": `stopper('S')
and hcp>= 15 and hcp<= 17 and (balanced or semibalanced)`). The rule spells
out 2-5 cards in every suit: the engine does not derive suit lengths from
`semibalanced` or `shortest`.

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): 0% -> 100% of 3,734 boards.


## Over their raise: (1x) P (2x), (1x) P (3x) (2026-10-20)

Brill daily 2026-10-20, board 4 (IMP, all vul, dealer W): 1C P 2C
(inverted, 10+) and South, AKQJ85.QT8732.5.-, passed ("Defending:
nothing more to say", advances.bid) and passed again over 2NT-3NT.
Every other entrant bid (4S doubled made +1, 2S, 3C for the majors, 3S);
par NS 5HX/5SX -1, they make 3NT. Nothing was written for the direct
seat over a raise, so it fell to advances.bid.

Now, standard practice (not yet cited): a natural suit at the cheapest
level, five or more (six, or a good suit) with 10+ total points at the
two level, up to 16 HCP; at the three level six cards from 10 HCP, or
five with 14+ and not balanced; weak jumps with six and 4-10 as over
the opening; over the jump raise the three-level natural calls only.
The takeout double of the raise stays takeout-double.bid's; the cue bid
and 2NT are two-suited-overcalls.bid's (that hand now bids 3C, Michaels,
and 4S over partner's 3S: 4SX= +790 when our engine bids all four seats).

The first try allowed a five-card three-level overcall from 11 HCP
(the two-level overcall's minimum less one): on the tripwire the 3C
overcalls lost 25 contract IMPs and 29 against par (five-card suits on
11-13, a balanced 15 doubled for -800), so the three level needs six
or 14+ unbalanced. By rule after that (changed boards, IMPs gained in
contract errors / doubling errors / par distance): 2S 20 boards
-2/-10/0, 2H 6 +13/-5/+10, 2D 3 +4/+3/+1, 3C 26 +1/-28/-7, 3D 10
+16/+3/+17, 3H 25 +5/-11/-7, weak jumps 10 +14/+14/+4, over the jump
raise 7 +7/-8/+3. The doubling losses are mostly the opponents' (our
engine on both sides) not doubling a failing overcall. Several 2S
overcalls over an inverted minor raise were passed out or doubled
because opener has no rule after (1m) P (2m) 2S: a gap on the opening
side, not written here.

Tripwire (`compare --limit 50`, all scenarios, against main 2358856):
145 of 17,105 boards changed in 50 scenarios, all at the new calls.
Against BBA: errors -8,497 -> -8,461 (contract -7,228 -> -7,148,
doubling -1,269 -> -1,313), distance from par -6,907 -> -6,865 IMPs.

Not written: four of a suit over the raise, the cue of a raised major
(other major and a minor), and the passed hand's later balancing with a
6-6 hand after 2NT-3NT (the board's second pass; once it bids 3C at its
first turn that pass does not arise).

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

- Direct seat (1x) P: `hcp<=one_max` and now `hcp+length_points<=one_max`
  (GIB: 16- total points; ours read 0-20 declarer points). 43,991
  call-boards with a points difference, now none.
- Sandwich seat (1x) P (1y) P: 20 (GIB 20-), 7,981 -> 0.
- Over their raise, (1x) P (2x) P: one_max, 16 (GIB 16-), 1,203 -> 0;
  over the jump raise 20 (GIB 20-), 993 -> 0.

## The one-level overcall's HCP floor (Rick, GIB tree, 2026-11-25)

The one-level overcalls (direct and sandwich seat) show `hcp>=one_min-1`
(7) besides the 8 total points. Before, 8 total points let partner read
the overcall from 4 HCP (a long suit and nothing else), where GIB's
tree says 8-17 HCP, 9-19 total points (10,509 call-boards on agreed
paths, 21GF-GIB). A five-card overcall needs 7 HCP anyway; the
six-card suit with 6 HCP now makes a weak jump overcall
(KQJ954.32.432.32 over 1♦: 2♠). Our total-points floor stays a point
under GIB's (Rick's 8, BBA's Basic-Bridge meaning).

## Advancer over their new suit after our 1NT overcall (Brill gaps, 2026-11-27)

`(1x) 1N (2y)`: no rule existed, so partner's natural 2♠ over 1♣ 1NT 2♥
was read as nothing and the overcaller could not compete. As over their
raise: a five-card suit at the two level to play (8 or less), 3NT with 9+
and their suit held, else pass.

## Call-grid holes (2026-12-02)

(1m) 3m: a natural jump overcall in their minor, a good seven-card suit, 4-10 HCP. GIB: "Aggressive weak jump overcall, 7+, 10- HCP"; Brill's 1Mi rule set: Preemptive. Their 1m may be three cards. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## Lighter overcall floors, measured (rebalance step 3, 2026-12-03)

Card fields, default unchanged (Rick decides on style). Acting side's
contract errors, 100k random deals: `overcalls.one_level_min=7` -170
(halves -40 / -130), doubling -117; `=6` -406 (-125 / -281), doubling
-195; `overcalls.two_level_min=11` -360 (-222 / -138), par -792; `=10`
-949 (-526 / -423), par -1,304. Every lighter floor lost.

## Overcalls over 1m against BEN, and a dropped jump-overcall change (2026-12-04/05)

**Finding.** In a 10,000-board BEN match (s7), 338 boards where we passed
over 1C/1D and BEN acted cost -379 IMPs, but by the acting side's errors
our pass was the better call (BEN's contract errors after acting 473,
ours after passing 356). The IMPs go at the other table: our opening
side's judgment facing BEN's light overcall.

**Tried.** On 100,000 random deals: a 1-level major overcall on one top
honour and 10+ lost -162 (both halves), confirming the suit rule; the
vulnerable preempt floor applied to weak jump overcalls was flat (-9);
restricted to jumps over their major (branch `overcalls-1m`, b4ed321)
it scored +54 (post hoc).

**Dropped (Rick, 2026-12-05, decisions group 3c).** It was to become a
robot-card setting only if a BEN check confirmed it. The paired check
(b4ed321 against f7bc07a) gave -0.003 IMPs a board (95% -0.006 .. +0.001;
9 boards, -29), so nothing was merged. The branch stays for the record.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 2 cuts that sit at no band value against partner's likely floor or any existing card field for his call (opening, response, overcall, advance minimum, 1NT range): a different valuation, for the behaviour work.

## Advancing the 1NT overcall over their bid: game from 25 (Rick's study, 2026-12-10)

After our 15-18 1NT overcall and their two-level bid, the advancer
played at 8 HCP or less and bid 3NT with 9+ (game from 24 opposite the
15 floor). Rick asked for the cut to be studied: the band version (game
at 25: to play at 9 or less, 3NT from 10), today's 24, and a lower cut
(23: to play at 7 or less, 3NT from 8).

**100,000 random deals, both sets** (the acting side's contract errors,
p-weighted; halves even / odd):

| cut | offset 1 | offset 2 |
|---|---|---|
| 25 against 24 | +21.6 IMPs on 17 boards (+4.1 / +17.4, agree) | +18.7 IMPs on 17 boards (+13.9 / +4.8, agree) |
| 23 against 24 | -12.7 IMPs on 12 boards (+0.8 / -13.5, differ) | -24.8 IMPs on 17 boards (-14.6 / -10.2, agree) |

Taken as doubled (p = 1): 25 is +20 and +25 (the offset-2 halves +26 /
-1); 23 is -13 and -30.

**Expert play** (bridge_deals_db FullBoards, internal measurement only:
aggregates, no deals kept). Of 17,631 direct 1NT overcalls of a
one-level suit opening with the overcaller's 15-18 HCP, the overcalling
side declared 3NT on 3,353. 3NT made, by combined HCP, at the table and
double dummy on the same boards:

| combined HCP | boards | made (table) | made (DD) |
|---|---|---|---|
| 22 | 115 | 43% | 30% |
| 23 | 494 | 39% | 26% |
| 24 | 794 | 58% | 52% |
| 25 | 833 | 74% | 69% |
| 26 | 635 | 87% | 88% |
| 27 | 335 | 87% | 90% |

Experts bid it often at 24 and make it a little over half the time
(above the IMP break-even for a non-vulnerable game, about 45%), but
these are the boards where they chose 3NT, a selected sample; the
random deals, scored for the advancer's own calls, favour 25 on both
sets with agreeing halves, and 23 loses. Picked on the halves: game
from 25 (to play at 9 or less, 3NT from 10). No simulation was run.

Changed first calls (base -> new), offset 1: 3NT -> Pass after 1C 1N
2S (2), 1H 1N 2S (3), 1D 1N 2S, 1S 1N 2S, 1H 1N 2H (2); 3NT -> a
suit to play after 1D 1N 2S (3H), 1S 1N 2S (3C), 1C 1N 2C (2H), 1H 1N
2H (2S, 2); Pass -> 3C after 1H 1N 2H. Offset 2: 3NT -> Pass after
1H 1N 2H (2), 1C 1N 2S, 1D 1N 2S, 1S 1N 2S (2); 3NT -> a suit after
1H 1N 2S (3C), 1D 1N 2S (3H), 1D 1N 2H (2S); Pass -> a suit after
1S 1N 2S (3C), 1C 1N 2H (2S), 1H 1N 2H (2S, 4).

**BEN** (10,000 boards, 21GF-GIB, paired against the same rules without
the change): two boards change from this cut, both gains: 1C 1N 2S
3NT -> Pass (3NT down five, -500, became 2S making one under, +50:
+10 IMPs on the board, -12 to -2 against the other table's +100) and
1H 1N 2H 3NT -> Pass (-200 became their 4H down one, +50: +6 IMPs).
+16 IMPs on 2 boards (A's IMPs a board from boards.jsonl, with minus
without; first quoted as +17, the first board miscounted as +11).
Adopted.

**At IMPs** (Rick 2026-12-10: is the cut scoring-dependent, as the
vulnerable game at 24 is?). On the same deals scored as IMPs
(floor-runs/imp, i1/i2), the same 17 boards change on each set, and
25 against 24 scores exactly as before: +21.6 (+4.1 / +17.4) and +18.7
(+13.9 / +4.8). The rule does not read the scoring and the yardstick is
IMPs either way, so 24 does not win at IMPs. The cut stays 25 at both
scorings; it is not scoring-dependent.

## GIB gap scan, 2026-12-14

Rick, 2026-12-14, GIB tree (the GIB treatment on every card, 21GF-DEFAULT too): the preemptive jump overcalls past the three level. GIB's tree: `1C` 4D/4H/4S "Aggressive weak jump overcall, 7+, 11- HCP", 4C/5C/5D "Preempt, 8+". Written: four of a major with seven cards, up to 11 HCP, and something the plain seven-card three-level jump lacks: a side four-card suit (a 7-4 hand: `second_longest>=4`) or more playing strength (`losers<=5`, tuning `competitive.overcalls.direct.level_4.losers_max`); a flat seven-card hand stays at three. Five of a minor takes eight cards. Same vulnerable quality test as the three level. Four of a minor over a major is not written (GIB's 4m there is a cue or a splinter). The losers cut was tried at 0 (side suit only), 4, 5 and 6 on the study below and kept at 5, the only value that is not a loss. Tests in `overcalls.test`; tuning `competitive.overcalls.direct.level_4_7`, `level_4` and `level_5_8`.

**Measured** (2026-12-14, all 342 scenarios at `--limit 50`, 21GF-DEFAULT, base `origin/bottom-review` d3ba6ed against this branch, one binary, `--rules-at`; BBA's auctions as the reference; `errors_diff.py`, p default). 54 boards changed (halves 24 / 30), every one at a call the batch touches (the four- and five-level jumps in Game_Overcalls, Opps_Preemptive_Overcall, Tislevoll_after_Opps_Preempt and the like; the 3S/3H splinters of Reverse_By_Opener; the 2NT and natural overcalls over transfers; the balancing seat after the completed transfer). **Verdict: the acting side's contract errors +84.1 IMPs (+1.56/bd), halves +28.4 / +55.7, agree; taken as doubled (p = 1) +85.** The actor's doubling errors -48, distance from par +17. By first differing call (p-weighted): 1x P -> 4M/5m jump +26 (1S P -> 5C, 3 boards), +15 (1S P -> 4H, 7), +9 (1C 1H -> 4H, 7), 1D 1S -> 4S -10 (5 boards), 2S P P P -> 3C -9 (3 boards, balancing over a completed transfer).

**Measured** (2026-12-14, 2,000 deals, `rbb select` from the 10M index, all rotations: east 7+ cards in a major with up to 11 HCP, north 12-21; BBA's auctions on 21GF-DEFAULT both sides; base `origin/bottom-review` aed3a13 (which has the eight-card 4M of the first batch), variant this branch, `--rules-at`; `errors_diff.py`, p default; the overcalling side's contract errors). By the losers cut: `<=6` -172.8 IMPs (-0.62/bd, 277 boards, halves -51.0 / -121.8, agree), `<=4` -24.4 (halves +52.3 / -76.7), `<=0` (a side four-card suit only) -17.4 (halves +52.3 / -69.7), **`<=5` +1.5 IMPs (+0.01/bd, 177 boards, halves +57.6 / -56.0, differ: not settled; p = 1 -51)**. So the GIB treatment on the default card is neutral at best on double dummy: the 7-4 and strong-seven hands that go to four lose where the three level stops lower, and win where it makes. Kept on Rick's ruling (the GIB treatment); the cut can move with a sim or the expert measure.

## Sources

- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- Brill daily 2026-10-20, board 4 (the field's calls over 1C P 2C);
  the overcalls over a raise: standard practice, not yet cited;
  the three-level minimum from the tripwire above.
- GIB's bidding tree (BBO's `gibrest` service, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), compared on agreed paths (`probes/tools/gib_tree.py agreed`, 21GF-GIB, the top 5,000 positions of 100,000 random deals), and Rick 2026-11-25 (BIDDING-MODEL 4.3: settle the lower levels by the GIB comparison, not IMPs): the points tops on the passes in "Tops on the passes" above.
- GIB's tree (as above) and Rick 2026-11-25: the HCP floor in "The one-level overcall's HCP floor".
- The fourth seat after (1x) P (1N) (2026-11-26): standard practice, not yet cited, for the calls; their values from the random-deal measurement in that section (Random_Pavlicek_21GF, errors_diff.py); GIB's tree (`probes/tools/gib_tree.py show 1S-P-1N` and the others named there) for its ranges and differences.
- Brill daily problem boards, 2026-10-08..11-26 (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`, patterns F2/F3/F4): the field's calls at each position, scored at double dummy; GIB's tree at the same positions as a check (`gib_tree.py show`).
- Rebalance step 3 style A/B (2026-12-03): `compare --set` on 100k random deals against `rebal-games-runs/b4dac89.json`, `errors_diff.py`; runs in `bcc-worktrees/rebal-compete-runs/`.
- **2026-12-05, overcalls over 1m:** the s7 BEN match (BEN 0.9.0.5, GIB-BBO
  config, `probes/tools/match.py`), 100,000 random deals scored by
  `probes/tools/errors_diff.py`, and the paired BEN check of b4ed321; Rick's
  ruling 3c.

## A passed hand's 1NT: the natural 10-12 on the Brill cards (Rick's ruling 2026-12-22)

Brill daily 2026-12-21, IMP strongest hand board 3 (dealer N, none vul, P P
P 1S 1NT): Brill's 1NT is 10-12 balanced with a stopper in their suit. We
had only the Unusual 1NT (`two-suited-overcalls.bid`, a passed hand cannot
hold a natural 1NT) and the 15-17 natural, so partner was read as both
minors. New card field `nt_overcalls.passed_hand.treatment` (`unusual`,
the default and every card but Brill's: unchanged; `natural`: Brill and
Brill-GIB-BBO). With `natural`:

- the passed hand's direct 1NT over a one-level opening is read as balanced
  (or semi-balanced on cards with `semibalanced`), 10-12 HCP
  (`tuning competitive.nt_overcall.passed_hand.hcp_min/hcp_max`), a stopper
  in their suit, at most four cards in either major; the Unusual 1NT over
  a one-level opening (direct seat, passed hand) is off;
- advancer answers as to any natural notrump overcall: systems on
  (`nt_overcalls.direct.systems_on`, default on), at the shown range
  (`one-nt.bid`; Stayman, transfers, invitation and game bands count from
  10-12); advancer's own suit preference rules for the Unusual 1NT see no
  minors, so they do not fire. Only the direct seat is changed: the
  passed hand's sandwich-seat 1NT (`1x P 1y 1NT`) stays the Unusual 1NT.
- **We do not bid it ourselves** (`tuning ...passed_hand.own_call`, false):
  targeted paired test, rbb 0.32.0, Brill-GIB-BBO both pairs, brill tuning,
  2,000 Pavlicek boards chosen with `rbb select` (West a 12-17 one-suiter
  opening 1S/1H in fourth seat after three passes, North 10-11 HCP
  balanced, East and South 0-11), IMPs, every vulnerability, halves
  independent of it: the 10-12 1NT changed 324 boards for **-307.4 IMPs (halves
  -195.6 / -111.8, agree)**, vulnerable -247.9, non-vulnerable -59.5; the
  first differing calls `1S: P -> 1N` -196 (128 boards) and `1H: P -> 1N` -123
  (139). Narrowed to 11-12: 189 boards, -106.6 (-63.8 / -42.8); to 12 alone:
  62 boards, +9.8 (+10.7 / -0.9, halves differ). The rule therefore reads
  partner's 1NT and never chooses it by default; `own_call` true makes it
  bid at `hcp_min`..`hcp_max`. The default-card runs are untouched (the field
  is `unusual` there, a tripwire).
- What GIB does is not on disk for this position (the archived tree has no
  passed-hand notrump overcall node); not fetched.

Cases: `overcalls.test`, the section of the same title. Sources: Rick's
ruling 2026-12-22 (approval of the Brill daily 2026-12-21 fixes); Brill
`/explain` of the 1NT on the IMP strongest hand board 3 (10-12 balanced with
a spade stopper); the targeted test above.


## 1NT overcall with a singleton honour (Rick, 2026-12-22)

Brill daily 2026-12-22, board 8: K.AKJT.Q853.KQ62 over (P)(P) 1H took the
"any 18+" takeout double; Rick: 1NT, 15-18 HCP, a stopper, balanced
allowing a singleton A, K or Q. `nt_single` (overcalls.bid) adds exactly
one singleton, an honour, no suit over five and never two fives (so
4-4-4-1 and 5-4-3-1 with the honour) to both 1NT overcall rules and their
readings; the global `balanced` is unchanged (only this call's notion).
Open question: the Brill and Brill-GIB-BBO cards play the direct 1NT at
15-17 (Brill `/explain`), so the 18-count on this board still doubles there;
21GF cards bid 1NT (15-18).

## Sources (addendum)
Rick, 2026-12-22 (this ruling; board 8). Standard practice, not yet cited.

## A five-card major in the 1NT overcall (Rick 2027-01-01, competition corpus board 58)

The 1NT overcall (direct seat, and the passed hand's natural 1NT) took
`S<=4, H<=4`, so a 3-5-2-3 16-count overcalled 1H. It now takes a
five-card major exactly where the card's 1NT opening does:
`notrump.one_nt.five_card_major` is not `never` (`one-nt.bid`), read
as a parameter here. With `never` the four-card limit stays. The
Precision cards take the same opening field, so they follow.

- Board 58 (E deals, all vulnerable; N AKJ982..T95.KJ74, S
  765.AKJ85.A4.AT8, E opens 1D): 1D 1NT P 2H (transfer) P 2S, and the
  auction reaches 6S, which makes and is par. Before, 1D 1H P 1S P
  passed out at 1S (12 tricks).
- Only to 16 HCP (the overcall's ceiling): the first cut let 17-18 HCP
  with a five-card major overcall 1NT too, and the Too_Strong_for_Overcall
  boards lost their double-then-suit games (b36, b38, b39: 4S/4H became
  1NT or 2H/3NT, 19 changed boards in the eleven overcall scenarios).
  Above 16 the hand doubles and bids its suit, as before. Four-card-major
  hands keep the 15-18 range.
- Responder's side needs nothing new: systems are on over the 1NT
  overcall (`nt1`), Stayman's 2H answer already reads "4+ hearts", and
  Jacoby transfers do not care how many the overcaller holds.
- Changed test: the 21GF-GIB line `KQ.AJ932.KQ2.J52 | 1D` expected 1H;
  the card's five_card_major is `sometimes`, so it is 1NT now (the
  Brill card already bid 1NT there).
- Not done: the 1NT text says nothing about a possible five-card major,
  and the read shape for advancer stays "balanced" (1-8 in each suit).
- Question for Rick: should a five-card major overcall 1NT only with
  stoppers and a flat hand (as opening 1NT 5332 does), or also 5-4-2-2,
  which `allow_5422` controls for the opening? Now: balanced or one
  singleton honour only, as before.

### Sources (addendum, 2027-01-01)

- Rick 2027-01-01 (board 58): the overcall follows the card's opening.
  Standard practice for a five-card major in a balanced 1NT overcall;
  not yet cited to a book.
