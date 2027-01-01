# Takeout doubles (`takeout-double.bid`): notes

The direct double of a one-level opening, advancer's replies, and the
doubler's rebid. Cases: `takeout-double.test`.

## Guidance (Rick, 2026-09-22)

- **12 total points with three or more cards in every unbid suit.**
- **18+ total points doubles whatever the shape**, including with a long
  strong suit: too strong to overcall is double first, then bid the suit.
  That is why the double's second branch starts one point above the
  overcall maximum (`overcalls.one_level_max` + 1).
- **Advancer answers on the standard ladder**: the cheapest suit is 0-8,
  a jump 9-11, and the cue bid of their suit 12+ and forcing to game.
  (BBA's own ladder is 0-10 / 7-12 / 10+, which we did not copy.)
- Advancer bids his longest suit, majors first, and the cheaper of two
  equal suits.
- **The doubler passes a minimum** and shows his extra values afterwards:
  18-19 raises one level, 20-21 two, 22+ bids the major game, and a
  five-card suit of his own is bid at the cheapest level.

## Evidence

From `bba-cli --all-meanings` on the two Basic scenarios:

- **(1x) X** — "takeout double", 12-37 total points, 3+ in each unbid
  suit and at most four of theirs. The hands were 10-18 HCP, median 13,
  and typically 4-4-3 or 4-3-3 in the unbid suits.
- **(1x) X (P)** — advancer: a minimum suit bid 0-10 total points with
  4+; a jump 7-12; the cue bid "strength cue bid", 10+.

The double is what BBA does with most 12-17 balanced-ish hands short in
their suit: it is the single largest divergence in these two scenarios
(424 of the 1,000 boards diverged at call 2 with BBA doubling and us
passing). Adding it took call-2 agreement from 46.6% to 87.5%.

## Accepted differences from BBA

- Our ladder starts the jump at 9 and the cue bid at 12; BBA's bands
  overlap (7-12 for a jump, 10+ for the cue bid), so boundary hands
  differ.
- BBA doubles some 10-11 HCP hands with shape that we pass, and passes
  some 12-counts with a five-card suit that we double.
- We require three cards in every unbid suit; BBA's meaning allows a
  doubleton in an unbid minor on stronger hands.

Advancer when RHO does not pass is written too: a free bid needs 6+ at
the one level and 8+ higher, the cue bid is still 12+, and over a
redouble advancer names his cheapest four-card suit however weak. That
alone took Basic_Takeout_Double from 71.3% to 72.5% of calls and its
contracts from 5.6% to 7.4%.

## Gaps and open questions

- **Responsive doubles** are in `responsive-doubles.bid`, switched on by
  `doubles.responsive.play` — the 21GF cards play them, Basic-Bridge does
  not, so on this card a double by advancer over their raise still has no
  rule.
- The **penalty pass** of a takeout double with length in their suit.
- Doubles of anything but a one-level suit opening: weak twos, preempts,
  1NT, and the **balancing double**.
- Advancer's rebid after the cue bid (the cue sets `forcing=game`, so the
  base rule bids game in the agreed suit or 3NT).

## Advancer, probed (2026-09-25, `probes/advance-1S-X.toml`)

2,000 random advancer hands after 1S X P (Basic-Bridge). Agreement
before: 45%; after: 55%. Corpus: -162,699 -> -162,394 (+305).
- **3NT with 12+ and their suit stopped** (no four-card unbid major),
  where we cue-bid. Worth +72 alone. **For Rick:** this overrides "the
  cue bid is 12+" for hands with a stopper. Test 19 now expects 3NT.
- **No four-card suit to name** (four of their suit, say): BBA bids the
  cheapest three-card suit. We had no call.
- **1NT is 7-10 HCP** with a stopper. Total points put 5-3-3-2 hands
  with nine or ten out of range, leaving them no call.
- **Jumps:** BBA does not jump with four cards and 9 HCP. It jumps with
  five from about 8, or four with 10-11. Four cards and 9 now bid at the
  cheapest level.

Not done: BBA's penalty pass with long strong trumps; the rest of the
disagreement is mostly the level with 9-11 (2S cue vs 3H...).
- **Their suit is not an unbid major** (2026-09-25). The advances in a
  minor said S<=3, H<=3, meant to prefer an unbid major. That left four
  of their suit (spades over 1S) with no call: 177 corpus boards. The
  guards now read `S<=3 | x is S`. The heart advance says the same about
  spades. Corpus: -162,394 -> -162,157.

## The double itself, probed over 1S (2026-09-25, `probes/tod-1S.toml`)

2,500 hands with three or fewer spades and 9-19 HCP over 1S: 80%
agreement. BBA's threshold is HCP by shortness. With a singleton in
their suit it doubles from 10-11 HCP (and prefers the double to a
two-level minor overcall at 11-14). With a doubleton it doubles from
12 HCP; 11 with a five-card suit passes, where our total points double.
Tried against par:

| Change | IMPs |
|---|---|
| 12 HCP, or 10 with a singleton | -314 |
| Our 12 total points, plus 10 HCP with a singleton | -380 |
| Two-level overcalls on three of the top five honours instead of four | -285 |

Ours stays in all three.

## The power double in HCP (2026-09-27)

Step a of the Law of Total Tricks work (Basic_Takeout_Double 193). The
double's second meaning was "18+ total points, any shape". Length
points can add nine to an unknown hand, so no HCP limit could ever rule
the power hand out, and the double never collapsed to "three or more
in the unbid suits". BBA (`probes/tools/takeout_shape.py` and a scan
of 913 auctions where the doubler, free to pass, then bids a new suit
or notrump): its power double steps up at 17 **HCP** (12-14: 103
hands, the competitive minimum; 15: 9; 16: 5; 17: 129; 18: 268), and
counted as HCP plus length the same hands show no step. Rick: treat it
as a likelihood, accepting the rare distributional power double below
17 that the inference will misread.

| power branch | full corpus (par / side) | Basic_* competitive |
|---|---|---|
| 18+ HCP, overcall to 17 | -937 / -2,176 | -3 / -26 |
| 17+ HCP, overcall to 17 (overlap) | +13 / -171 | -11 / -11 |
| 17+ HCP, overcall to 16 | +1 / +154 | -11 / -11 |

Kept: 17+ HCP with the overcall to 16 (`one_level_max` default 16),
neutral on its own; its value is the inferences it allows. **For
Rick:** this lowers the overcall ceiling from 17 to 16 HCP; the
fallback is the overlap version (overcall to 17), -171 by side.

## Step c: the doubler's pass denies the power double (2026-09-27)

For the double to collapse to its shape, a pass must deny 17+ HCP.

- The doubler's rebids after an advance: the "minimum" pass is now 16
  HCP or less (was 17 total points); the strong actions are "18 total
  points, or 17 HCP". Moving the ladder wholly to HCP lost (-38 by par
  distance, -327 by side: 15-16 counts with a long suit stopped bidding
  it); the mixed version is neutral (+1 / -58).
- After advancer's cue bid and opener's rebid (1♥ (X) P (2♥) 3♥, board
  193) there was no rule. Now: double with 17+; pass with 16 or less
  (BBA's forcing pass, and ours where the force allows it); where the
  game force rules the pass out, a four-card suit or notrump. The suit
  bids rank **below** the pass, so a pass denies only the power hand:
  ranked above it, the pass also denied every four-card suit and read
  South as exactly 3-4-3-3. Full corpus +100 / +139, Basic_*
  competitive +17 / +24.

On board 193, North now reads South's pass as 0-16 HCP with three or
more spades, diamonds and clubs.

## The second double, (1x) X (2x) P (P) X (2026-09-27)

Ticket basic-takeout-double-b89: our West raised 1♠–X–2♠ at once
(BBA passed and bid 2♠ a round later), and Rick asked whether that shut
North–South out of their club fit. It did not in BBA's hands: given
`1S X 2S`, bba-cli goes on `P P X P 3C`, the same +130 as its own
auction. What shut us out was our doubler's pass. The second double
(12+, short in their suit) had been left out on 2026-09-25 as costing
~1,500 IMPs against par, but advancer had no rule after it and left
every one in for penalty. With takeout answers (longest unbid suit, a
major first; pass with five trumps and 5+):

| doubler shows | full corpus (par / side) | boards |
|---|---|---|
| **x<=1, 12+ (kept)** | **+169 / +377** | 212 |
| x<=2, 12+ | +159 / +515 | 372 |
| x<=1, 14+ | +136 / +244 | 124 |

Both yardsticks agree on all three; the singleton version is best by
par. Advancer with 4-4 in the minors bids 3♦ (3♣ measured 6 IMPs
worse on both, noise). Board 89 now goes `1S X 2S P P X P 3D`, +110
against BBA's +130.

## Wasted honours in their suit (2026-09-27)

Ticket basic-takeout-double-b60: South doubled 1♠ with
QT.J95.KJ95.KQT2 (12 HCP, NS vulnerable), BBA passed. Rick asked how
BBA values such hands: his instinct was that the QT is not worth two
points, that the tens and nines should help, and that a shape double
wants 13+ dummy points.

`probes/td-1S-shape.toml`: 500 hands, 10-15 HCP, a doubleton spade and
three or more in the other suits, over 1♠, all four vulnerabilities.
Without a five-card minor:

| spade holding | 12 HCP | 13 HCP |
|---|---|---|
| no honour | X 12 | X 13 |
| A or K (with or without J) | X 10 | X 13 |
| Q or J alone | **P 10** | X 7 |

So BBA marks a lone queen or jack in a doubleton of their suit down by
about a point, and the same at every vulnerability. It gives no
visible credit for tens and nines here (QT passes like Q2), and a 12
count with a doubleton and nothing wasted doubles: it does not ask for
13 dummy points.

Played at every vulnerability the discount splits the yardsticks: +418
par, −218 side IMPs (360 boards). By the doubler's vulnerability:

| doubler / opponents | boards | side | par |
|---|---|---|---|
| nv / nv | 82 | −78 | +94 |
| nv / vul | 83 | −104 | +137 |
| **vul / nv** | 96 | **+3** | **+101** |
| vul / vul | 99 | −39 | +86 |

Only at unfavourable do both agree, which is where Rick's "especially
vulnerable" pointed. Kept there: +103 par, +23 side (108 boards).
Elsewhere the light double wins by side IMPs (it gets us into the
auction). Board 60 now passes 1♠ as BBA does.

## After the redouble (2026-09-27)

Ticket basic-takeout-double-b197: `1S X XX P P P`, −520. Two holes:

- Advancer's rules after the redouble kept `S<=3, H<=3` on the minor
  suits, meant to send four-card majors to the major but also blocking
  a minor when the four spades were *their* suit. North,
  J975.JT.KQ972.87, had to pass; BBA bids 2♦ (`rbb probe`, prefix
  `1S X XX`). Now `S<=3 | x is S`, like the other advance rules.
- The doubler had no rule after `(1x) X (XX) P (P)` and sat in the
  redouble. Advancer's pass there says no four-card suit to name, so
  the doubler now runs to his cheapest four-card suit (partner
  corrects), and leaves it in only with four of their suit.

Full corpus: +2,567 par, +4,771 side IMPs (604 boards).

## Game in a known fit; minors up the line (2026-09-27)

Ticket basic-takeout-double-b455: `1H X P 2H 3H 4D P`, and North, with
five spades opposite a double that promised three, had no rule in a
game force. The game-force fallback in base.bid knew only the agreed
suit and 3NT; it now also bids game in an eight-card fit that has been
shown but not agreed (a major ahead of 3NT, a minor after it). The
doubler shows four-card minors up the line (clubs with 4-4).
Full corpus: +1,392 par, +1,698 side IMPs (1,049 boards). One test
changed: 2C 2D 2H with three hearts and 8 HCP now bids 4♥, not the
fallback 3NT.

## The strong balanced double when they raise (2026-10-05)

`(1x) X (P) 1y (2x)`: the doubler with 18-19 balanced and their suit
stopped bids 2NT, as without their raise (BBA bids it: We_Overcall_1N
board 343). Found by the Raptor self A/B (raptor.notes.md), where the
strong balanced hands double instead of overcalling 1NT; before, the
doubler passed.

## The double is read as the unbid suits (Rick, GIB tree, 2026-11-25)

The takeout double of a one-level opening ("the unbid suits and 12+,
or any 17+") narrowed no length: a range cannot hold the "or". It is
now read as the normal double, 3-4 in an unbid major, 3-5 in an unbid
minor, 12+ total points (GIB's tree: 3-4 / 3-5, 2- in theirs). The
power double still makes the call and shows itself by bidding again;
until then partner counts on the unbid suits (Rick's 3.6: freaks and
strong hands borrow a normal call). Lengths min-wide on agreed paths:
6,214 call-boards, now none (the maxima were added after that run).

Test changed: QJ32.K84.T54.932 after 1♥ X 2♥ now competes 2♠
(total-tricks.bid, eight trumps known), where the test said pass. GIB's
tree bids it: 2♠ there is 4+ spades, 6-12 total points.

Open for Rick: the power doubler's next bid is read on top of the
double (after 1♦ X P 1♠ P 2♣ the doubler reads ♠3-5, ♥3-4), which is
wrong when the power hand is short in a suit.

How it is written: a second rule for the same call, never chosen
(`when bare(C), !bare(C)`: no hand meets it, and a reader cannot judge
it, so it stays possible when the call is read), one priority above the
rule that bids. Partner reads the call by the higher rule alone
(docs/LANGUAGE.md section 8), so the description narrows and no call
changes (BIDDING-MODEL 3.6; the idiom of rkcb-1430.bid). The cost: these
calls count in compare's "calls read as a higher rule than chose them".

**Short in their suit** (2026-11-26, the top 20,000 positions): the
description now also says two or fewer in their suit (GIB 2-; ours read
0-4, 6,214 call-boards "max-wide" on the twelve direct doubles of one
of a suit). The licence is unchanged: a 4-3-3-3 with three of theirs
and 12-14 still doubles, and partner plans on the normal shape (3.6).
The reopening double (balancing.bid) was checked too: ours reads 3-4 in
an unbid major and 3-5 in a minor where GIB says 3+, narrower, and its
6-7 HCP floor against GIB's 9 is the licence's 8 total points (Rick,
2026-09-22), so it is left. Measured (top 20,000): 6,214 call-boards wide in their suit -> 6.

## The power double converts (Rick, 2026-11-25)

A double is read as takeout. When the doubler then shows a suit of his
own or bids notrump, it converts to a power double: the takeout double's
shape and strength no longer hold, and the hand shows what an overcall of
that suit (or a 1NT overcall) would, with more strength: 18+ for a suit
(GIB may say 17+), and 19-21 for notrump, since our 1NT overcall is 15-18
(`hcp>nt_max, hcp<=nt_max+3`, from the card's 1NT overcall range). Every
suit and notrump rebid of the doubler carries `converts X` (engine
0.20.0), so partner reads the seat again without the double's meaning;
what the double denied stays. Raises of advancer's suit and cue bids do
not convert: the takeout shape still holds.

- `takeout-double.test`: the 2NT case after 1♣ X P 1♥ 2♣ now holds 19
  (K73.A5.AQ87.AQJ2); with 18 and clubs stopped the hand overcalls 1NT.
- The reopening double's notrump rebid uses the same range for now; a
  balancing 1NT's range differs, which may want its own band.

## The reopening double has its own advances (Rick, 2026-11-26)

The contexts here no longer carry the balancing spelling `(1x) P (P) X
(P)` for advancer and the doubler's rebid: partner subtracts the king
the reopening doubler borrowed, so those ranges are three points up for
advancer and three down for the doubler, in balancing.bid
(balancing.notes.md, "Borrowing a king"). The contexts where RHO bids
or redoubles over the reopening double still carry it.

## The doubler in the pass-out seat after their new suit (Rick, 2026-11-27)

Brill daily 2026-11-26, board 1, dealer North, none vul: P (1♣) X (2♥,
announced "6+ H, 6-9 hcp") P (P), and Rusty, South, passed with
QJ86.QJ.AKQJ5.K9 (19 HCP). Rick: "we have 20 total points and don't bid
again after LHO's weak bid. we should X here to show the other two
suits." No rule covered the seat: the rebid contexts after their new
suit were written for opener bidding again (`!rho.last=P`), so the
doubler passed by advances.bid's catch-all, and a double there was read
as penalty (penalty-doubles.bid).

Now `(1x) X (1y) P (P)`, `(1x) X (2y) P (P)` and `(1x) X (3y) P (P)`,
y a new suit:

| call | shows | why |
|---|---|---|
| X | 4+ in both unbid suits, 3- of theirs, 17+ total points, or 15+ with a singleton of theirs (5-5 or 6-4) | partner has passed, and the double takes the auction a level up: extras, more than GIB's 17+ only with the shape |
| cheapest suit | five or more, 18+ (17 HCP), converts X | the power double's suit, as when opener bids again |
| cheapest NT | balanced, 19-21 (`nt_max`+1..+3), responder's suit stopped, converts X; priority over X | the power double's notrump; the opening lead comes through responder's suit, so that stopper is the one asked |
| P | 17 or less | the rest |

Over their jump to three, `(1x) X (3y) P (P)`, every action is two
points higher: X 19+ (17+ with the singleton), a suit 20+ with five or
18+ with six, pass 19 or less; notrump stays 19-21 (it is 3NT).

X ranks first, so 5-4 in the two unbid suits doubles rather than bid the
five (partner may hold the other). Advancer answers the second double:
pass with five of responder's suit (penalty), else the longer unbid suit
(a major on a tie), a jump with 8+ total points.

No cue bid: partner has passed twice, so a huge hand doubles or bids its
suit, and a cue would need answers we have not written.

GIB's tree (`gib_tree.py show P-1C-D-2H-P-P`, archived): X 4 ♠, 4-5 ♦,
3-4 ♥, 2- ♣, 17+ total points; P 12-17; 2♠ 5+, 18+; 3♦ 6+, 18-20; 2NT
21-23 balanced, clubs and hearts stopped. Ours after the change: X ♠4
♥3 ♦4-5 ♣1-2, 17+ declarer points (the ♥3 is the first double's 3-4
with the new 3-); P 17 or less; 2♠ 5+ 18+; 3♦ five cards (GIB six);
2NT 19-21 (GIB 21-23: ours is the power double's range, Rick
2026-11-25). Our hand has two hearts, so the first double was already
the least lie (BIDDING-MODEL 3.6); the reading assumes three.

Our own engine never reaches the seat: our responder's jump after a
double is fit-showing (forcing) and a non-jump new suit is forcing, so
opener always bids again. BBA reaches it on 7 of the 17,155 tripwire
boards and 84 of 100,000 random deals; ours on none. To make it arise
in self-play, `vs_to_double.jump_shift = weak` (after-interference.bid,
new) gives the opponents weak jump shifts over a double.

Open (engine): with Brill's meanings (`--meanings '["","3+ clubs","","6+ H,
6-9 hcp"]'` on 21GF-GIB) our reading of their 2♥ stays the fit-showing
jump, narrowed by the text: 6-9 HCP and six hearts, but still four or
more clubs, `trump ♣` and F1 for their side. The text does not
contradict the rule arithmetically (the rule's floor is 10 total
points, which 6-9 HCP with six hearts can reach), so the engine
narrows instead of replacing, and the club length the text never
mentions stays. The doubler's call is X either way.

**Measured (2026-11-27, engine `freak-patterns`, 21GF-DEFAULT against
21GF-GIB):**

- `bid test`, whole pack: 3,413 cases, 3,408 pass; the 5 failures are
  the known serious-3nt ones.
- Tripwire, `compare --limit 50` (17,155 boards): no auction of ours
  changed. In replay one call changed, on Minor_Suit_Opener 1 (1♦ X 2♥
  P P with Q97.KQ4.AT.AQ754): 3♣ now, as BBA bids.
- 100,000 random deals as dealt: no board changed (we never reach the
  seat); in replay 32 more calls agree with BBA (853,378 to 853,410).
- With `--set vs_to_double.jump_shift=weak` (both pairs), 127 of the
  100,000 boards reach the seat; against the same run without these
  rebids (weak jumps on in both), 23 boards changed. The acting side's
  contract errors: -35 IMPs (halves -40 / +5, they differ: noise);
  distance from par +31, doubling errors of the acting side +33. The
  second double over a two-level jump gained (+11 on 3 boards);
  single-board losses on 3NT, 4♦ and 3♥ over a three-level jump. A
  first version with the two-level floors at three as well lost -58 on
  30 boards with the halves agreeing, which is why the three-level
  block asks for two points more.
- The weak jump shifts themselves (`vs_to_double.jump_shift=weak` on
  both pairs, against fit-showing jumps on the same deals): 369 boards
  changed, the acting side's contract errors -295 (halves agree), the
  jumps 1♠ X 3♣ / 1♥ X 3♦ / 1♠ X 3♥ losing most. Not a verdict on the
  convention (its own notes), only on our three-level weak jumps over
  a double, which want seven cards or a lower top: open question.

## The doubler again: minors over their raise, game opposite the jump (Brill gaps, 2026-11-27)

- `(1x) X (2x) P (P)`: the minors at the three level, five with 17+ or six
  with 16+ (1♥ X 2♥ P P with KJ3.QT.AKQ8432.Q: 3♦; with AQ6.T84.AJ.AKJT6:
  3♣). Only the majors were written (16+ and five).
- `(1x) X (P) 2y (P)` after the jump advance (`partner.jumped`): game in a
  six-card major with 18+ total points (1♣ X P 2♦ P with A.AKQ98765.K.J87:
  4♥; we bid 2♥, field 4♥).

## Both majors over a minor (Rick, 2026-11-28)

Over 1♣ or 1♦, four-four or better in the majors doubles even with a
doubleton in the other minor (at most three of theirs). Before this the
double needed three cards in every unbid suit, so AJ32.AQ86.42.Q87
passed over 1♣. In the Brill dailies the field doubled it, 12 of 21
tables. On 100,000 random deals (comp-sellout, base 17aacbf) it lost 48
IMPs over 165 boards (over 1♦ −37 on 82, over 1♣ −11 on 83). Rick
ruled to keep it as the common treatment and to fix the follow-ups in
the top work, under the common-floors ruling. The reading partner uses
(the priority-1 rule) also allows it.

Measured again on comp-sellout2 (100,000 random deals, base `bottom-review`
83c9b2b, `errors_diff.py`): 169 boards change, the actor's contract
errors −41 IMPs (halves −23 / −18), distance from par +31. Over 1♦
P -> X −52 on 82 boards; over 1♣ +10 on 83.

## A redouble of our double of their two suits (2026-11-30)

After (1x) P (1y) X (XX), advancer had only the free bids (7+), so the
redouble was passed out: one of their suit redoubled made 73 times in 82
on 100,000 random deals (base bottom-review b450f66). Now advancer names
a four-card unbid suit however weak, and with none he passes. The
doubler then runs to his cheapest unbid four-card suit; he leaves it in
with four of their last suit. This mirrors the direct seat's (1x) X (XX)
structure above. On the same deals the actor's doubling errors improve
by **+1017 IMPs** over 90 boards (halves +440 / +577, agree), most of
the doubling queue branch's +1623 (penalty-doubles.notes.md).

## Call-grid holes (2026-12-02)

Not added: (1C) X (P) 2D, the jump in diamonds (GIB: "Jump new suit, 4+ D, 9-12"). Measured twice on 100,000 random deals, it lost: -52 IMPs on 8 boards, then -39 on 11 boards with balanced hands left to 1NT. Those hands do better with 1NT or 1D. Not added: (1H) X (P) 3H. GIB says only "11+ total points" and no agreement is clear; 13 boards in the Brill field reached it, and none bid it. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.
## The double of their limit raise (2026-12-02, brill-conv)

(1M) P (3M) X, direct or in the pass-out seat, is takeout: the other major, three in each minor, 16+ HCP and a singleton or void (much sounder than Brill's 13 total points: at 13 HCP the doubles lost 80 IMPs of the doubler's contract errors on 30 of 100,000 random deals, both halves, and at 15 HCP or 13 with shortness still 56 on the 21GF deals; at 16 with shortness +17 on 5 boards). The rule's main job is reading partner's double as takeout, at most two of their major (Brill: "T/O", `H >= 4 and C >= 3 and D >= 3 and totalpoints >= 13` over 1♠-P-3♠). penalty-doubles.bid read it as penalty and partner sat (Brill problem boards, 1S-P-3S-X-P). Advancer answers as over the two-level raise; the minor-suit three-level raise is left out (no takeout double there yet). For every card: standard practice, not yet cited beyond Brill's tree.

## Three of their major (rebalance step 3, 2026-12-02)

The takeout double of a major with three or more of theirs now needs
15+ total points (`when`, so the double's reading is unchanged: partner
already read 2- in their suit, GIB's tree). Against BEN the minimum
double with three of their major was the costliest takeout double (ck2
takeout-double:45, 38 X->Pass boards). 100k random deals: **+430** on
the acting side's contract errors (halves +251 / +179), doubling -241,
par -13. Written as `shows` it changed the ranking against the overcall
(KJ432.JT.A85.Q94 over 1H doubled); as `when` it does not.

**The floor checked again (2026-12-03).** The BEN check of step 3 (s3)
showed 42 boards where Rusty passes and BEN doubles over 1M (-84 IMPs);
29 hold three or more of their major, all flat (no side shortness), at
12-14 points (-40 IMPs). Lower floors on 100k random deals, against the
step 3 final run (79194a3), the acting side's contract errors:

| Floor | Boards | Contract (halves) | Doubling | Par | BEN boards now doubled |
|---|---|---|---|---|---|
| 14 | 136 | -40 (-34 / -6) | -18 | -10 | 10, -8 IMPs at stake |
| 13 | 330 | -246 (-168 / -78) | +134 | -3 | 22, -28 IMPs at stake |

Both lose, so 15 stays. A shortness exception was not run: none of
the BEN boards has a short side suit. The BEN cost is about 1 IMP a
board on few boards; the random deals say the pass is right.

## Phase A: card fields read (2026-12-05)

The minimum double (`hcp<=16`) and the strong double then a suit
(`hcp>=17`) read the module's `oc_max` (`overcalls.one_level_max`, 16),
which it declared but used once.

## The doubler raises advancer's free bid (Rick, 2026-12-07)

Rick's ruling: after 1♣ X 1♦ 1♥ P (and the same class, the doubler
raising advancer's free suit bid over responder's bid) the doubler with
four trumps raises. The free bid is limited (here 6-11 total points over
a one-level response, 8-11 over a two-level one: the cue bid takes 12+),
so the raise shows more than a minimum and invites; advancer accepts
with the top of his free bid. Before this the doubler had no raise
(advances.bid's "No further bid"), so K642.KJ83.AQ84.6 passed
(total-tricks.notes.md, "The hedge rule's rank").

- Over a one-level response: the single raise is four trumps and 15-17
  support points (`tp`), invitational; advancer bids game from 9 total
  points (the top of 6-11) and passes below.
- 18+ with four trumps bids game, over a one- or two-level response.
  When the single raise is already game (1♠ X 2♠ 3♥) the raise to 4♥
  takes 15+.
- Over a two-level response no invitation is written: the single raise
  to three is the Law's compete (nine trumps, to play), and the
  invitation would make the Law's 3x read as 15-17 and be accepted. The
  game reads the Law's ten-trump compete as well (`| lott_four(z)`).
- Majors only. Not after a balancing double (balancing.bid).
- The values are tuning keys (`doubles.takeout.free_bid_raise.*`: 15,
  17, accept 9).

Rick's premise was a 0-8 free bid; ours reads 6-11 (6+ below the 12+
cue). The ranges above are sized to ours: the uncontested raise is
18-19 opposite 0-8, and a free bid holds about three points more.

Measured (rbb 374ba1b, one binary; base bottom-review d21e4ec):
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 40
  boards change; the acting side's contract errors (p-weighted) +90.4
  IMPs, halves +63.9 / +26.5, which agree (p = 1: +66; distance from
  par +103). By position: the games gain (2♠ 3♥ P -> 4♥ +39 on 10
  boards, 3♠ -> 4♠ over 2♦ 2♠, 1♥ 1♠, 2♣ 2♠ and 2♥ 2♠ +45 on 8), the
  invitation itself loses a little (1♥ 1♠ P -> 2♠ -12 on 13 boards).
- Tripwire, 342 scenarios: 2 of 17,205 auctions change in the first
  50 boards a scenario, both 1♠ X 2♠ 3♥ P -> 4♥ (After_Partner_Takeout_Double).
- BEN, 10,000 Pavlicek boards (21GF-GIB, meanings): one board changes,
  0 IMPs (-1.168 IMPs a board, as the base). Adopted.

Open for Rick: the minor free bids (no raise written); whether the
invitation's small loss (13 boards, -12) means 15 is a point light.


## The doubler at the top: the raise of the forced advance, and 18+ over their raise (Rick, 2026-12-08)

Rick's ruling, from the Brill strongest-hand dailies of 2026-12-07,
where a strong doubler stopped at a floor or fallback rule:

- **The raise of the forced advance.** 1♣ X P 1♥ P with
  AJ76.AK72.KJ4.82 (16 HCP, four hearts) passed (IMP-strong b1): the
  pass then read as 0-16 and the 2♥ raise took 17-19. Now, with four
  trumps, 16-18 total points (HCP and length, as the rest of the ladder)
  raises one level, 19-21 jumps, 22+ bids game in a major. Over a
  two-level forced advance (1♠ X P 2♥ P, not a jump) the same ladder:
  16-18 raises to three, 19+ bids game in a major (a minor raises to
  three, below 3NT). Opposite the jump advance (9-11) the strong raise
  is unchanged.
- **18+ when they raise over the double.** 2♠ X 3♠ P P with
  72.AK5.AQ9.AKJ82 (21 HCP) passed (IMP-strong b4) by advances.bid's
  "No further bid": nothing was written for (1x) X (3x) P (P) or
  (2x) X (3x) P (P). Now 18+ total points doubles again (still for
  takeout, extra values; three of their suit at most), or bids a
  five-card major at the three level or a six-card suit at the four
  level. Advancer answers the second double as takeout: a pass with
  four of their suit, or three and 5+ HCP; 3NT with a stopper and 6+;
  else a four-card major, else the longest minor.
- Tuning: `doubles.takeout.rebid.forced_raise.points_min` (16),
  `doubles.takeout.rebid.forced_jump_raise.points_min` (19),
  `doubles.takeout.rebid.support.points_max` (21, game above it),
  `doubles.takeout.second_call.raised_re_entry.points_min` (18, read by
  takeout-double.bid and vs-preempts.bid). The old
  `rebid.support_17` / `support_20` keys are gone.
- Consistent with the raise of the free bid (2026-12-07): the free bid
  (6-11) holds about three points more than the forced one (0-8), and
  its invitation starts at 15 against the forced raise's 16; game in
  both lands near 25 combined. The free raise counts support points
  (`tp`); the forced raise counts total points, as the ladder did and
  as the minimum-pass test (AJ82.4.KQ63.K872, 13 HCP and a singleton
  heart, 1♥ X P 1♠ P passes) asserts. Which measure to use is open.

Measured 2026-12-08 (rbb v0.21.0, one binary; base bottom-review
8645127, pack commit 63f400d):
- 100,000 random deals (`--ew-set preempts.vul_one_honour=true`): 211
  boards change. The acting side's contract errors (p-weighted) +42.4
  IMPs, halves +28.7 / +13.7, which agree; at p = 1 -237 (halves -100 /
  -137): the second double is a doubling change, and its doubling errors
  are +511 (halves +270 / +241, agree). Distance from par +64 (+32 /
  +32). By position: 3S P P: P -> X +51 on 57 boards; 3S P P: P -> 4H
  +22 on 6; 3H P P: P -> 3S +17 on 11; 3H P P: P -> X -17 on 24 (all
  errors +9); P 2H P: 3H -> 4H +26 on 7; the forced raises P 1S P: 1N ->
  3S -22 on 5, P 2H P: P -> 3H -10 on 4.
- Tripwire, 342 scenarios (50 boards each): 61 of 17,205 auctions
  change, all in takeout-double and competitive-double scenarios
  (Jump_Cuebid_Strong 8, Power_Double_* 10, Responsive_Double 6,
  Too_Strong_for_Overcall 6, McCabe_After_Weak_2 6, ...).
- BEN, 10,000 Pavlicek boards (21GF-GIB, meanings), bench-diff: 8
  calls change, all at these positions (1C X 3C P P: P -> 3S and -> 3H
  with 18+ and five; P P 2D X 3D P P: P -> X with 19). Not rescored.
- Brill replay of the 12-06/12-07 dailies (with items 4 and 5): the
  IMP-strong boards change; IMP -0.69 -> -0.62 a board (noise).
Adopted.

Provisional (questions for Rick, 2026-12-08): the forced raise counts
total points, not support points as the free raise does; the second
double allows three of their suit; their raise to game ((1x)/(2x) X
(4x), (3x) X (4x)) is not written.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 5 cuts that sit at no band value against partner's likely floor or any existing card field for his call (opening, response, overcall, advance minimum, 1NT range): a different valuation, for the behaviour work.

## Advancer's likely floor for the game cuts: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 1): the overcaller's game cuts on the card's advance minimum (`strength(X, hcp, adv_min)`, #176) were tried on advancer's likely floor, measured on bottom-review 3dd6463, the actor's contract errors p-weighted. Not adopted; adv_min stays. (The honest floor was not tried: advancer's is 0, a 25-point overcall for game.)

- Here (the six-card major after doubling): no board changed on either set.

## The strong takeout double's second call (round robin 2026-12, theme A)

Thorvald's December robot round robin (rusty-bidding-bot
`.rbb-cache/rr-2026-12/report.md`, section 6 item 1; `worst25.md` #2, 14,
16, 20, 21; board 12): a 21 HCP 2-4-5-2 hand doubled 1D and never showed
its strength. 1D X P 1S P, 1C X 2C P P and 1D X 3D P P all ended in a pass
("Minimum takeout double; 11-16"): every natural rebid failed on shape (five
hearts, balanced, a six-card suit) and the fallback pass won. 23 tables
lost 155 X-IMPs at DD (about 0.31 a board). Today's calls:

| Auction | Doubler's call (new) |
|---|---|
| 1D X P 1S P, no fit, no five-card suit of his own | cue bid of their suit, 2D: 18+, any shape, artificial, forcing for a round (lowest priority: every natural rebid outranks it) |
| the same with a five-card major | the suit, not forcing, at most 20 HCP (21+ cues first; Rick 2026-12-14 reversed the forcing major of #287) |
| the same with a five-card minor | the suit, not forcing, at most 20 HCP (21+ cues: board 12 over 1C) |
| the same with a six-card major and 19-20 HCP | the jump in the suit, invitational, not forcing (Rick 2026-12-14); 21+ cues; advancer passes under 6 total points, bids the major game with 6+ and two cards |
| balanced 19-21, their suit stopped | 1NT / 2NT, unchanged (a semi-balanced version, any shape with no singleton, lost the advancer's game bid: responder-rebids.bid:1750 needs `partner.balanced`; first A/B -152 IMPs; not adopted) |
| 1C X 2C P P, 1D X 3D P P with 18+ | the second double (extras, still takeout), whatever the length of their suit |

Advancer answers a cue bid (`td_cue`) with a new suit of four or more, notrump
with their suit stopped, a five-card rebid of his own suit, or the least lie
(a pass is ruled out by the force). He answers the strong new suit
(`td_new`, a major only) with a raise on three, a new four-card suit, notrump with a
stopper, or his own suit again. The doubler then bids the major game with
four trumps and 22+ total points, jumps with 19-21, raises once below that,
bids 3NT with 22+ and their suit stopped, else passes.

Board 12, replayed: 1D X P 1S P 2D P 2H P 4H (par 4H+1; the field's 4H);
1C X P 1S P 2C P 2H P 4H; 1C X 2C P P X P 2H; 1D X 3D P P X P 3S.

**Read as 18+:** the cue bid and the strong new suit `converts X`, so partner
reads the hand by the call (18+ points), not by the takeout shape; the
second doubles read 18+ total points (or 17 HCP at the two level, 18 at
the three). The never-chosen reading rule of the opening double
now says "Takeout: the unbid suits and 12+, or any 18+", the text a robot
(`explain`, announce) sees; the chosen rule above it already had it.

**Measurement** (rbb-strongx-runs: 2,000 Pavlicek deals where North holds
17+ HCP and West opens a one-level suit, 21GF-DEFAULT, all of which North
doubles; `compare` merge base 1466384 against the branch,
`errors_diff.py`, judged on the doubler side's contract errors, p default):
353 boards changed (180 even / 173 odd); **VERDICT +113.9 IMPs, +0.32 per
changed board, +0.057 per population board; halves +78.1 / +35.8, agree**.
Context at p = 1 (a down contract taken as doubled): contract -36 (halves
-3 / -33), distance from par +121, side IMPs +136; the opponents' doubling
errors -285 (the engine, defending, doubles the new overbids less than it
did the old passes). Two earlier arms were worse and changed the design: the
semi-balanced notrump (-152 on the whole, the lost 3NT of
responder-rebids.bid:1750) and the forcing minor new suits, minor jumps and
the cue bid over a jump advance (their answers reached the three level
and lost). Hands: by first differing call the gainers are the majors
raised after the strong major new suit (+142 over 107 boards) and the
second double; the losers are the cue bid over 1C (-18, 36 boards, an
18-20 count with a weak advancer reaching 3NT) and advancer's diamond
answers (-29, 19 boards).

**Decisions made here, Rick to confirm:**

- A new major by the strong doubler is strong but not forcing, like a minor: at most 20 HCP, 21+ cues first (Rick 2026-12-14; #287 had made the major forcing, and the six-card major jump stays forcing). Standard practice varies (Cohen: "doubling
  and then bidding shows 18+", not necessarily forcing). The forcing major
  is what the measurement favours (+142 on the raises); the forcing minors
  lost.
- Notrump stays 19-21 (not 18-19 / 20-21): our 1NT overcall covers through
  18 HCP (`nt_max`), so 18 balanced never doubles. Deviation from the
  usual 18-19.
- The second double at the three level has no length gate: before, four of
  their suit passed (the 1D X 3D P P 20 HCP case, a changed test).
- 1NT X (2C) P P (item 1's fourth auction, penalty double of a weak 1NT) is
  not here: that double is the penalty-double family
  (`penalty-doubles.bid:487`), whose follow-ups are another branch.

**Open:** the cue bid over 1C and advancer's diamond answers lose a little
(above); the cue over a jump advance (3x) is not written (it lost);
after the cue bid the doubler's calls past the first answer (a
fit raised, 3NT) are a short list; slam tries and the cue bid's own
continuations (advancer's jump answers, the double of an intervening bid)
are not written.

## The robots' text of the double carries the power branch (Brill round robin, 2026-12-14)

The text the table receives comes from the rule partner reads the double
by (the shape-only second rule), whose ranges "3-4 spades, ... 0-2
diamonds" contradicted the 21-HCP power doubler at 19 of 23 tables of
board 12. Its description now says "or any 18+", as the chosen rule's does
(the human text). The ranges stay the shape by design (the power double
shows itself by bidding again; BIDDING-MODEL 3.6). The strong doubler's
continuations and the fallback pass "Minimum takeout double; 11-16 HCP" on
21 HCP are the takeout-double rebid work, not this change.

Sources: rusty-bidding-bot `.rbb-cache/rr-2026-12/report.md` sections 5
and 6 (fix 1, theme A).


**Non-forcing new major, measured (2026-12-14):** the forcing version
(origin/bottom-review) against non-forcing on the same 2,000-deal pool:
only 6 boards changed (advancer's answers still outrank a pass, so a
non-forcing suit is mostly answered the same); VERDICT -0.6 IMPs (-0.10 per
changed board, -0.0003 per population board), halves +6.1 / -6.7, which
differ: no loss, adopted.

**Invitational jump (Rick 2026-12-14):** the six-card major jump after
(1x) X (P) 1y (P) is invitational, not forcing, capped at 20 HCP; game-going
hands cue first. Advancer: game with six or more total points and a
doubleton in the major, else pass. Measurement below in the PR.

## Opener's double of their raised overcall (Rick, 2026-12-24)

Brill daily 2026-12-23, MP board 3 (EW vulnerable, dealer S): 1D (1H) P
(3H) X. Brill's own explanation of the double was takeout (2+ spades, at
most 2 hearts, 4+ diamonds, 14-21 HCP). Our engine read it as penalty
(`penalty-doubles.bid`, "their three-level part score, the balance is
ours" and "Penalty double of their hearts"), so South passed J8.T93.942.86542
and 3HX made with an overtrick.

Rick's ruling: opener's double of a raised overcall, when partner has
passed, is takeout. The penalty reading stays for the other cases those
rules cover.

Scope (narrow on purpose):
- `1x (1y) P (3y) X` and `1x (2y) P (3y) X`: opener in the direct seat,
  responder's pass, RHO raised his partner's overcall to the three level.
  Never at the four level or in the pass-out seat (balancing.bid).
- The two-level raise (`1x (1y) P (2y) X`) is NOT included (Rick,
  2026-12-24, after the tripwire): the takeout double there measured
  negative, -8 IMPs on 18 boards (-42 at p = 1) for `1S P 2S`, so it
  stays with the penalty reading; deferred.
- The double: short in their suit (at most two), four or five of
  opener's suit (not a six-card suit: that hand rebids it), two or more in every other suit; 13+ HCP (the card's
  `takeout_raise_short.hcp_min`).
- Advancer: a good five-card (or longer) stack of theirs passes; a
  five-card suit, partner's suit with three or more, a four-card suit,
  then the longest, cheapest first. Board 3's hand bids 4C.
- Where responder has called (a negative double or a bid before the
  raise), or opener has already bid again, nothing changes: those
  doubles stay with `penalty-doubles.bid` and the cooperative doubles of
  after-interference.bid.
- The penalty rules (`pen_spot`, `e_spot` in `penalty-doubles.bid`) are
  gated by `opener_vs_raise(x)`, so that opener's own hand and partner's
  reading agree: with both rules open, the opener with four good hearts
  would double for penalty and partner would read takeout.

Open: the exact floors (13 HCP, 4+ in his suit, 2+ elsewhere) are a
first cut from Brill's explanation, measured by the compare tripwire only
(PR description); the shape for 2+ in the other major, which Brill allows,
makes a four-level advance with a doubleton likely, and the penalty
option for opener with a heart stack over a three-level raise is now
gone (he passes, or bids). Not measured by a targeted deal set.

## Sources

- **Rick's rulings:** the double (12 total points and three cards in
  every unbid suit, or 18+ any shape), advancer's standard ladder (0-8,
  9-11, cue bid 12+), the doubler's rebids (2026-09-22); the power double
  as a likelihood from 17 HCP (2026-09-27). Tickets
  basic-takeout-double-b89 (the second double) and -b60 (wasted honours
  in their suit, "especially vulnerable"), 2026-09-27.
- **Book practice:** the advancer ladder is the "standard ladder" in
  Rick's words, as opposed to BBA's 0-10 / 7-12 / 10+. Standard practice,
  not yet cited to a book or article.
- **BBA evidence:** `bba-cli --all-meanings` on the two Basic scenarios;
  the scan of 913 auctions with `probes/tools/takeout_shape.py`.
- **BBA probes:** `probes/advance-1S-X.toml` and `probes/tod-1S.toml`
  (2026-09-25), `probes/td-1S-shape.toml` (2026-09-27), and `rbb probe`
  after the redouble.
- **Corpus measurements:** the power-branch table and the later steps,
  judged by par distance and by side IMPs.
- **Where we differ:** our ladder bands against BBA's overlapping ones;
  boundary doubles; three cards in every unbid suit ("Accepted
  differences from BBA"). The overcall ceiling moved from 17 to 16 HCP,
  pending Rick.
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB (top 5,000 positions of 100,000 random deals), Rick 2026-11-25 (BIDDING-MODEL 3.6 and 4.3): the description rules and floors in the section of that date above.
- GIB's tree, the top 20,000 positions (2026-11-26; Rick 2026-11-25, BIDDING-MODEL 3.6): the double's description short in their suit.
- Rick, 2026-11-25: the power double converts when the doubler shows his own suit or notrump; 18+ for a suit (GIB 17+), 19-21 for notrump.
- Rick, 2026-11-27 (Brill daily 2026-11-26 board 1): the doubler doubles again in the pass-out seat to show the other two suits. GIB's tree, P-1C-D-2H-P-P (archived), for the ranges. Advancer's answers and the notrump stopper rule: standard practice, not yet cited.
- Brill daily problem boards, 2026-10-08..11-26 (rusty-bidding-bot `docs/reviews/2026-11-27-brill-gaps.md`, patterns F2/F3/F4): the field's calls at each position, scored at double dummy; GIB's tree at the same positions as a check (`gib_tree.py show`).
- Both majors over a minor (2026-11-28): standard practice (Root, *Commonsense Bidding*; Bergen, *Points Schmoints*; not checked against the text here); Rick's ruling that day; the Brill dailies' regret queue (rusty-bidding-bot `docs/reviews/2026-11-28-brill-regret.md`).
- The redouble of our double of their two suits (2026-11-30): the
  doubling queue (rusty-bidding-bot `docs/reviews/2026-11-30-expert-doubling.md`,
  items 3-4: too many doubled part scores that make); standard practice
  (advancer names his suit over the redouble, the doubler rescues), as
  in the direct seat's ticket b197 structure; 100,000 random deals.
- Brill's `/explain` (brillservice.aalborgdata.dk, cached in rusty-bidding-bot `.rbb-cache/brill-service/explain/`), fetched 2026-12-02 for the brill-conv branch; Rick 2026-11-28: the Brill card follows Brill (grid fill-in decisions); docs/reviews/2026-11-27-call-grid.md and 2026-11-27-brill-gaps.md in rusty-bidding-bot.
- Rebalance step 3 (2026-12-02/03, pack branch `rebal-compete`): static double-dummy scans of the 100k random-deal base (`bcc-worktrees/rebal-compete-runs/tools/`), measured on 100k random deals by `errors_diff.py` against `rebal-games-runs/b4dac89.json`; the BEN match ck2/s1p1/s2 (`.rbb-cache/match/` in rusty-bidding-bot).
- The doubler's raise of the free bid (2026-12-07): Rick's ruling that day; sized to our free-bid ranges; measured on 100,000 random deals, the 342 scenarios and the BEN match. The invitational ranges are standard practice, not yet cited.
- The doubler at the top (2026-12-08): Rick's ruling that day (Brill daily 2026-12-07 IMP-strong b1 and b4). The ladder: BridgeBum, "Takeout Double" (bridgebum.com/takeout_double.php, fetched 2026-12-08: single raise 16-18, jump raise 19-21, 4+ support, not forcing); Mike Lawrence's bidding quiz, ACBL, 2020-04-02 (acbl.org/?p=19145: about 17 raises once, the jump raise needs 18-19 support points). The second double after their raise, extra values and still takeout: Wikipedia, "Takeout double" (repeated takeout doubles), and Larry Cohen, "Double and Bid" (larryco.com: doubling and then bidding shows 18+). Where we differ: total points rather than support points for the raise (the old ladder's measure); the second double allows three of their suit.
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
- The strong takeout double's second call (2026-12-14): Thorvald's round
  robin report (rusty-bidding-bot `.rbb-cache/rr-2026-12/report.md` section
  6; `worst25.md`); Larry Cohen, "Double and Bid" (larryco.com: doubling and
  then bidding shows 18+); the ACBL SAYC booklet, Robson and Segal,
  *Partnership Bidding*, and Bergen, *Points Schmoints* on the cue bid and
  the strong double (named in the brief, not checked against the text
  here: standard practice, not yet cited to a page). Where we differ:
  notrump 19-21 rather than 18-19 (our 1NT overcall covers 15-18); the cue
  bid is forcing for one round only; the answers and the doubler's
  continuation are ours.
- Opener's double of their raised overcall (Rick, 2026-12-24): Brill daily
  2026-12-23 MP board 3 and Brill's own `/explain` of the double
  (takeout: 2+ spades, at most 2 hearts, 4+ diamonds, 14-21 HCP). Advancer's
  answers: standard practice, not yet cited. Where we differ: 13 HCP, not
  14, and two or more in each other suit as Brill says.

## The power double when they compete after the advance (Rick 2027-01-01, competition corpus board 43)

Board 43 (S deals, none vulnerable; N AKQ85.KQ6.94.A85, S
T94.A753.A652.96): P (1C) X (P) 1H (2C), and North passed with 18 HCP and
five spades; uncontested, P 1C X P 1H P gives 1S. Only the minors, the
raise and 2NT were written over opener's rebid. Added, with the same
ranges as the uncontested block and the level the bid costs now:
- a five-card major, 18+ total points or 17+ HCP and at most 20 HCP,
  read as the power hand (`converts X`);
- a jump in a six-card major, 19+ or 19-20 HCP;
- the cue bid of their suit (`3x`, forcing for a round), for the rest;
- advancer answers the new suit and the cue as in the uncontested
  auctions (`td_new`, `td_cue` extended), and the doubler's continuation
  after his answer is the same block.
Partner reads it: `explain-auction` on P 1C X P 1H 2C 2S shows North
"14-20 HCP, 5+ spades, decl 18-24", the power hand.

Not changed and for Rick: the doubler's game bid after advancer's raise
is limited to the existing rules (4M with four trumps; a raise of a
jump is not invitational here), and there is no double in these
positions. The double's text said "any 18+" where the
condition is 17+ HCP: the text now says 17+ HCP, wording only. The reading of the double is the
takeout shape (3+ in each unbid suit) unchanged, so the power hand is
read at its rebid, not at the double (the risk Rick saw on board 61;
changing the reading lost the 3+ lengths advancer uses, so it was left).

### Sources (addendum, 2027-01-01)

- Rick 2027-01-01 (board 43). The same as the uncontested block:
  standard practice, not yet cited (takeout-double.notes.md, "The strong
  takeout double's second call").
