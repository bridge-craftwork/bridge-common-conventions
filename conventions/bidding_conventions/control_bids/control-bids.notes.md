# control-bids (`control-bids.bid`): notes

Control bids: with a trump suit agreed and slam in the air, name a suit
you can control instead of asking for keycards straight away. Cases:
`control-bids.test`. The decision to start the dialogue at all is the
ask's own decision, written up in `slam-catch.notes.md`.

## Rick's rulings (2026-09-23)

- **A singleton is a control and protects the suit.** What a control bid
  guards against is the defenders cashing the ace and king of a side
  suit; keycard makes sure they cannot cash two aces, and controls check
  for the top two in one suit. So "bare" means two or more cards with
  neither the ace nor the king — a singleton or void is not bare.
- **Control-bid when there is room and we have an open suit**, rather
  than asking straight away.
- **The answerer keeps showing controls** for now, with no extra values
  required. Serious and Non-Serious 3NT will divide those hands later.

## Guidance

Rick's ruling, which this module and the ask both implement:

> Slam asks isn't about 18 — what has partner shown? It's more about
> **33+ combined points**, where in a suit contract the player with
> **fewer trumps** gets to switch to short-suit points — 1 for a
> doubleton, 3 for a singleton, 5 for a void, **capped by number of
> trumps held**. When the slam asker has **unprotected suits**, we will
> normally use **control bids before keycard**, and **stop in game if
> there is a suit unprotected in both hands**.

Three things follow, and this file holds the second and the third.

## The card

`slam.cue_bids.play` is BBA's own `Cue bid` key: **0 on Basic-Bridge, 1
on the 21GF cards**. That is why BBA blasts 4NT on the basic card and
cue-bids on the others, and it is why the whole module is `card
slam.cue_bids.play` — on Basic-Bridge nothing here is loaded and the ask
behaves exactly as before.

`slam.cue_bids.style` chooses what a control bid promises:

| Option | Promises |
|---|---|
| `first_round` | the ace or a void |
| `first_or_second_round` (default) | also the king or a singleton |

No `.bbsa` key maps to `style`, so every corpus card gets the default.
That default is right for BBA: of **1024 control bids** in
`Slam_After_Major_Fit`, `Jacoby_2N` and `Splinters` (21GF-DEFAULT,
`bba-cli --all-meanings`), every one held the ace, the king, a singleton
or a void of the suit named. Two held three small cards and **none held
a bare doubleton**, which is why a doubleton is not a control here
either, even under `first_or_second_round`.

## A bare suit

A side suit is **bare** when I hold two or more cards in it and neither
the ace nor the king: the first two tricks can go there. It is the same
test everywhere in `slam/` — it gates the ask (no two bare suits), it
sends a hand here rather than to 4NT (one bare suit), and it is what
"unprotected in both hands" is measured with.

## The ladder

The cheapest suit I can control, above the last bid: **3♠** (hearts
agreed, over partner's 3♥), then **4♣, 4♦, 4♥, 4♠**, skipping the trump
suit, whose four level is the sign-off. The priorities (14 down to 10)
put the calls in bidding order, so skipping a suit denies a control in
it, and the engine's ranking does the rest.

That is BBA's structure. From `1S P 2N P 3S P` it cue-bids 4♣ 23, 4♦ 9,
4♥ 6, 4♠ 2 and bids 3NT 9 times; from `1H P 2N P 3H P` it bids 3♠ 36
times; and with hearts agreed it goes on **past game** — `1H P 2N P 3C P
3H P` → 4♦, then → 4♠ — treating 4♥ as the sign-off rather than a step
on the ladder.

`4S` carries `!game_reached`. Without it, hearts agreed and partner
having already bid 4♥, we bid 4♠ as a "control bid" over partner's game:
107 passed-out artificial contracts on the slam scenarios before that
guard went in.

## Stop in game when a suit is unprotected in both hands

The rule at priority 20, above everything else in the dialogue.

Partner's control bid in `t` is partner's *cheapest* control, so partner
has denied every side suit below `t` that was available, and will never
bid one of them again. Two cases, and they are not symmetric:

- **Partner opened the dialogue** (`!answered control`): everything
  below `t` was available. A bare suit of mine below `t` is bare in both
  hands, so game is the limit.
- **Partner is answering my own control bid in `u`**: only the suits
  *between* `u` and `t` were available to partner, and those are the
  ones now known to be bare in both. My own bare suits below `u` are
  **not**: partner bid on knowing I had denied them, which promises
  cover there. Reading it symmetrically would make every dialogue I open
  end in game, since I bid my cheapest control and therefore always have
  a bare suit below it.

When the dialogue has already gone past 4{trump} the sign-off is
5{trump}, at priority 19, so the four level is taken whenever it is
still legal.

`P` at priority 2 closes the other side of it: partner bid game in the
agreed suit over my control bid, which is the sign-off, so I pass.

## What we could not express

- **A suit below the first control bid of the whole dialogue.** Nobody
  can name it — it was never available — so neither the stop rule nor
  anything else can tell whether it is covered. The keycard ask has to
  settle it, and it only counts aces. This is the real hole, and it is
  the same hole a human cue-bidding pair has.
- **Partner's holdings.** `partner.has(A,x)` and `partner.stop(x)` are
  always *unknown*: the knowledge store keeps `has` and `stop` as
  constraints but answers no questions about them (LANGUAGE §12). So
  everything partner knows about controls has to travel as the
  control-bid state (`ask=control(x)`), not as knowledge, and only
  partner's **latest** control bid is remembered, not the whole history.
  A dialogue longer than two rounds loses its earlier steps.
- **"The cheapest control"** is written as five calls with descending
  priorities rather than `cheapest(x)` with a suit variable, because
  `cheapest(x)` needs `x` bound and an unbound suit variable in a call
  expands to four *candidates* whose order is then decided by
  descriptiveness — which for four near-identical `shows` is sample
  noise, not bidding order.
- **Minors.** The module is majors only (`trump is H | trump is S`), like
  the sign-off in `slam-catch.bid`: five of a minor is a different
  conversation and "3NT or five of the minor" was never settled.

## Accepted differences from BBA

- **BBA control-bids on far more hands than we do.** After `1S P 2N P 3S
  P` it cue-bids on 40 of 49 boards — essentially whenever a Jacoby 2NT
  auction reaches the three level, whatever the values. We control-bid
  only with the ask's own values (33 combined support points) *and* a
  bare suit, which is Rick's ruling. On the slam scenarios this is worth
  about 0.3 points of call agreement and nothing measurable in IMPs.
- **BBA continues the ladder where we sign off, and the reverse.** After
  `1H P 2N P 3N P 4C P` BBA bids 4♥ with a minimum balanced hand; we bid
  the next control if we hold one. Gating the *answering* ladder on the
  same values made the whole thing worse (contract agreement 40.0% →
  39.5%, −330 IMPs on the slam scenarios), so it is left alone.
- **BBA does not always read game in the agreed suit as a sign-off.**
  `Jacoby_2N` board 394: 1♥ – 2NT – 3♥ – 3♠ – 4♥, and BBA's next call is
  4NT, reaching 6♥. Our `P` rule treats 4♥ there as the stop. That is
  Rick's rule, and the cost is real but small.

## Open questions for Rick

1. **Does a singleton count as unprotected?** Here it does not: a small
   singleton is one fast loser, and under `first_or_second_round` it is
   a control. So `AKQ952.A.AQ865.5` has no bare suit and goes straight
   to 4NT where BBA cue-bids 4♣.
2. **Is one bare suit facing a limited raise really enough to ask?** The
   ask allows one, and BBA's Basic-Bridge behaviour agrees (272 boards
   asked with none or one, never with two), but it is the loosest of the
   three tests.
3. **Should the answerer need values to continue the ladder?** BBA's
   answerer signs off in game with a minimum; ours shows any control it
   holds. Measuring says leave it, bridge says otherwise.

## For Rick: control bids stop in game too often (2026-09-25)

A removal screen of the convention modules found control-bids.bid net
negative: without it, +427 by distance and +890 IMPs to the bidding side
(451 boards). Almost all of it is game against slam:

| With control bids | Without | Boards | IMPs, for the version without |
|---|---|---|---|
| 4H | 6H | 65 | +559 |
| 4S | 6S | 45 | +307 |
| 5H | 6H | 17 | +164 |

Some of these stops are right, e.g. 1N_5M_and_6m 84, where 6H goes
down on the club lead. The rest stop in game with slam making, which
points at "stop in game if a suit is unprotected in both hands" firing
too often. Suspects: what counts as bare, and whether a control bid by
partner is read as covering the suit. Not changed, as it is your
ruling; worth a look with the examples.

## Fixed: denial by bypassing (2026-09-25, Rick: "that is the actual bridge meaning")

**The cause.** The stop-in-game rule read partner's control bid in `t` as
denying every side suit below `t`. A control bid denies only the suits
it bypassed: those a control bid was available in, between the previous
bid and partner's, on the ladder. Two failures:
- Over our 3H, partner's 3S denies nothing. We read it as denying both
  minors (1NT-2D-2H-3C-3H-3S-4H on 18 boards; responder held the
  minors).
- After 1S-2NT-3C, 4C bypasses nothing: the ladder starts at 4C when
  spades are trumps.

**The engine.** New terms: `partner.bypassed(x)`, optionally with the
ladder's start, `partner.bypassed(x, 3S)`; and `me.last`
(docs/LANGUAGE.md). The stop rule now asks whether I am bare in a suit
partner bypassed. 3S is on the ladder only directly over our 3H.

**Two follow-ons:**
- **Going past game** with a control bid (4S over hearts) needs my own
  cover in each minor partner has not shown. Without it, 4H lets
  partner continue. Test 37 keeps its 4H for this reason.
- **Asking when everything is covered:** when partner opened the
  dialogue and every side suit is covered, by me or by partner's
  control bid, ask for keycards (blackwood.bid, rkcb-1430.bid). Before,
  that hand signed off in game after Jacoby 2NT.

**Results against the rules before** (146 boards):
- Distance from par: +460.
- IMPs to the bidding side: +739.
- Corpus par: -156,610 -> -156,150.

Against no control bids at all, the gap fell from +427 / +890 to +45 /
+279 (distance / to the side). What is left is the ladder's own limit:
a suit below the first control bid of the dialogue can't be shown, so a
hand that holds it may still stop in game.

## Rewritten to Rick's description (2026-09-25)

Rick: "In a GF and a suit agreed on, new non-jump bids below game are
control bids. You bid the cheapest control you can show; any you skip
over you are denying. Partner then shows the cheapest control they
have. If either player skips (denies) a control in a suit and the other
continues control bidding, they are promising a control in the skipped
suit. Standard control bids are aces and voids; first- and second-round
controls (A, K, singleton, void) are more common now. Control bidding
past game shows first-round control. We don't normally show a singleton
or void in partner's suit." Also: control bids start only once a suit is
agreed.

What the module does now:
- **Every non-jump new suit below game is on the ladder** (`cheapest(x)`,
  `under_game(x)`). It no longer starts above three of the trump suit.
  The cheapest control held is chosen (`prefer 0 - cheapest_rank(x)`).
- **The engine keeps the dialogue.** Each ladder call records what it
  skipped (`denied`) and named (`cued`). Continuing promises a control
  in every suit partner has denied; with no call that keeps the
  promise, the hand signs off in game. That replaces the old "bare in
  both hands" rule.
- **Past game, first-round controls only.**
- **No shortness control in a suit partner has shown** (four or more).
- **`style`:** `first_round` or `first_or_second_round` (default), as
  before.
- **Order:** a control bid below game; the keycard ask once every side
  suit is covered (mine, cued by partner, or denied by me and promised
  by partner); a control bid past game; the sign-off.

Test 25 changed: KJ.AJ864.Q7.AJ72 after 1H-2NT-3H-4D now asks with
4NT. 4S past game would promise first-round control, and every suit is
covered.

**Results:**

| Against | Distance from par | IMPs to the bidding side |
|---|---|---|
| The bypassed fix (earlier today) | +159 | +236 |
| No control bids at all | control bids now ahead by 114 | 41 behind (was 427 / 890 behind this morning) |

What is left is mostly spade Jacoby auctions (1S-2NT, 118 boards).

## Shared conditions named in slam-entry.bid (2026-09-30)

The long conditions of control-bids.bid (up to 1,300 characters a line) are now
named conditions in `slam/slam-entry.bid`: `slam_values`,
`slam_values_limited`, `controlled(x)`, `first_round(x)`,
`side_suit_uncontrolled`, `two_bare_suits`, `denials_promised`,
`all_covered` and their variants. Each is exactly the condition it
replaced; a definition reads `style` from slam-entry.bid, which names the
same card field and default (`slam.cue_bids.style`,
`first_or_second_round`). The full corpus bids identically
(docs/JUDGMENT-LAYER.md, Phase 0). `two_bare_suits` uses the new
`bare(x)` (a side suit of 2+ cards without the ace or king), which, like
`has`, is not recorded when a call is read, so the ask's negative
inference is unchanged; `bare_suits <= 1` would say the same but would
add that denial, a change to measure on its own.

## The traditional style (Rick, 2026-11-24; added 2026-12-10)

`bidding_conventions/control_bids:style` takes a third option,
`traditional`. In Rick's words: "a suit's first cue shows first-round
control and a second cue in it shows second-round". So:

- The first control bid in a suit shows an ace or void, as under
  `first_round`. Every module that reads the style (slam-entry's
  `controlled`, splinters, blackwood) treats any style except
  `first_or_second_round` that way, so no other change was needed.
- A control bid in a suit partner has already control-bid shows the king
  or a singleton there (`second_round(x)`). This is Goren's rule that
  cue-bidding the suit partner cue-bid shows second-round control. We
  read Rick's "second cue in it" as the partner's repeat, not the same
  player cueing the suit again. (The 2026-12-10 request described the
  first cue as first- or second-round control; this follows Rick's
  11-24 words, first-round.) It is a level higher than partner's cue, so it is nearly
  always past game. It shares the past-game ceiling and priority of the
  first-round control bids there, goes up the line with them, and is
  made only when every side suit is controlled between us
  (`we.uncontrolled = 0`, the engine's P6 term from rbb #130). The
  engine reads partner's repeat through `partner.control(x)`.
- The default card (`first_or_second_round`) is unchanged, and no
  default call changed: bid test, compare --limit 50 and the 100,000
  random deals.

The same player's repeat (Rick, 2026-12-10: yes, the same player may
cue a suit a second time to show second-round control, in addition to
partner's repeat). A suit I control-bid (an ace, under this style) and
partner has not, bid again past game under the same ceiling and gate,
shows second-round control as well. Only once: the rule needs `maybe
!(shown.has(K,x) | shown.x<=1)`, which my repeat ends. Two .test cases.

Second-round control is the king or a singleton (the coordinator's
check, 2026-12-10). Partner's repeat (#192) already admitted a singleton
(`second_round(x) = has(K,x) | x=1`, now `x<=1`); my own repeat (#194)
was king-only (`shows has(K,x)`, guard `maybe !shown.has(K,x)`), and
now shows `second_round(x)` too: after an ace, the singleton ace. The
engine's reading needed nothing: `partner.control(x)` is true for any
control bid in x. Under the current ceiling a third cue in a suit is
out of reach anyway (a repeat is a level above the first cue, and the
first cue is at the four level). A .test case each for the singleton.

The default style stays `first_or_second_round` (Rick plays it): the
field's default in convention.toml, the modules' param defaults, and
the 21GF cards, which turn control bids on without naming a style.

**No .bbsa key** (Rick, 2026-12-10: he knows of none). BBA's .bbsa has
only the `Cue bid` switch (`slam.cue_bids.play`), so the style is left
unmapped in convention-card's bbsa map; a card sets it in its JSON.

## The slam try after 1x-1M-2M/3M (2026-12-14)

*Superseded 2026-12-20: the captain's survey and the cooperating
limited hand ("Captain and limited hand, by role" below).*

**Problem.** After 1x-1M-2M (and 1x-1M-3M) responder is unlimited and the
captain, but every control bid and the 4NT ask over the raise needed
`slam_values_limited` (the count on partner's maximum and four losers or
fewer). A five-loser hand with the count bid 4M ("game, 13+",
responder-rebids.bid) and slams were missed. Diagnosis on the S-SJS sets
(one-level route, tip against the pre-Soloway arm): single raise then
4M, 86 boards, -184 IMPs. Those sets cap East-West at 7 HCP each, so
slams are over-represented there; nothing was tuned on them.

**What the rules do now.**
- Responder, one loser short (`raise_slam_try`, slam-entry.bid: the count
  on partner's maximum, five losers or fewer) and not already able to ask
  (`!slam_values_limited`, `!slam_count(trump)`), makes the cheapest
  control bid as a slam try instead of 4M. The 4-loser control bid and
  the asks are unchanged.
- Opener, over any control bid after his raise (the new try or the old
  one), signs off in 4M with a `minimum` for the raise and cooperates
  otherwise.
- Responder passes the sign-off when he only had a try; with slam values
  of his own the keycard ask over the sign-off stands (rkcb-1430.bid).
- Scoped by auction pattern to 1x-1M-2M / 1x-1M-3M, the sequence measured.
  The same try after 1M-2M or 1M-3M (opener as captain) is not touched.

**Measurement.** 2,000 deals from the Pavlicek index (dealer North, IMPs,
no restriction on East-West: N 11-18, S 13-20 HCP, a 4-card major of
North's opposite four or more), kept where the merge base (1466384) bids
1x-1M-2M/3M with South 13+ HCP; base against each arm with `--rules-at`,
`probes/tools/errors_diff.py`, actor's contract errors, p default.

| arm | gate for the try | opener with a minimum | changed | verdict (halves) |
|---|---|---|---|---|
| W | the slam layer: `we.worth_try/ask/yes(6, trump, 0)` and the count | cooperates | 417 | -128.6 (-109.6 / -19.0) |
| WM | the same | signs off | 425 | -21.6 (-22.9 / +1.3) |
| WTM | `we.worth_try/yes` only | signs off | 423 | -21.6 (-11.9 / -9.7) |
| L5 | five losers and the count | cooperates | 119 | +43.7 (+4.9 / +38.9) |
| L5WM | five losers, the count and the slam layer | signs off | 105 | +60.9 (+53.0 / +7.9) |
| L5M | five losers and the count | signs off | 127 | +73.9 (+28.9 / +44.9) |
| **adopted** | L5M, and responder passes the sign-off | signs off | 127 | **+95.9 (+64.0 / +31.9)** |

The adopted arm: +0.76 IMPs a changed board, +0.048 a board of the 2,000;
taken as doubled (p = 1) +93; distance from par +118. Slams on the changed
boards: 18 bid, 10 made (base) against 49 bid, 28 made; on the whole set
388 / 292 against 419 / 310.

The slam layer as the gate lost: over a raise with a five-point range its
"try" (slam opposite partner's top) holds for about a fifth of the hands
that reach the sequence, and a cooperating opener then reaches slam
through the control ladder with nothing left to check the values. A loser
count remains in the rule (`losers <= 5`, next to the existing `<= 4`); it
is the residue the slam layer does not yet cover here (question below).

Context only: the S-SJS sets (base against the adopted rules) +19 IMPs on
34 changed boards (S-SJS -1 on 8, S-SJS2 -1 on 12, S-SJS3 +21 on 14). The
six-loser slams of the diagnosis (S-SJS3 board 700: A9873.A3.QJT7.A9
opposite a 12-count) stay in 4M; on those sets six losers gained 95 IMPs
where slam failed and lost 209 where it made, a set biased toward slam.
Tripwire: `compare --limit 50` of every scenario changed 6 boards (+1);
`bid test` 4,619 cases pass.

**Questions for Rick.**
- The slam layer (`we.worth_*`) is the ruling's place for this gate, but
  as it stands it is too willing over a wide raise. Should its "try"
  read partner's top more narrowly (e.g. his likely top, not the end of
  the range), after which the loser count goes?
- Extend the try to opener after 1M-2M / 1M-3M (the generic limited
  context)? Not measured here.

## Follow-ups to the try (Rick, 2026-12-14)

Rick's rulings on #288: (1) let `we.worth_try` read partner's likely
range, as `minimum`/`maximum(tp(x))` do (the 40% rule, rbb #183), and
replace `losers <= 5` with it if that is no worse; (2) give opener the
same try after 1M-2M and 1M-3M.

**(1) The slam layer read at partner's likely top: not adopted.** Engine
branch `worth-try-likely` (rbb, off main 31debb2): `worth_try`'s "partner
at his top" becomes the top 40% (rounded up, at least two points) of his
likely range instead of the honest end. Measured with that one binary on
the 1x-1M-2M/3M set above, base the bottom-review tip (d96517b, with
`losers <= 5`):

| gate | changed | verdict (halves) | slams on changed boards, bid / made |
|---|---|---|---|
| `!no` (try, ask or yes) and the count, replacing the loser count | 256 | -172.1 (-117.7 / -54.4) | 21 / 14 -> 124 / 59 |
| try or yes only | 254 | -172.1 (-106.7 / -65.4) | 21 / 14 -> 122 / 58 |
| the loser count and `!no` together | 54 | -55.0 (-35.0 / -20.0) | 17 / 10 -> 5 / 2 |

Still too willing (a slam made half the time), and as an extra filter it
removes winning tries. The loser count stays.

**(2) Opener's try: adopted over 1M-2M, not over 1M-3M.** The same three
rules (the try, partner's minimum sign-off, the pass of it) reached by
`1M (P) 2M (P)`. Targeted set: 2,000 Pavlicek deals (dealer North, IMPs,
no restriction on East-West: North 15-21 HCP with five of a major, South
6-12 with three) kept where the base bids 1M-2M or 1M-3M with North 15+.

| arm | changed | verdict (halves) |
|---|---|---|
| after 1M-2M and 1M-3M | 121 | -66.4 (-95.4 / +28.9) |
| of which 1M-2M | 45 | +71.9 |
| of which 1M-3M | 76 | -138.3 |
| **adopted: after 1M-2M only** | 45 | **+71.9 (+20.0 / +52.0)** |

Adopted: +1.60 IMPs a changed board, +0.036 a board of the 2,000; slams
on the changed boards 5 bid, 2 made -> 16 bid, 11 made (whole set
199 / 129 -> 210 / 138). Over the limit raise (11-12 support points) the
try lost mostly as 1H-3H-3S (31 boards, -82): not diagnosed; a question
for later.

## Opener's slam move after the limit raise 1M-3M: survey (2026-12-14)

**Ruling (Rick, 2026-12-14): keep today's rules (B0). The non-serious 3NT
after a limit raise is dropped.** None of A1-A4 below is adopted.

Rick's guidance, tested: after 1M-3M (responder about 10-12 support
points, about eight losers) opener considers slam only with about 21+
total points, or four losers or fewer with good controls, and drives with
three losers or fewer; responder, the limited hand, never asks for
keycards.

Today opener's four-loser control bid already needs the count on
responder's maximum (19 declarer points, about Rick's 21 total) and four
losers or fewer, so it never fires well below the guideline (boundary
hands, `rbb call`).

**Measurement.** Pool S-LR: 40,000 Pavlicek deals chosen on shape only
(North five of a major, South three of it), dealer North, IMPs, no HCP or
East-West selection; the 2,000 where B0 (744d954) bids 1M-3M as a limit
raise (2,115 reached it). One binary (rbb main and #186), arms by
`--rules-at`, `errors_diff.py` (actor's contract errors, p default). The
non-serious 3NT arms run with `--set bidding_conventions/serious_3nt=true`
(B0 with it changes nothing).

| arm | adds | changed | verdict (halves) | per changed board | per board of 2,000 | slams on changed boards, bid / made |
|---|---|---|---|---|---|---|
| A1 | opener moves on `strength(points, points, top) >= slam` (22+ points opposite the raise's likely top of 11) or 4 losers controlling every side suit; 3 losers drive; the limited hand never asks | 49 | -3.7 (-13.9 / +10.2) | -0.08 | -0.002 | 28 / 16 -> 6 / 3 |
| A2 | A1 and a non-serious 3NT on `>= slam_invite` (20-21); responder cues with `maximum(suit_points)`, else 4M | 87 | -17.8 (-8.0 / -9.8) | -0.20 | -0.009 | 28 / 16 -> 19 / 9 |
| A3 | A2 and responder cooperates over a control bid only with `maximum(suit_points)` | 90 | -19.7 (-17.0 / -2.8) | -0.22 | -0.010 | 31 / 18 -> 15 / 7 |
| A4 | A3 and combined values before the all-covered keycard ask | 90 | -19.7 (same) | -0.22 | -0.010 | 31 / 18 -> 15 / 7 |

B0 bids 88 slams on the 2,000 and makes 70 (80%): it is already
selective. Findings:
- `maximum(tp(x))` (rbb #183) is true for nearly every limit raise, so a
  first A2 with it had responder cue over 3NT almost always: -69.
  `maximum(suit_points)` cooperates at about 11-12.
- A "limited hand" written as "partner opened and my support points span
  four or less" also stopped unlimited responders (Stayman, relays):
  -95 on the `--limit 50` tripwire. Captaincy is being built into the
  engine as auction state instead (Rick, 2026-12-14).
- Non-serious 3NT does not reach 1M-3M today: it is on the card field
  `bidding_conventions/serious_3nt` (off on 21GF-DEFAULT) and needs
  `we.forcing = game` with partner's last call three of the trump suit.
  Dropped after a limit raise by the ruling above.

The arms are kept on local branches only (`survey-c`, `survey-f`,
`survey-e`, `survey-d` in the measuring worktree); runs in
`bcc-worktrees/rst-runs/json5`.

## The one-level route: the four-level try with a major fit (2026-12-14)

Weak jump shifts on the 2/1 card left the strong responder with no slam try between 3M (the invitation) and 4M after opener has limited his hand: his three-card answer to new minor forcing (1x-1M-1NT-2y-2M), his six-card rebid (1M-1y-2M), his jump rebid (1M-1y-3M). The one-level classification (slam-entry.notes.md) put 181 IMPs on major fits where responder bid game with no try. The three-level new suits are natural there (new minor forcing's 3H is six hearts, the clash #311 hit), so the try is a control bid at the four level (4C, 4D, and 4H under spades), setting the major, gated by the slam layer (`we.worth_try` or above) without the values to ask (`fit_slam_values`). Opener signs off with a `minimum` and cooperates otherwise; responder passes the sign-off. Unlike over the wide single raise (above: the layer's try lost there three times), opener's range here is narrow.

Measured against #314 (pack 038d1ba rules), actor's contract errors, p default: S-SOLN **+28.0 on 20 changed boards (+1.40 a board; halves +22.0 / +6.0, agree)**, S-SOLU 0.0 on 3, S-OL12 +23.0 on 15 (+1.53; halves +23.0 / +0.0, differ), tripwire `compare --limit 50` 0.0 on 3. bid test 4861/4861 (responses.test's 16-count after the three-card answer now tries with 4D instead of 4H).

## Captain and limited hand, by role (Rick, 2026-12-20)

**Rulings** (Rick, 2026-12-20, on board 861 and the auction-understanding
report's control-bid positions; asker-teller):
1. One hand asks, the other tells. A limited hand (almost) never asks for
   keycards or makes the game-or-slam decision, not even after the
   captain's control bids (supersedes the 2026-12-14 permission,
   slam-entry.bid `may_ask_keycards`). The limited hand cannot read the
   captain's hand (a control bid shows a control, not a range); the
   captain's view of the limited hand is narrow.
2. The limited hand cooperates with the captain's control bids, and
   cooperation shows no extra values: the captain may hold 20 and only
   want controls, and a slam may rest on two kings of the limited hand.
   Its answers: the cheapest control, else game. The 2026-12-14 "4M with
   a minimum for the raise" and the pass of it are gone.
3. After the raise the captain decides by a survey of partner's hands,
   not a count: no slam -> game; slam and a side suit of his unprotected
   -> the cheapest control bid; every side suit protected -> the keycard
   ask (the slam outright when all five keycards are his). Once every
   side suit is covered, no further control bids: a grand is out
   opposite a minimum raise.
4. Captain vs limited hand, not opener vs responder: 1x-1M-2M/3M
   (opener limited, responder captain), 1M-2M/3M (responder limited,
   opener captain), 1NT-...-3S (the notrump opener tells) are one set of
   rules. The engine already keeps the captain (`we.captain`, rbb rule
   language 8, values `me`, `partner`, `uncertain`); no engine change.

**The rules** (slam-entry.bid "The captain facing a limited hand"):
- `captain_major`: I am captain (`we.captain is me`) and a major is trump.
- `captain_survey(t)`: `we.worth_yes(6, t, 0) | we.worth_ask(6, t, 0)`.
  `we.place` was the brief's first choice, but it is unknown unless
  partner's four lengths are exact (relay positions), so the level form
  of the slam layer stands for the survey.
- Facing a limited hand (control-bids.bid, `we.forcing` none or round):
  the control bid's gate is `captain_slam_pays(trump)`: the survey for
  the captain in a major, `slam_values_limited` (the count) where
  captaincy is uncertain or the trump a minor. The per-sequence try
  block of 2026-12-14 (`raise_slam_try`, five losers) is removed.
- rkcb-1430.bid: the captain in a major with no unprotected side suit
  and the survey for slam asks 4NT (6M with all five keycards), before
  any ask (`partner.last < 4N`); the old count asks stand aside for him
  (`chooser_not_captain_major`).
- Answering (control-bids.bid): the captain makes no further control
  bid once every side suit is covered and either the survey says slam
  or, in a game force, he has already control-bid himself
  (`chooser_not_captain_covered`); rkcb-1430.bid's all-covered 4NT then
  asks. The limited hand's 6M over a control bid past 4NT is gated like
  the ask.
- Every gate is the chooser's, OR-ed with `gate_reader`: a partner who
  asks as the limited hand is still read and answered.

**The survey's source.** Under the default slam odds (`tuning.slam.odds =
table`, the double-dummy table keyed by the role count) the survey says
"game" on all four of the brief's hands; under the trick counter
(`counter`: partner dealt from his ranges, double dummy, the native
engine only) it matches the coordinator's 400-deal sims of 2026-12-20:

| South after 1C-1S-2S | sim (DD, 400) | table | counter | call, table | call, counter | Rick |
|---|---|---|---|---|---|---|
| AKT86.AJ762.K6.7 | 6S 62% | no | yes | 4S | 4NT | 4NT |
| KQJT9752.J.Q.K63 | 6S 15% | no | try | 4S | 4S | 4S |
| K983.KQ5.A3.AQ72 | 6S 54% | try | try | 4S | 4S | close: 4S or 6S |
| AKQ93.8.QJ842.KJ (board 861) | | try | ask | 4H (splinter) | 3C, 3D, 4NT, 5C, 5S | 3C, then 4NT |

Before (rules 60): 3C on all four (the five-loser try or the four-loser
control bid); board 861 went 3C 3D 3H and North asked 4NT. Now North
over 3H bids 4S (`.test`), and South never bids 3H: after 3D every side
suit is covered and he asks. The `.test` cases for the four hands run
with `tuning.slam.odds=counter` on the card line.

**Measurement.** 2,832 deals from the Pavlicek index (dealer North,
rotated: NS 26-35 HCP, each 6+, an eight-card major fit; 10,000 from
`pavlicek:1M@3` and 20,000 from `pavlicek:1M@5` with NS 27+), kept where
the base bids 1x-1M-2M/3M (responder captain, 1,404 boards) or
1M-2M/3M (opener captain, 1,428) uncontested; base = origin/main
4e2554fc (rules 60), every arm by `--rules-at` with one binary (rbb
0.32.0, rule language 12); `errors_diff.py`, the actor's contract
errors, p default. Runs in `bcc-worktrees/captain-survey-runs/`.

| arm | changed | verdict (halves) | p = 1 | distance from par | slams on changed boards, bid / made |
|---|---|---|---|---|---|
| A: rulings 1-2 only (limited hand never asks, cooperates; the 12-14 try kept) | 166 | +15.4 (-0.4 / +15.8) | +3 | 0 | 91 / 53 -> 125 / 74 |
| of which responder captain | 78 | +91.8 (+36.9 / +54.9) | | | 37 / 25 -> 60 / 43 |
| of which opener captain | 88 | -76.4 (-37.3 / -39.1) | | | 54 / 28 -> 65 / 31 |
| **F: all (table odds, the default)** | 777 | **+130.9 (+45.7 / +85.2, agree)** | +186 | +76 | 499 / 309 -> 280 / 198 |
| of which responder captain | 408 | +54.9 (-63.8 / +118.7) | | | 254 / 178 -> 228 / 167 |
| of which opener captain | 369 | +76.0 (+109.5 / -33.6) | | | 245 / 131 -> 52 / 31 |
| **FC: all, `tuning.slam.odds = counter`** (base with the counter changes nothing on this set) | 768 | **+540.8 (+261.0 / +279.8, agree)** | +565 | +460 | 426 / 263 -> 356 / 256 |
| of which responder captain | 428 | +279.8 (+50.2 / +229.6, agree) | | | 246 / 173 -> 269 / 201 |
| of which opener captain | 340 | +261.0 (+210.8 / +50.2, agree) | | | 180 / 90 -> 87 / 55 |
| FC, the MP copy (10 auctions differ from IMP) | 767 | +533.9 (+241.0 / +292.8, agree) | +560 | +453 | 428 / 264 -> 353 / 254 |

The MP copy of the set (the same deals, `[Scoring "MP"]`) bids the same
auctions as the IMP copy on all but one board under the table (F's
verdict there is identical) and all but ten under the counter: the
survey barely reads the scoring here. The verdicts are in IMPs either
way (errors_diff.py).

With the counter the survey finds more of the good slams (the
responder-captain family bids 23 more and makes 28 more) and drops the
bad ones (opener captain: 180 bid, 90 made -> 87, 55). The largest
losses by first differing call: 1H-2H-2S as a control bid where the base
bid 4H (15 boards, -62; 2S after 1H-2H is the cheapest control, the
same call as the help-suit try), 1x-1H-2H-4H where the base tried 3C (21,
-31); the largest gains: 1M-3M-4NT where the base bid 4M (23, +104),
1x-1S-2S-4S over the base's 3D (13, +71), 1x-1S-2S-4NT over 4S (29,
+67). **Question for Rick:** adopting the survey with its full gain needs
the counter as the slam odds (native only; WASM falls back on the
table, where the gain is +131).

Findings:
- Ruling 2 alone (cooperation without the minimum sign-off) loses on the
  opener-captain family (-76, both halves), as the 2026-12-14 arm W did:
  with the old count-based try the captain reaches slam through a
  cooperating partner too often. With the survey as the captain's gate
  (F) that family gains (+76): the captain tries far less (slams 245 ->
  52 on the changed boards, 53% made -> 60%), and the 12-14 opener gates
  are no better than the role-based ones on this set.
- The responder-captain family gains with F as well (+55, halves
  differ). The largest losses by first differing call: 1x-1M-3M-4NT now
  4M (35 boards, -121), 1M-2M-4NT now 4M (101, -111); the largest gains:
  1x-1M-2M-3D now 4M (14, +71), 3M-4NT now 4M (45, +57).
- F's game-force clause (the captain who cued asks once every side suit
  is covered) changes nothing on this set (F against the arm without it:
  0 boards).

**The shown-fit ask in competition (Rick, 2026-12-20).** Brill daily,
dealer E, NS vul: (2H) X (P) 4S (P), South J862.AJ.A.AKQT52 passed
opposite AKT97.Q95.K.J843; 6S makes. Rick: "4NT only not in competition
is wrong, particularly when the opponents preempt"; there is no clear
captain, but the ask is safe (5S makes facing no keycard), which is what
the survey decides, not captaincy alone.
- `rbb sim` (400 deals, DD, IMPs, Brill-GIB-BBO and 21GF-DEFAULT alike):
  6S +11.2 IMPs over 4S (SE 0.3), 6C +6.4, 6NT +5.1; 5S scores as 4S on
  every deal (it never fails).
- rkcb-1430.bid: the shown-fit ask gets a second block for competition
  (the uncontested one, `!they.bid`, "uncontested for now: in competition
  it cost", is unchanged). Its cost is recorded only in words
  (slam-entry.notes.md, Phase 1: "the first version asked on the wrong
  side"); the related last-suit fallback in competition cost -95 on 24
  corpus boards (rkcb-1430.notes.md, "Tried and dropped"). The new block
  never asks as the limited hand (`chooser_may_ask_keycards`), asks on
  the count or the survey (`captain_survey`), and not over partner's
  one-round force or artificial call (1H (2H) P (3H): the Michaels bidder
  tells) or his pass of my own game (KK relay, 4H doubled), and only with
  every side suit beside the fit controlled as far as I can see
  (`uncontrolled_beside`, slam-entry.bid). Loosening the uncontested
  block the same way broke five pack tests (Jacoby transfer and
  responder-rebid slam tries, KK relay); not done.
- vs-preempts.bid: the advancer's 4M over the takeout double (Lebensohl
  block) shows 15 HCP at most (was 7-26; Brill 9-14); a stronger
  five-card major borrows it at a lower priority.
- Measured on 4,000 Pavlicek deals, dealer East with a six-card suit and
  5-10 HCP, NS 25+ HCP and an eight-card major fit; base the branch
  before this change (48c4dc07). Without the control condition: +487.0
  IMPs on 190 changed boards (halves agree), but the corpus tripwire
  (`compare --limit 50`) lost 71.5 on 127 boards (halves -62.6 / -8.9,
  agree), mostly 4M+1 -> 6M-1 off two quick losers: that is the old
  cost coming back. With it: **+343.6 IMPs on 102 changed boards (halves
  +196.8 / +146.7, agree)**, p = 1 +330, distance from par +309; and the
  tripwire on those 57 scenarios -7.1 (halves +1.0 / -8.1, differ,
  single boards). Slams on the changed boards 0 -> 83 bid, 64 made. The
  other side's doubling errors -77 (our failing
  slams they did not double; not the actor's).

**Reading findings and follow-ups** (Rick 2026-12-20, from the same
report; not built here):
- 1M-2M on 21GF-DEFAULT reads 6-10 HCP, 3-4 trumps, no support-point
  range; Rick's constructive raise is 8-10 support points (the rule's
  floor `tp(M) >= 8` exempts a four-card raise). The limping raise
  1M-1NT-...-2M reads 6-10 HCP, 2-3 trumps; Rick: 5-7 support points.
  The survey samples these ranges, so a wider range dilutes it.
- A probe control bid: with every side suit controlled the captain may
  still control-bid as a question (1H-2H-2S: a 3D answer is worth more
  than a wasted club king), surveying again after the answer. Needs the
  control bids' `shows` to carry the control (today it is in `when`, so
  the knowledge after a cue does not see it: auction-understanding
  report, board 861).
- 2/1 game forces with both hands unlimited (captain uncertain) are not
  touched: 1H-2C-2H-3H-3S (3H should show extras; with 13-15 responder
  bids 4H, fast arrival), 1S-2C-2S-3S (opener with a minimum bids 4S;
  with a 6-1-5-1 and every side suit controlled, 4NT), 1S-2D-2S-3S-4C,
  and the inference from a call not made (1H-2C-2H-3H-3S-4C-4D: opener
  could have asked and cooperated instead, so a minimum, 12-15 declarer
  points, not 10-20). These depend on fast arrival and serious /
  non-serious 3NT, which should become card settings (neither is today:
  21GF-DEFAULT has no serious-3NT field; fast arrival lives in single
  modules).
- Jacoby 2NT: responder is captain at first (2NT asks), opener's rebid
  tells; after a non-limiting tell and responder's jump to game opener
  becomes captain. Facing the unlimited opener a cheap control below
  game costs nothing (1S-2NT-3C: Q642.Q84.K.KJ763 bids 3D, then 4S;
  today 4S). Pinned: 4S and 4NT on Rick's other two hands.
- Hand patterns as knowledge (Rick): partner's shape read as a
  distribution over patterns by frequency, not independent 0-8 lengths.

## Control bids start at the 3 level, in a game force (Rick, 2026-12-21)

Rick (2026-12-21): "Control bidding starts at the 3 level, and only in a
game-forcing auction. When the auction is not forcing to game (after a
single raise, 1H-2H or 1S-2S), a new suit is a help-suit game try, at the
2 or 3 level: 1H-2H-2S and 1H-2H-3C are help-suit tries, never control
bids." Both directions: the bidder chooses by that rule and partner
reads it that way.

Evidence: captain survey (#379) lost -62 IMPs on 15 boards in 1H-2H-2S
sequences, where a control-bid rule claimed 2S (or partner read it as a
control) against the help-suit / two-way try rules of `game-tries.bid`.
The control-bid block for `we.forcing = none | round` (the captain's try
after a non-forcing raise, which set `forcing=game` itself) made the
call at priority 12 and read partner's 2S/3x as one.

What changed:

- The game-force block (`we.forcing = game`) makes control bids from the
  3 level only (`cheapest_rank(x) >= 15`).
- The non-forcing block starts at the four level, or answers a raise to
  the three level (`partner.last = 3{trump}`: a limit or jump raise has
  invited game, so opener's or responder's new suit is a cue bid that
  forces to game). A new suit over a 2M raise (1M-2M, 1x-1M-2M) at the 2
  or 3 level is no longer a control bid, made or read; with the card's
  help-suit or two-way tries on, `game-tries.bid` owns 1M-2M-new suit.
  The captain with slam interest bids the keycard ask or game.
- Tests: `control-bids.test` (negative cases for 1H-2H and 1S-2S; the old
  3-level cooperation cases after 1C-1S-2S and 1S-2S-3C removed),
  `game-tries.test` (1H-2H-3C try, responder's answer).

Measurement (rbb v0.32.0, 21GF-DEFAULT both sides, `--rules-at` main
c8ee91a3 against the branch, `errors_diff.py`, actor contract errors,
p default):

- 2,000 random deals reaching 1M-2M (opener 13-20 and 5+ major, responder
  5-10 with 3+ support, no long enemy suit): 1 board changed (3D -> 4S
  over 1S-2S), +0 IMPs. On a default card with no help-suit try the
  change is nearly invisible on ordinary deals.
- The slam-enriched captain-survey set (CSel, 2,832 boards chosen
  because slam moves matter): 123 boards change, -424 IMPs (-3.45/bd;
  halves -156 / -268, agree). They are the captain's 3-level control
  tries over 1M-2M and 1x-1M-2M (2S/3C/3D, then the ask) replaced by
  4M or 4NT. This set is selected for slam tries, so it overstates the
  cost on real deals, but it shows what the ruling gives up: the cheap
  slam try below 3M.

Tripwire (`compare --limit 50`, all 17,205 boards, 21GF cards) and `bid
test` (6,666 cases): 4 boards change, +0 IMPs: three 2/1 game-force
auctions where the 2-level control bid 1H-2C-2D-2H-2S becomes 3D, the
first control at the 3 level; and 1D-1H-2H-2S-3D-4NT becomes 4H.

## Rick's answers on the first measurement (2026-12-21)

1. A new suit after a single raise is a help-suit try on every card by
   default, made and read, with no card field: `game-tries.bid` reads
   `bidding_conventions/help_suit_game_try` with `default true`; a card
   that plays two-way tries keeps its own scheme.
2. 1x-1M-2M-new suit by responder is a help-suit try too (below 3M, not
   opener's suit, 11-12; opener accepts with help in the suit or 14+
   support points, else 3M). Not with Spiral on (its 2NT is the ask).
3. 1M-3M-new suit stays a control bid (the limit raise invited game).
4. Slam route: the captain who wants slam (`captain_slam_pays`) with a
   side suit not controlled tries it as a help suit, whatever his
   strength (`slam_help_try`); partner's 4M accepts, and the captain asks
   for keycards (4NT). Games are measured first, slams beside them.

Measurement v4 (main c8ee91a3 vs branch, rbb v0.32.0, 21GF-DEFAULT, actor
contract errors p default; `hsgt-runs`):

| Set | boards changed | verdict | halves | distance from par |
|---|---|---|---|---|
| GT1: 1M-2M, opener 14-18 HCP, responder 6-10, combined 22-26, 2,000 deals | 59 | +29.9 IMPs (+0.51/bd) | +12.1 / +17.8, agree | +31 |
| GT2: 1D-1H-2H, opener 12-15, responder 9-12, combined 22-26, 2,000 deals | 45 | +0.0 (3H becomes 2S-3H, same contract) | | +0 |
| HSel: 2,000 random 1M-2M deals | 39 | +2.9 (+0.07/bd) | -10.0 / +12.9, differ | +3 |
| Tripwire, all 17,205 boards | 58 (all 1M-2M auctions) | +1.9 | +7.0 / -5.1, differ | |

Games bid (both sides' contracts at game level), against main: GT1 1,484
to 1,489 (made at DD 1,129 to 1,133), partscores 457 to 452, games missed
(par a game, we in a partscore) 264 to 260; HSel 1,217 to 1,221 games,
partscores 666 to 662, missed 311 to 308; GT2 unchanged (games 1,683,
missed 121). The try finds games, and the gain is real but small on the
default card, which already invited with 3M.

Slams (CSel, the 2,832-board slam-enriched set), beside, not the
verdict: -345 IMPs on 124 boards (-2.78/bd, halves -145 / -200, agree),
from -424 before the slam route; slam contracts 591 to 527, games 2,206
to 2,263. Still lost: the captain's 3-level control bid with the suit
controlled by neither hand and no help-suit try to make (1D-1H-2H-2S in
opener's suit excluded, 23 boards 1S-2S-3C), now 4M.

## The slam try in any suit, keycard without full controls (Rick, 2026-12-21, after CSel board 1318)

Board 1318 (1D-1S-2S, responder A7653.AKT7.J8.AK, opener K942.J952.AQ2.Q2,
par 6NT) bid 4S: the help-suit tries failed on weakness in the try suit,
and both 4NT rules failed on `!side_suit_uncontrolled` (partner's own
diamonds J8), so the survey was never consulted. Rulings:

1. A try in opener's first suit is fine when it is a minor (1D-1S-2S-3D:
   trumps never move from a major to a minor); not in a major
   (1H-1S-2S-3H is ambiguous).
2. The captain with slam interest (`captain_slam_pays`) uses the try as
   a slam try in any suit, whatever he holds there (`slam_help_try`: the
   cheapest side suit he cannot control); partner answers as for a
   normal try; the captain goes on to 4NT whatever the answer (4M or 3M)
   while the survey says slam.
3. 4NT keycard no longer requires every side suit controlled: controls
   are preferred, the survey (`we.worth_ask`) decides with the risk in
   it. Where there is no room for a try the survey alone chooses between
   keycard, game and slam.
4. The plain "game, 13+" rule yields: the try (13) and the ask (1) now
   outrank it where the survey favours slam. 1318 now bids 1D-1S-2S-3D,
   4S (help), 4NT, 5H, 6S (par was 6NT; the old control-bid auction also
   reached 6S).

Measurement v5 (same arms, `hsgt-runs`), games first:

| Set | boards changed | verdict | halves |
|---|---|---|---|
| GT1 1M-2M, combined 22-26 (2,000) | 60 | +32.9 IMPs (+0.55/bd), distance from par +34 | +12.1 / +20.8, agree |
| GT2 1D-1H-2H, combined 22-26 (2,000) | 48 | +0.0 | |
| HSel random 1M-2M (2,000) | | -2.4 (-0.06/bd) | -15.3 / +12.9, differ (noise) |
| Tripwire, 17,205 boards | 66 (64 in 1M-2M auctions) | +13.9 (+0.22/bd) | +6.0 / +7.9, agree |

Games bid 1,484 to 1,488, partscores 457 to 452, games missed 264 to 260
(GT1). Slams (CSel, beside): -177 IMPs on 125 boards (-1.42/bd, halves
-70 / -107, agree), from -345 before this round and -424 before the slam
route; slam contracts 591 to 594. Of the 106 changed boards in
1x-1M-2M auctions, 18 reach a different contract. The two boards outside
1M-2M auctions that change are 4NT asks after a game raise from the
relaxed survey rule (1S-4S-4NT, 1C-1D-1H-1S-4S-4NT). `bid test`: 6,677
pass.

## The captain never passes the decline (Rick, 2026-12-21, after v5)

v5 passed 3M when the captain's try was declined (CSel 490, 567, 1050,
1190, 1205, 1268, 1414, 1669, 1905, 2577 ended in 3M). `game-tries.bid`:
a try made on game or better values (the slam try, or a hand outside the
invitational `try_values` / `resp_try_values`) bids at least 4M over the
decline, 4NT while the survey says slam; only an invitational try passes.
Tests: 1D-1S-2S-3D-3S and 1D-1H-2H-3D-3H with a strong responder, and an
invitational try that still passes (`game-tries.test`); the old
`game-force.test:41` hand was above the try range and moved into it.

Measurement v6: GT1 +32.9 IMPs (+0.55/bd, halves +12.1 / +20.8 agree),
GT2 +0.0, random 1M-2M -2.4 (halves -15.3 / +12.9, differ), tripwire
+13.9 (66 boards, halves agree), CSel -129 (-1.03/bd, halves -32 / -97,
agree; v5 -177). `bid test` 6,680 cases, the one failure fixed above.

Slams that went down after try, accept, 4NT (v5 auctions). The slam
chance is `rbb slam-check` on the asker's hand against partner's range
as the engine reads it after his accept (the table layer; break-even
about 50% for 6M at IMPs, not the keycard-answer-aware `worth_ask`):

| Board | Auction (to the ask) | P(12+) | DD tricks in trump |
|---|---|---|---|
| 524 | 1C-1S-2S-3C-3S-4NT | 58.5% | 11 |
| 891 | 1D-1H-2H-3C-3H-4NT | 53.1% | 10 |
| 1331 | 1C-1S-2S-3D-4S-4NT | 59.0% | 11 |
| 1767 | 1D-1S-2S-3H-4S-4NT | 43.6% | 10 |
| 2295 | 1H-1S-2S-3C-3S-4NT | 69.5% | 10 |
| 2556 | 1D-1H-2H-3D-4H-4NT | 46.5% | 10 |
| 1977 | 1C-1H-2H-3C-4H-4NT | 39.4% | 11 |

Reading: 524, 891, 1331, 2295 were reasonable asks that lost on the deal
(slam 53-70%, 10-11 tricks). 1767, 2556 and 1977 asked at 39-47%: partner's
accept (4M) reads as 12-18 declarer points and 10-15 support points, so
the survey prices an average hand in a wide range; the ask went ahead
because `worth_ask` credits stopping at 5M after the answers, then bid 6M
on keycard answers. A judgment loss (width of the accept) more than a
misreading of the auction; narrowing what a 4M accept shows is the open
lever.

## What the try shows, and the answer by losers (Rick, 2026-12-21, board 1669)

Board 1669: opener declined South's 3H try holding K72 (Kxx counted as no
help), and South had tried with QT doubleton. Rick cites bridgebum's
help-suit game try page (Sources): the try suit is three or four cards with
exactly one of the top three honours, 2 to 2.5 losers (Qxx, Kxx, KJx, Axx),
no alert when it shows 3+ cards. In `game-tries.bid`:

- `needs_help(x)`: 3+ cards with exactly one of A, K, Q (xxx is not a try
  suit); the slam try also needs 3+ cards (`slam_help_try`, `x>=3`);
  with none, the captain's other route (the survey's 4NT, or game).
- The answer by losers in the first three cards, shortness counted:
  `help1` (AKx, AQx, KQx, Ax, Kx, singleton, void) accepts; `help2`
  (Kxx, Axx, Qxx, Qx, xx) accepts unless at the bottom of the range partner
  showed (the 1M-2M raise's 6-10: from 7 support points; the 1x-1M-2M
  raise's: from 13); xxx only at the top (9 and 14).
- Tests: Kxx/Axx/Qxx middle and bottom, AQx and a singleton at the minimum,
  xxx at the top and in the middle, a doubleton never the try suit, opener
  answering the responder's try (`game-tries.test`); tests that tried
  xxx suits now show the plain invitation or use one-honour suits.

Measurement v7 (same arms): GT1 +26.9 IMPs (+0.56/bd, halves +6.0 / +20.8,
agree; v6 +32.9), GT2 +0.0, random 1M-2M -8.4 (halves -15.3 / +6.9,
differ), tripwire +15.8 (55 boards, halves +10.9 / +4.9 agree), CSel -144
(-1.15/bd, halves -58 / -86, agree; v6 -129). Games bid 1,484 to 1,489,
games missed 264 to 260 (GT1). `bid test`: 6,692 pass. Board 1669 now bids
1C-1S-2S-4NT-5C-5D-5H-6S (par 6NT); 1318 bids 1D-1S-2S-4NT-5H-6S (the J8
doubleton is no try). The narrower try costs a little against v6 on the
games set: hands that tried xxx suits now invite plainly.

## Qx is two losers; the counter-odds arms (Rick, 2026-12-22, v8)

Rick (2026-12-22): Qx in the try suit is two losers in the losers count, so
the answer treats it like Kxx, Axx and Qxx: accept unless at the bottom of
the range. `help1` is now AKx, AQx, KQx, Ax, Kx, a singleton, a void; `help2`
holds Qxx, Kxx, Axx, Qx and a doubleton without an honour. Cutoffs unchanged
(7 / 9 on the 6-10 raise, 13 / 14 on the 12-15 raise): nothing in the data
below points at them, but no sweep of the cutoffs was run either.
Tests: Qx in the middle of the range accepts, Qx at the bottom declines
(`game-tries.test`).

A cost found on the way: under `tuning.slam.odds=counter` the slam try was
about 50 times slower on slam-heavy deals (every try candidate asks
`captain_slam_pays`, a double-dummy draw each time). `slam_help_try` now
tests cheap conditions first and needs `tp(M) >= 16` before it asks. The
5-board probe went from 123 s to 22 s with the same auctions.

Measurement v8: main c8ee91a3 against this branch, both arms with the PR 255
binary (rbb 0.32.0) and `--set tuning.slam.odds=counter`, `slam.make` at dd
(only the try differs), same sets as v7, actor's contract errors, p default:

| set | v7 (default odds) | v8 (counter odds) |
|---|---|---|
| GT1, 2000 deals of 1M-2M | +26.9 (halves +6.0 / +20.8) | +23.9 (+0.51/bd, halves +6.0 / +17.8, agree), 47 boards |
| GT2, 2000 deals of 1D-1H-2H | +0.0 | +0.0 (40 boards) |
| HSel, random 1M-2M | -8.4 | -16.1 (-0.52/bd, halves -23.0 / +6.9, differ), 31 boards |
| CSel, 2832 slam-enriched | -144 (-1.15/bd) | -91.1 (-0.62/bd, halves -17.0 / -74.1, agree), 146 boards |
| tripwire, `--limit 50`, 55 boards changed | +15.8 | +34.8 (+0.63/bd, halves +26.9 / +7.9, agree) |

`bid test`: 6,694 pass (the keycard-ask binary; with the PR 255 binary `kk-relay-signoff.test:45` fails on main c8ee91a3 as well, a binary difference, not this branch). GT1 games bid 1,470 to 1,476, made 1,115 to 1,119, games missed 264 to 260.
HSel: one board (566, a 1NT overcall 4S auction) costs 13 of the 16 IMPs: the
captain asks keycards over the opponents' 4S and bids 6S down one. That is the
survey 4NT (no longer needing every side suit controlled) acting in a
competitive auction, not the try; it is noted for the competitive follow-up.
CSel: slams bid 716 to 722, made 541 to 540. Ten boards stop in 4M in the base
and now bid a slam that goes down (232, 446, 490, 524, 891, 1205, 1331, 1769,
2295, 2789); no board goes the other way. 27 boards reach the same failing
slam in both arms. Boards 1050 and 1905 now bid the slam (1D-1S-2S-3D-4S-4NT
and 1D-1H-2H-3D-4H-4NT); with counter odds the base also finds them by other
routes.

## Sources

- **Captain and limited hand** (2026-12-20): Rick's rulings of that day
  (asker and teller; cooperation shows no extras; the captain's survey;
  by role, not by seat), relayed by the coordinating session; the
  survey hands from its `rbb sim` runs (400 deals each). Measured here.

- **The convention:** control (cue) bids once a suit is agreed in a game
  force, as Rick described them on 2026-09-25 ("Rewritten to Rick's
  description": the cheapest control first, skipping denies, past game
  shows first-round control). Beyond that description, standard practice,
  not yet cited to a book or article.
- **Rick's rulings:** 2026-09-23 (a singleton is a control; control-bid
  when there is room and an open suit; the answerer keeps showing
  controls; 33+ combined points; stop in game when a suit is unprotected
  in both hands); 2026-09-25 (denial by bypassing is "the actual bridge
  meaning", and the description quoted above).
- **BBA evidence:** 1,024 control bids in Slam_After_Major_Fit, Jacoby_2N
  and Splinters on 21GF-DEFAULT, read with `bba-cli --all-meanings` (what
  a control promises); BBA's ladder after `1S P 2N P 3S P` and
  `1H P 2N P 3H P` ("The ladder"). No `probes/*.toml` spec yet.
- **Corpus measurements:** the removal screen, the bypass fix and the
  rewrite (2026-09-25).
- **Where we differ:** BBA control-bids on far more hands, continues the
  ladder with a minimum, and sometimes bids on over game in the agreed
  suit ("Accepted differences from BBA").
- **The slam try after 1x-1M-2M/3M (2026-12-14):** standard practice
  (a control bid below game as a slam try over a limit raise, partner
  signing off with a minimum), not yet cited to a book; Rick's rulings
  of 2026-12-12 (captaincy, the slam primitive) as the basis; the
  targeted measurement above.
- **Opener's try after 1M-2M (2026-12-14):** Rick's ruling of that day
  (follow-up 2 to #288) and the targeted measurement above; standard
  practice, not yet cited.
- **The 1M-3M survey (2026-12-14):** Rick's guidance and ruling of that
  day; the S-LR measurement above.
- **Control bids start at the 3 level, in a game force (2026-12-21):**
  Rick's ruling of that day; the measurement above (`hsgt-controls`
  runs); standard practice for help-suit tries versus control bids, not
  yet cited.
- **What the help-suit try shows (2026-12-21):** Rick's ruling of that day;
  bridgebum.com, "Help Suit Game Try" (page cited 2026-12-21, no text
  copied): 3-4 cards with one of the top three honours, no alert for 3+
  cards. We differ in the answers' bottom and top thresholds, which are
  ours (the raise's range, measured above).
