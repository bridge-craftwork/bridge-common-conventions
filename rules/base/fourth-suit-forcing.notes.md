# fourth-suit-forcing: Fourth suit forcing

Built 2026-09-30 (Rick: the game-force state is triggered by "2/1, or 4th
suit forcing, or xyz 2d"). Until then the fourth suit was natural
whatever the card said.

- **When:** after 1x-1y-1z or 1x-1y-2z (three suits), responder's cheapest
  bid in the fourth suit at the two level; not by a passed hand. The
  fourth suit at the one level (1C 1D 1H 1S) stays natural.
- **Card:** on if any of `other_conventions.fourth_suit_forcing.play`
  (Bridge-Classroom), `.one_round` or `.game_force` (the .bbsa keys);
  game forcing with `game_force`, or `play` without `one_round`
  (21GF-DEFAULT), else one round (21GF-GIB, 12+).
- **Opener answers, in order:** three cards in responder's suit; a
  stopper in the fourth suit (notrump); five of his first suit; five of
  his second; four of the fourth suit; else his first suit again.
- **Responder** then bids game in a major fit, 3NT, or (one-round only)
  passes a minimum.

BBA (probe 2026-09-30, 1D P 1H P 1S P, responder 4-4 in hearts and
clubs): on 21GF-DEFAULT 12 HCP bids 2NT and 14-15 bid 2C with or without
a club stopper; on 21GF-GIB 2C from 12.

## Measured (IMPs vs BBA, par as the yardstick; 2026-09-30)

| version | random (20,000) | corpus |
|---|---:|---:|
| **ranked with the natural calls (kept)** | **+56** | **+180** |
| ranked above them (as BBA: the fourth suit before 3NT) | -23 | -506 |
| natural 3NT promises the fourth suit stopped | +34 | +75, and new "no rule" boards (+12 / +88) |

Accepted difference from BBA: with game values and a stopper we bid 3NT
directly; BBA goes through the fourth suit.

## Open

- Responder's later calls after the answers are the basic ones (game in a
  fit, 3NT); slam tries go through the general machinery.
- The fourth suit at the three level (1D 1S 2H 3C) is not covered.

## The fourth suit at the three level (2026-11-28)

The rule stopped at the two level (`cheapest_rank(w) <= 13`), so
1H-1S-2D-3C, 1D-1S-2H-3C (after a reverse) and 1C-1S-2H-3D had no
meaning. At the three level the fourth suit is game forcing on every card
that plays fourth suit forcing, one-round cards included: there is no
room below game for an invitation. 13+ points, 10+ opposite a reverse.
GIB: "Fourth suit forcing, 4+ S, 13+ total points" (1H-1S-2D-3C), "8+
HCP, forcing to 3NT" after a reverse. Opener answers through the same
`ask=fsf` ladder. Measurement: see responder-rebids.notes.md, "Holes
from the call grid".

## Game in a six-card major after the answer (2026-12-02, rebal-placement)

Responder's six-card major with game values now goes through fourth suit forcing (responder-rebids.bid no longer lets it bid 3NT), and after any answer that does not show three-card support responder bids 4M, not 3NT (rusty-bidding-bot BIDDING-MODEL 3.12). The cost: opposite opener's void 3NT is sometimes the only game. Measured with the rest in responder-rebids.notes.md.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 4 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Fourth suit forcing now sees the stopperless 3NT hands (2026-12-13)

responder-rebids.bid no longer bids 3NT after 1x-1y-1z without a stopper
in the fourth suit, and the four-card 4M raise with slam interest goes
through here too, so 1D-1H-1S-2C is asked far more often (2C was 16% of
responder's next calls on the S-FSF set). Opener's answers are unchanged:
2NT already needs `stop(w)`. The reading of 2C is still wide: "13+, game
forcing", with no shape and no "no stopper", because the earlier 3NT
denial is a disjunction the knowledge does not narrow (design item K).
Measurement and sources: responder-rebids.notes.md, "3NT needs a
fourth-suit stopper".

## After the relay: slow calls, the opener's major raise (2026-12-13)

`when answered fsf` is now the minimum branch. Slam interest goes the slow
way (`rules/slam/relay-continuations.bid`): 3y with six or more of
responder's suit (4y "Game: 6+" and "Game in the y fit" gain
`!relay_interest(y) | !under_game(y)`), 3m on a known minor fit, 4NT/6NT
after opener's notrump answer. New here: 4x, game in opener's own major
raised with three cards (`we.fit(x).min>=8`, `!fit_slam_values(x)`), ahead
of 3NT: 1H-1S-2D-3C-3H-3NT used to drop a known 5-3 heart fit. 3NT after
1x-1y-1z and 1x-1y-2z gains `!slam_possible_nt` in responder-rebids.bid, so
balanced 15+ hands ask first (measured in relay-continuations.notes.md:
S-SOL-BAL +71.9, halves differ; S-FSF -28.8, halves differ).

## Continuations, the one-level fourth suit, no game in our own artificial suit (2026-12-14)

Rick's ruling (2026-12-14, relayed): after the fourth suit, fast arrival
is the default. 4M is the minimum with six and no slam interest; 3M is
the stronger hand (six, game forcing, slam interest); 3C/3D set a minor
fit below game for slam exploration, then control bids or keycard. These
calls were already there for slam interest (`relay-continuations.bid`,
gate `relay_interest`: about 15 HCP with six opposite opener's floor); the
gate was kept, because the looser gate (opener's top, `worth_try`) lost
-0.75/bd on S-FSF (relay-continuations.notes.md, arm C2). New here:

- **No game in a fit that cannot exist.** After 1D-1H-2C-2S(FSF)-2NT, 4S
  was offered and read as "Game in the spade fit" (`base.bid`'s game-force
  fallback, `game-force.bid`'s last resort, `fit.bid`'s private-fit 4M),
  though the 2S was our own artificial ask and opener showed at most
  three spades. Each of those rules showed `S + partner.S.min >= 8`, which
  the reader evaluates as false, but a false `shows` still names the call:
  partner read 4S by it. They now need a fit the bidder's calls allow
  (`shown.S.max + partner.S.min >= 8`, public). The same leak was in
  NMF's 4M (1D-1H-1NT-2C-2D-4S).
- **The fallback quantitative 4NT** (`slam-entry.bid`) shows a balanced
  hand (it read "6+ hearts, unbalanced" after 1D-1H-1NT-2C-2D).
- **Opener over the slow 3m**, with a notrump bid behind him, signs off in
  3NT without slam values of his own (it went to 5m).
- **The one-level fourth suit is natural.** After 1C-1D-1H the cheapest
  fourth suit is 1S; the ask rule took it as artificial and game forcing,
  but partner read it by responder-rebids' natural "4+ spades" (a higher
  rule; `read_as`), and so did responder later (S-SJS3 board 271:
  .A975.AKJ753.AT3, 1C-1D-1H-1S-2S-4S with a spade void; about -129 IMPs
  pooled on the S-SJS sets by the controller's diagnosis). The ask now
  needs the two level (`cheapest_rank(w) >= 10`); 1S is natural, forcing
  one round, and a game-forcing hand without four spades jumps to 2S,
  which asks as the fourth suit does. ACBL, "Fourth-suit Forcing": "In
  this auction, most players treat 1S as natural and forcing. A jump to
  2S denies a four-card spade suit, but promises values for game."
  Cohen ("Fourth Suit Forcing", larryco.com) notes 2S as the fourth suit
  after 1C-1D-1H as a partnership option.
- **Opener over the self-set 3M** with a singleton or void: a sign-off
  was tried and lost about -300 IMPs; not adopted
  (relay-continuations.notes.md).

**Measured (2026-12-14)**, one binary (rbb v0.25.0), `compare --par-all`,
BBA reference bid once (bba-cli, 21GF-DEFAULT both pairs), base the
merge base 1466384, variant this branch (5e897aa); `errors_diff.py`
VERDICT, the actor's contract errors, p default, even/odd halves. Sets:
S-FSFX, 1,638 Pavlicek deals (`pavlicek:1M@7`, dealer N) whose base
auction reaches the fourth-suit ask (`rbb select` pool of 12,000 bid by
the base, filtered on the rule); S-NMFX, 2,000 reaching the NMF ask; and
S-SJS / S-SJS2 / S-SJS3 (relay-continuations.notes.md), the one-level
route.

| set | boards | changed | IMPs | per changed | per board | halves |
|---|---|---|---|---|---|---|
| S-FSFX | 1,638 | 15 | +39.0 | +2.60 | +0.024 | +15.0 / +24.0, agree |
| S-NMFX | 2,000 | 164 | +32.0 | +0.19 | +0.016 | -34.1 / +66.0, differ |
| FSF + NMF | 3,638 | 179 | +71.0 | +0.40 | +0.020 | -19.1 / +90.0 |
| S-SJS | 2,000 | 75 | +85.9 | +1.15 | +0.043 | +5.0 / +80.9, agree |
| S-SJS2 | 1,681 | 43 | -2.0 | -0.05 | -0.001 | -15.0 / +13.0, differ |
| S-SJS3 | 1,690 | 53 | +152.0 | +2.87 | +0.090 | +113.0 / +39.0, agree |
| S-SJS pooled | 5,371 | 171 | +235.9 | +1.38 | +0.044 | +103.0 / +132.9, agree |

By first differing call: the one-level fourth suit (1C-1D-1H, 1S -> 2S)
+158 on the S-SJS sets; opener's 3NT over the slow 3m (5D -> 3NT +174
over all sets, 5C -> 3NT -76: S-NMFX -68 on 9 boards, natural 5-5 hands
passing 3NT with a slam on); opener's 2D after NMF (2NT -> 2D) +23 on 121
boards.


## The major answer reads six (Rick, 2026-10-16, applied 2026-12-15)

Opener's "Five or more {x}" answer to the fourth suit (1H-1S-2C-2D-2H) read
hearts 5-7, against Rick's 2026-10-16 ruling that a major rebid reads six or
more in any context, the five-card one being the least lie. It is now "Six
or more" for a major (hearts 6-7 after 1H-1S-2C-2D-2H); a five-card major
still bids it, as the lowest rule, and is read as six. A minor stays "five or
more". The same ruling and a reading follow the 2/1 rebids (rebids.notes.md).
Gap found by the KK reveal inventory (rusty-bidding-bot docs/slam-reveal-inventory.md, 2026-12-15, sections 2d and 2e).

## Sources

- **Call grid, 2026-11-28** (rusty-bidding-bot `docs/reviews/2026-11-27-call-grid.md` and `tables.md`, branch `undefined-calls`): the "basic" holes, calls GIB's tree (BBO `gibrest`, archived) and a named Brill rule set (`/explain`) both define where we had no rule. Rick, 2026-11-28: fill the grid, uncontested families first; one-point range differences stay (BIDDING-MODEL 3.10). Meanings: standard practice, cross-checked with GIB and Brill; Brill-only conventions left for the Brill-card pass.
- Rick, 2026-09-30.
- Fourth suit forcing (answer order): standard practice, not yet cited.
- BBA probe above (`rbb probe --prefix "1D P 1H P 1S P"`, 21GF-DEFAULT and
  21GF-GIB).
- Rebalance step 1 (placement), 2026-12-02: BEN checkpoint ck-bottom541067b (rusty-bidding-bot .rbb-cache/match/), 100k random deals (Random_Pavlicek_21GF) against pack 2078ae6; GIB's tree (gib_tree.py) for the meanings; rusty-bidding-bot docs/BIDDING-MODEL.md 3.12.
- P2, P3 (2026-12-13): responder-rebids.notes.md, "3NT needs a fourth-suit stopper".
- **After the relay (2026-12-13):** `docs/strong-one-level-path.md`, `rules/slam/relay-continuations.notes.md` (Cohen, "1-level Wrap-up (Part 1)"; ACBL, "Fourth-suit Forcing"; Bridge World Standard; principle of fast arrival).
- **Continuations (2026-12-14):** Rick's ruling relayed by the controller (fast arrival the default: 4M minimum, 3M stronger, 3m sets a minor for slam); ACBL, "Fourth-suit Forcing", https://www.acbl.org/learn_page/fourth-suit-forcing/ (the one-level 1S natural, the jump to 2S game values without four spades); Larry Cohen, "Fourth Suit Forcing", https://www.larryco.com/bridge-articles/fourth-suit-forcing (2S as the fourth suit after 1C-1D-1H, a partnership option); principle of fast arrival.
- Rick, 2026-10-16 (a major rebid reads six; the five-card least lie is read as six), applied to the fourth-suit answer 2026-12-15; gap found by the KK reveal inventory (rusty-bidding-bot docs/slam-reveal-inventory.md, 2026-12-15, sections 2d and 2e).
