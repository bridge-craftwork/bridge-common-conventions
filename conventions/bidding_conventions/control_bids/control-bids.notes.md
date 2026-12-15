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

## Sources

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
