# The strong one-level path for responder (design, 2026-12-13)

Status: **implemented** on branch `strong-one-level-path` (2026-12-13; decisions,
measurement and the test hands that moved: `rules/slam/relay-continuations.notes.md`).
Designed on branch `strong-one-level-design`
off `origin/bottom-review` (7d3d8cc, #260 merged). Follow-up that #260
(Soloway jump shifts, 17 HCP floor, Rick 2026-12-13) needs before a
release: Rick ruled to keep the standard and fix the follow-ups (common
floors, not masking).

## 1. The problem, measured and seen

#260 moved responders with 15-17 (and some 18+) from the two-level jump
shift to a one-level response. On the S-SJS set (2,000 deals) that cost
**-438 IMPs** (-0.41/bd, halves -150 / -287): balanced 15-17 with five
cards -290, 15-17 with a six-card suit -240, 18+ with five cards -118
(`rules/base/responses.notes.md`, "Soloway jump shifts"). The worst boards
miss slams.

The one-level path has a game-forcing relay already: 21GF-DEFAULT plays
**fourth suit forcing as a game force**, **New Minor Forcing** after a 1NT
(invitational+) and 2NT rebid, and **game-forcing NMF after opener's minor
rebid** (`1D-1M-2D-3C`, `1C-1M-2C-2D`). What is missing is **what comes
after the relay**. Asked of the engine (rel025 binary, rules at
origin/bottom-review, card 21GF-DEFAULT, `rbb call`):

| responder | auction | today | what it loses |
|---|---|---|---|
| K2.AQJ543.AQ4.32 (16, six good ♥) | 1D-1H-1S-2C-2D | 4H "Game: 6+ ♥" | the same call as a 13-count; opener can never cooperate |
| same | 1C-1H-1NT-2D-2NT | 4H "Game in the heart fit" | as above |
| same | 1D-1H-2D-3C-3D | 3NT | six-card major and slam values, both lost |
| same | 1C-1H-2D (reverse) | 6NT direct (`over-3nt.bid:120`) | skips the suit slam; there is no 3H after a reverse at all |
| 92.AQJ543.K54.K2 (13) | 1D-1H-1S-2C-2D | 4H | correct, but indistinguishable from the 16-count above |
| 32.AQJ54.A4.KQ32 (16, club fit) | 1C-1H-1S | 3NT "Game: 13+" | the minor fit is never shown |
| same | 1C-1H-1S-2D-2NT | 3NT | ditto, after the relay |
| KJ2.AQJ54.A4.Q32 (16 balanced) | 1C-1H-1S | 3NT | opener's 1S goes to 18: 34 between us is possible, no way to invite |
| AKJ54.K32.A4.J32 (16, three ♥) | 1H-1S-2D | 4H "Game in opener's major" (prio 1) | slam never looked for |
| same | 1H-1S-2D-3C-3H | **3NT** | a known 5-3 heart fit dropped (the FSF answer rules raise only responder's suit) |

So two kinds of fault:

1. **After the relay, responder has only game calls** (`fourth-suit-forcing.bid`
   "Responder places the contract", `new-minor-forcing.bid` `when answered
   nmf` / `nmf_gf`): game in responder's major, 3NT, pass. No call sets a
   trump suit below game with slam interest, none raises **opener's** suit
   (the 1263/153 type: `1H-1S-2D-3C-3H-3NT-4H` instead of `2S-...-7H`), and
   there is no quantitative 4NT.
2. **Direct game calls do not ask whether slam is possible.** 3NT after
   1x-1y-1z "13+", 4M in opener's major after 1H-1S-2D (prio 1, ahead of the
   relay), 6NT on the count after a reverse with a six-card major.

The jump shift's virtue was that it named type and strength in one call, so
the slam machinery (control bids, keycard, `we.slam`) had a trump suit and
a floor. The fix gives the one-level path the same two facts one round
later: **relay, then a slow natural call that sets the type below game.**

## 2. What the sources say

Read 2026-12-13 (fetched once each; paraphrased).

- **Responder's jump rebids after opener's one-level rebid are
  invitational** in standard methods. Larry Cohen, "1-level Wrap-up
  (Part 1)": a second-round jump by responder is invitational; game
  forcing hands use fourth suit forcing, played "100%" game forcing, and
  responder then makes a natural forcing bid next turn. Bridge World
  Standard (complete system, section I): after opener's new-suit rebid,
  2NT or three of a bid suit is invitational. The ACBL SAYC booklet
  (annotated 2006 text) gives the jumps as invitational too; the pack
  plays them so today (`responder-rebids.bid`: 3y "Invitational: 6+, 11-12").
- **Fourth suit forcing**: ACBL "Fourth-suit Forcing" (ACBL staff, 2018,
  updated 2021): most play it as game forcing; opener shows three-card
  support, a stopper, extra length, else rebids his suit. Bridge Bum
  describes the one-round version. Neither names responder's slam
  continuations; Cohen's "natural forcing bid next turn" is the whole of
  the published guidance found. BWS: the fourth suit at the two or three
  level after opener's new-suit rebid is forcing to game, and a bid one
  level above a game-forcing fourth-suit bid is a splinter.
- **The pace of the continuations**: the principle of fast arrival (in a
  game force the jump to game is the minimum, the slower bid shows extras;
  Wikipedia "Principle of fast arrival", Bernard Magee's glossary).
  **BWS plays the opposite** (section III, slow arrival: between two
  game-forcing bids in one strain the jump is the stronger or a picture
  bid). The pack has played fast arrival since 2026-09-30
  (`slam-entry.bid`, "Fast arrival": the cheapest bid in a known fit agrees
  it with slam interest, the game jump is the minimum).
- **Two-way checkback / XYZ**: P. F. Dubois, *Bridge Bidding* (2024),
  ch. 32 "Advanced Checkback": with two-way NMF the game-forcing 2D leaves
  a "slow-shows" approach to slam, and frees the direct jumps: 3M is a
  slam try with a good suit, a jump in opener's minor a slam try. Larry
  Cohen, "Two-Way New Minor Forcing": 2D is the game force, for game or
  slam hands. The pack has both (`xyz.bid`, `two-way-nmf.bid`); **no stock
  card plays either** (checked: `rbb card import-bbsa` on every
  `cards/bbsa/*.bbsa` and the JSON cards); the self A/B against NMF was
  neutral (xyz.notes.md, 2026-10-05: -28, halves disagree).
- **Jump to four of a minor**: BWS: after opener's new-suit rebid it is a
  splinter; after a same-suit rebid, natural and forcing. The pack plays
  4m as a splinter after 1x-1y-1z (`splinters.bid:508`) and Gerber over a
  1NT rebid (`gerber.bid:149`).
- **Walsh**: not on 21GF-DEFAULT; changes only 1C-1D bypasses, not this
  path.
- **Root and Pavlicek, *Modern Bridge Conventions*; Grant and Rodwell,
  *Two Over One Game Force***: not consulted directly (no copy at hand);
  Root and Pavlicek enter only through Bridge Bum's Soloway page, as in
  #260. Nothing below rests on them.

What the sources agree on: keep the jumps invitational, use the game
force, and show the hand naturally afterwards. What they leave to the
partnership is exactly the gap: the meaning of responder's third call.

## 3. The design chosen for 21GF-DEFAULT

**Principle.** Strong hands that respond at the one level **relay** (the
fourth suit, NMF, game-forcing NMF; XYZ's 2D on cards that play it) and
then make a **slow natural call below game that names the type and sets
the trump suit**; game jumps after the relay are the minimum (fast
arrival, as the pack already plays). Jumps on responder's second call stay
invitational. No new conventions, no card field changes, nothing that BBA
reads differently at the first two calls.

Names: `gf_relay` below means "our side is in a game force created by
responder's artificial relay and opener has answered it": `when answered
fsf(x,y,z,w)`, `when answered nmf` once responder's call forces to game,
`when answered nmf_gf`, `when answered xy_gf`. The rules live in one place
(new module `rules/base/relay-continuations.bid`, `needs fourth-suit-forcing,
new-minor-forcing, slam-entry`) so that every relay shares them; the
existing "places the contract" rules stay as the minimum branch.

**Strength terms.** No new numbers. Slam interest is slam-entry's
`slam_interest(t)` (the role-aware count on partner's floor, 29 long hand /
31 short or equal), the term the fast-arrival rules use today. For
notrump, `slam_possible_nt = hcp + partner.hcp.max >= 33` (slam opposite
opener's top) and `slam_sure_nt = hcp + partner.hcp.min >= 33` (slam-entry's
6NT count). Measurement arm C2 (section 5) tries `we.worth_try(t)`
(PRIMITIVES 5.4: worth bidding with partner at his top) in place of
`slam_interest`: it is the primitive whose definition *is* "slam interest",
but it has never been measured.

### 3.1 Type (a): one-suiter, six or more in responder's suit y

After `gf_relay`, opener having denied three-card support:

| call | meaning | sets |
|---|---|---|
| **3y** (cheapest y, below game) | 6+ y, game forcing, slam interest: `y>=6, slam_interest(y)` (y as trump, responder the long hand) | `trump=y` |
| 4y (major) | 6+ y, minimum: `y>=6, !slam_interest(y)` (today's rule, priority kept below 3y) | |
| 3NT | unchanged: no six-card major (BIDDING-MODEL 3.12 keeps the six-card major out of 3NT) | |

After a two-level answer there is room: 1D-1H-1S-2C-2D-**3H**,
1C-1H-1NT-2D-2NT-**3H**, 1D-1H-2D-3C-3D-**3H**, 1D-1H-2C-2S-3C-**3H**. With
a minor (1C-1D-1H-1S... is natural at the one level; 1H-1S-2C-2D-2H-3D is
rare) the same rule reads 3m/4m with `cheapest_rank <= 20` (four of a minor
stays under game).

**After a reverse** (1x-1y-2z, z ranking above x; opener 17+ in this pack),
there is no relay needed: responder's **3y = 6+ y, good suit
(`quality(y)>=good`), game forcing, sets trump=y**; 4y = to play, no slam
interest (`!slam_interest(y)`). Today 3y after a reverse is undefined (no
rule) and the hands go to 6NT or the fourth suit. The 6NT on the count
(`over-3nt.bid:120`, "after 1x 1y 2z") gains `!(y>=6)`, so a six-card
suit is shown before notrump is chosen.

**Opener's continuation.** Nothing new: with a trump suit set and
`forcing=game`, `control-bids.bid` (priority 12) control-bids, the minimum
signs off in 4y (`slam-catch.bid`, "Signoff"), and either hand may ask with
`rkcb-1430.bid` (the stronger hand, `stronger_hand`). Checked on
1D-1H-1S-2C-2H-3H today (the existing "agrees ♥" rule): opener's
candidates are control bids, 4NT, then the sign-off. The 3y here is read
the same way.

### 3.2 Type (b): a fit with opener

**After `gf_relay`**, a raise of **either of opener's suits** (x or z) below
game is natural, game forcing, sets trump and shows slam interest:
`shows we.fit(t).min >= 8, slam_interest(t)`; with a major t at four (4M)
it is the minimum, and with a minor t the minimum bids 3NT (stoppers known)
or 5m (`!slam_interest(t)`). This is slam-entry's fast-arrival rule
extended to the relay answers, with two changes:

- the minors at the **three** level count (`3m` after a relay answer is no
  longer "natural, not agreeing"; the relay has already forced to game, so
  3m below 3NT is the slow call);
- opener's **major shown by his opening** counts even when the agreeing call
  is 4M (the 1H-1S-2D-3C-3H case): 4M with three-card support is placed
  **ahead of 3NT** in `fourth-suit-forcing.bid` `when answered`, and a
  slam-interest hand goes on with the ask (`fit_slam_values`) instead.

**Before the relay**, the direct game raise of opener's major must not take
slam hands: `responder-rebids.bid:264` ("Game in opener's major: 3+ ♥, 13+
support points", priority 1) gains `when !fit_slam_room(x)` exactly as the
4M game raise at `responder-rebids.bid:201` already has; the hands it
releases go through the fourth suit (3C in 1H-1S-2D-3C) and agree hearts
on the next round.

**Jump to four of opener's minor** is not used for this (it is a splinter
after 1x-1y-1z in the pack and in BWS, Gerber over a 1NT rebid on this
card). The minor fit goes relay-then-3m.

**Over a 1NT rebid** (opener 12-14), NMF is invitational+; responder's
**3x** (opener's minor) after any NMF answer = 4+ support, game forcing,
slam interest, sets trump=x. Today it has no rule.

### 3.3 Type (c): balanced

1x-1y-1z leaves opener 12-18. A balanced responder for whom slam is
possible opposite opener's top (`slam_possible_nt`: 15+ HCP) no longer bids
3NT directly: **3NT gains `!slam_possible_nt`** (the "Game: 13+" rule at
`responder-rebids.bid:193`, and its two-level twin at `:253`), and those
hands use the fourth suit. After opener's answer:

| answer | responder |
|---|---|
| three-card support for y (five-card y) | agrees y below game: slam-entry's "agrees ♥/♠, slam interest" (exists, fires today) |
| 2NT / 3NT (stopper) | **4NT quantitative** (`slam_possible_nt, !slam_sure_nt`, `sets ask=quant`); **6NT** with `slam_sure_nt`; 3NT with neither |
| a minor rebid or second suit | as 3.2 if a fit; else 4NT/3NT as above |

Opener answers 4NT with one-nt.bid's `when asked quant` (6NT from 32
between us), which already answers the fallback quantitative 4NT
(slam-entry.bid:213).

Why not a direct 4NT over 1x-1y-1z: it skips the 5-3 major fit that the
fourth-suit answer finds, and the 5-card balanced hands are the biggest
loser (-290). The FSF-before-3NT version measured badly on 2026-09-30
(-79 random, -686 corpus) **for all game hands**; this sends only the
15+ hands, where 3NT is the call that loses the slam.

After 1x-1y-1NT (12-14): nothing new for balanced 15-18 (at most 32
between us); 19+ has the quantitative 4NT already (`responder-rebids.bid:1698`).

### 3.4 What does not change

- Responder's jump rebids (3y, 3z, 2NT) stay **invitational** (Cohen, BWS,
  SAYC). One gap filled while here: **1x-1y-1z-3x** (jump preference to
  opener's minor) has no rule on 21GF-DEFAULT; it is the standard
  invitational jump preference (BWS: "three of a previously bid suit is
  invitational"), `x>=4, strength=invite`. Without it a forcing 3x after
  the relay would have no invitational twin to read against.
- The Soloway jump shift (17+) and its follow-ups (`soloway.bid`).
- Opener's answers to the relays (`when asked fsf`, `nmf`, `nmf_gf`).
- XYZ and two-way NMF: the continuations attach to `xy_gf` too, so cards
  that play them get the same slow natural calls. Their direct 3-level
  jumps (Dubois: slam tries) are not touched: the pack plays them
  invitational, and changing them is a card question (Q2).

### 3.5 The slam judgment hook

Once the relay has forced to game and responder's third call has set the
type, the auction is one the slam layer already handles:

| type shown | state | takes over |
|---|---|---|
| (a) 3y one-suiter, (b) raise of x/z, 3y after a reverse | `trump=t`, `forcing=game` | `control-bids.bid` (opener's cues, priority 12) and `slam-catch.bid` sign-off; `rkcb-1430.bid` 4NT by the stronger hand; `slam_values` / `fit_slam_values` (slam-entry); the direct-slam count where the card has no ask; the keycard odds `we.keycards_high` / `keycards_assume_high` (PRIMITIVES 5.2) |
| (c) balanced, no fit | `ask=quant` | `one-nt.bid` `when asked quant`; slam-entry 6NT/7NT on the count |
| fit found by opener's answer (three-card support) | slam-entry "agrees ♥/♠, slam interest" | as the first row |

`we.slam(t)` / `we.worth_yes` (PRIMITIVES 5.3/5.4) read the role-aware
counts (responder long in (a), short in (b)) and are the arm-C2 gate.
`captain` (PRIMITIVES 2.4) needs nothing: opener's 1NT / 2x rebids limit
him, so responder is captain there; after 1x-1y-1z opener is unlimited and
the slow call hands him the decision, which is the point of the design.

## 4. Changes to existing rules (for the implementer)

| file | change |
|---|---|
| new `rules/base/relay-continuations.bid` (+ `.notes.md`, `.test`) | 3.1, 3.2 (after relays), 3.3 (4NT/6NT after the answer) |
| `rules/base/fourth-suit-forcing.bid` | `when answered`: add 4x (opener's major, 3+ support) above 3NT; 4y "Game: 6+" gains `!slam_interest(y)`; 3NT gains `!slam_possible_nt` only where opener's range is still open |
| `conventions/.../new-minor-forcing.bid` | `when answered nmf` / `nmf_gf`: 4M game rules gain `!slam_interest(M)`; 3NT gains `!slam_possible_nt` where it applies; 3x (opener's minor) defined |
| `rules/base/responder-rebids.bid` | `:193`, `:253` 3NT gains `!slam_possible_nt`; `:264` 4M in opener's major gains `!fit_slam_room(x)`; after a reverse, 3y (6+, good, GF, trump) and 4y `!slam_interest(y)`; 1x-1y-1z-3x jump preference (invitational) |
| `rules/slam/over-3nt.bid` | `:120` (after 1x 1y 2z) and its 1x-1y-1z twin: 6NT gains `!(y>=6)` |
| `rules/slam/slam-entry.bid` | export `slam_possible_nt`, `slam_sure_nt`; the "agrees" rule's `cheapest_rank(m) >= 20/21` minor gate opens to 3m inside `gf_relay` only |
| `rules/base/responses.notes.md`, `fourth-suit-forcing.notes.md`, `new-minor-forcing.notes.md` | the ruling, sources, measurement |

No engine change, no language bump: every term used exists
(`when answered`, `slam_interest`, `fit_slam_room`, `we.worth_try`,
`quality`, `sets trump`).

## 5. Measurement plan

Convention follow-up, so the CLAUDE.md "Pace" fast lane, but this one
decides whether #260 can ship, so three arms on paired deals, one binary
(rbb 0.25.0, `--rules-at` for the bases):

- **A** = pre-#260 merge base `e466c2d` (the jump shift at 15+ with any five);
- **B** = #260 alone, `7d3d8cc` (origin/bottom-review);
- **C** = #260 + this follow-up (gate `slam_interest`);
- **C2** = as C with `we.worth_try(t)` as the slam-interest gate.

Sets (`rbb select --rotate`, 10M Pavlicek index, 2,000 each, `[Dealer]`
rewritten to N, BBA reference bid once by bba-cli on 21GF-DEFAULT):

| set | `--where` | why |
|---|---|---|
| **S-SJS** (exists) | `hcp(north)>=12 && hcp(north)<=17 && hcp(south)>=15 && hcp(south)<=19 && (spades(south)>=5 \|\| hearts(south)>=5 \|\| diamonds(south)>=5) && hcp(east)<=7 && hcp(west)<=7` | the population #260 moved; same deals as the -438 |
| **S-SOL-BAL** (new) | `hcp(north)>=12 && hcp(north)<=18 && hcp(south)>=15 && hcp(south)<=18 && shape(south, any 4333 + any 4432) && hcp(east)<=7 && hcp(west)<=7` | 3.3 moves balanced 15+ hands without a five-card suit from 3NT to the fourth suit; #260 did not touch them |
| **S-FSF** (exists, forcing-ask-denials) | as in that draft | tripwire: the 13-14 game hands must not change |

Reach check first (WORKFLOW §5): `bid-pbn --json` on 200 deals of each
set, arm C: most must reach a relay and responder's third call.

Runs: `compare --par-all --json` per arm and set; `errors_diff.py X.json
C.json` VERDICT (p-weighted contract errors, `--p-model default`, the side
that made the first differing call), **with even/odd halves**, distance
from par beside it, and the table by first differing call and by hand
type (as #260's notes). Report:

1. **C vs B** (does the follow-up gain? the adoption question): must gain,
   halves agree. Expect most of it on S-SJS rows 2-3 of the loss table
   and on S-SOL-BAL.
2. **C vs A** (what the release carries against before #260): reported;
   its acceptance is Q1.
3. C2 vs C, same yardstick: pick the gate.
4. Tripwires: `bid test` all green, `bid check` clean,
   `scripts/desc_lint.py` 0; corpus `compare --limit 50` (all scenarios)
   C vs B, changes only at responder's third call and after; S-FSF C vs
   B neutral (halves straddle zero).

CPU: each compare of 2,000 deals is a check (4 tokens, `cpu-gate.sh`);
the bba-cli reference for S-SOL-BAL is a `-c 6` study. Base JSONs for A
and B on S-SJS can be reused from #260's run if still on disk (they were
not found under `bcc-worktrees/` on 2026-12-13: rerun).

## 6. `.test` lines

Card 21GF-DEFAULT, dealer N. Lines marked *(new)* fail today (today's
call in the comment).

```
# relay-continuations.test
card    21GF-DEFAULT
dealer  N
# seat hand              | auction                           | expect | why
# (a) one-suiter after the relay
S K2.AQJ543.AQ4.32       | 1D P 1H P 1S P 2C P 2D P          | 3H     | (new; today 4H) six good hearts, 16: slow, sets hearts, slam interest
S 92.AQJ543.K54.K2       | 1D P 1H P 1S P 2C P 2D P          | 4H     | 13, six hearts: fast arrival, the minimum
S K2.AQJ543.AQ4.32       | 1C P 1H P 1NT P 2D P 2NT P        | 3H     | (new; today 4H) after NMF: six hearts, slam interest opposite 12-13
S K2.AQJ543.AQ4.32       | 1D P 1H P 2D P 3C P 3D P          | 3H     | (new; today 3NT) after game-forcing NMF: six hearts, slam interest
S K2.AQJ543.AQ4.32       | 1D P 1H P 2C P 2S P 3C P          | 3H     | (new; today 4H) after the fourth suit, opener's 3C: six hearts, slam interest
N AK32.K2.AQ954.32       | 1D P 1H P 1S P 2C P 2D P 3H P     | 3S     | (new) 16 with the spade ace opposite slam interest: a control bid
N Q432.K2.KQJ54.Q2       | 1D P 1H P 1S P 2C P 2D P 3H P     | 4H     | (new) 13, no extras: the sign-off
# (a) after a reverse
S K2.AQJ543.AQ4.32       | 1C P 1H P 2D P                    | 3H     | (new; today 6NT) six good hearts opposite a reverse: game forcing, sets hearts
S K2.AQJ543.Q54.32       | 1C P 1H P 2D P                    | 4H     | (new; today 2S) 12, six hearts: game, no slam interest
# (b) a fit with opener
S 32.AQJ54.A4.KQ32       | 1C P 1H P 1S P                    | 2D     | (new; today 3NT) club fit and 16: the fourth suit, not 3NT
S 32.AQJ54.A4.KQ32       | 1C P 1H P 1S P 2D P 2NT P         | 3C     | (new; today 3NT) after the relay: clubs agreed, slam interest
S AKJ54.K32.A4.J32       | 1H P 1S P 2D P                    | 3C     | (new; today 4H) 16 with three hearts: the fourth suit first, not the game raise
S AKJ54.K32.A4.J32       | 1H P 1S P 2D P 3C P 3H P          | !3NT   | (new; today 3NT) opener's fifth heart: the 5-3 fit is played
# (c) balanced
S KJ2.AQJ54.A4.Q32       | 1C P 1H P 1S P                    | 2D     | (new; today 3NT) 16 balanced, slam possible opposite 18: the fourth suit
S KJ2.AQJ54.A4.Q32       | 1C P 1H P 1S P 2D P 2NT P         | 4NT    | (new; today 3NT) quantitative
S KJ2.AQJ54.A4.Q32       | 1C P 1H P 1S P 2D P 2H P          | 3H     | three hearts shown: agrees, slam interest (today already)
N AQ32.2.KJ3.AKJ32       | 1C P 1H P 1S P 2D P 2NT P 4NT P   | 6NT    | 18 opposite 16+: accepts
S KJ2.AQ954.Q43.Q2       | 1C P 1H P 1S P                    | 3NT    | 14, stoppers, slam impossible (14+18<33): still 3NT
# the jump preference stays invitational
S 9.K543.KQ654.K32       | 1D P 1H P 1S P                    | 3D     | (new; today 2NT with a singleton spade) 11, five diamonds: invitational jump preference
```

The last line: today the 2NT invitation (`responder-rebids.bid:190`, gated
only by `z<=3`) takes this hand with a singleton in opener's second suit;
the jump preference ranks ahead of it with five diamonds and a
singleton.
Also update `responses.test` comments that point at "the follow-ups" to
this module.

## 7. Work items, in order (Claude hours)

| # | item | est. |
|---|---|---:|
| 1 | Selection S-SOL-BAL, reach check on 200 deals for both sets; arms A and B bid (bba-cli reference for the new set) | 1.0 |
| 2 | `relay-continuations.bid`: 3.1 after FSF / NMF / NMF-GF / XYZ 2D, with `.test` | 1.5 |
| 3 | 3.2: raises of opener's suits after the relay (3m opened), 4M ahead of 3NT in the FSF answer rules, `:264` gate | 1.0 |
| 4 | 3.3: 3NT gates (`slam_possible_nt`), 4NT/6NT after the answer | 1.0 |
| 5 | Reverse: 3y / 4y, over-3nt 6NT gate | 0.75 |
| 6 | Jump preference 1x-1y-1z-3x | 0.25 |
| 7 | `bid test`, `bid check`, desc_lint; fix the tests that move | 0.75 |
| 8 | Measure C (and C2) against A and B on S-SJS, S-SOL-BAL, S-FSF; corpus tripwire; read the worst 20 boards | 1.5 |
| 9 | One round of fixes from item 8 and remeasure | 1.5 |
| 10 | Notes (rulings, sources, tables), PR body, questions | 0.5 |
| | **total** | **9.75** |

Items 2-6 are independent of each other once item 1 has the sets; 3 and 4
can be measured separately (first differing call tells them apart).

## 8. Decisions taken here (not for Rick)

- **Relay-then-natural, not GF jumps.** Every source keeps the jumps
  invitational on a card without two-way checkback; the card has a game-
  forcing relay; the gap is the third call.
- **Fast arrival**, as the pack already plays (slam-entry, 2026-09-30),
  though BWS plays slow arrival: changing it would move every
  game-forcing auction in the pack.
- **No 4m slam try**: 4m is a splinter or Gerber here (and in BWS).
- **Balanced 15+ through the fourth suit**, only where slam is possible
  opposite opener's top; 13-14 keep the direct 3NT the 2026-09-30
  measurement chose.
- **One module for all relays**, so XYZ and two-way NMF cards get the same
  continuations.
- **Gate: `slam_interest`** (measured, used by fast arrival); `worth_try`
  as arm C2.
- Two bugs found on the way, fixed inside this work: the FSF answer rules
  never raise opener's major (1H-1S-2D-3C-3H-3NT), and 6NT on the count
  after a reverse ignores a six-card major.

## 9. Questions for Rick

1. **What may the release carry against pre-#260?** If C beats B but stays
   below A (the jump shift's one-call description cannot be fully bought
   back one round later), is C enough to ship #260, or is there a line
   (say C - A no worse than -0.1/bd with halves agreeing) below which the
   floor drops to Bridge Bum's 15 (the recorded alternative) for the
   release?
2. **Two-way NMF / XYZ on 21GF-DEFAULT?** It is the published way to make
   responder's direct three-level jumps game-forcing slam tries (Dubois,
   Cohen), which would show type a round earlier than this design. It is
   a card change (BBA's 21GF-DEFAULT does not play it), and the self A/B
   against NMF was neutral. This design does not need it; say if you want
   it measured as arm D.
3. **Responder's 2y after a reverse** reads "Weak: 6+" in the pack; most
   2/1 notes play it forcing one round (with Ingberman 2NT the weak
   route). Untouched here; flagging because 3.1 gives 3y a meaning next
   to it.

## Sources

Read 2026-12-13.

- Larry Cohen, "1-level Wrap-up (Part 1)",
  https://larryco.com/bridge-articles/1-level-wrap-up-part-1 : jumps
  invitational, FSF game forcing, natural forcing bid next turn.
- Larry Cohen, "Two-Way New Minor Forcing",
  https://larryco.com/bridge-articles/two-way-new-minor-forcing : 2D the
  game force for game or slam hands.
- The Bridge World, "Bridge World Standard" complete system,
  https://www.bridgeworld.com/pages/readingroom/bws/bwscompletesystem.html :
  section I (responder's rebids, fourth suit, 4m splinter), section II
  (jump one above a force is a splinter), section III (slow arrival).
- ACBL staff, "Fourth-suit Forcing", https://acbl.org/?p=3699 (2018,
  updated 2021): game forcing by most; opener's answers.
- ACBL SAYC booklet, annotated 2006 text,
  https://www.bridgewebs.com/withbill/SAYC%20Annotated.pdf (search result
  summary only; invitational jumps).
- Bridge Bum, "Fourth Suit Forcing", https://www.bridgebum.com/fourth_suit_forcing.php ;
  "XYZ", https://www.bridgebum.com/xyz.php ; "Two-Way New Minor Forcing",
  https://www.bridgebum.com/two_way_new_minor_forcing.php ; "New Minor
  Forcing", https://www.bridgebum.com/new_minor_forcing.php (GF hands jump
  after the answer).
- P. F. Dubois, *Bridge Bidding* (2024), ch. 32 "Advanced Checkback",
  https://pfdubois.github.io/BridgeBidding/AdvancedCB.html : two-way
  checkback, slow-shows after 2D, direct 3M slam try.
- Karen Walker, "Responder's second bid", https://www.kwbridge.com/rebids2.htm
  (raise of opener's second suit invitational; nothing on slam paths).
- Principle of fast arrival: https://en.wikipedia.org/wiki/Principle_of_fast_arrival ;
  Bernard Magee glossary, https://bernardmageebridge.com/glossary/principle-of-fast-arrival/ .
- Pack: `rules/base/responses.notes.md` "Soloway jump shifts" (#260 and its
  measurement); `fourth-suit-forcing.notes.md` (FSF before 3NT, 2026-09-30);
  `xyz.notes.md` (self A/B 2026-10-05); `rules/slam/slam-entry.bid` (fast
  arrival, slam counts). rbb `docs/PRIMITIVES.md` 2.1, 2.4, 5.1-5.4.
- Engine evidence: `rbb call` / `rbb bid rules`, rbb 0.25.0 (rel025),
  rules at 7d3d8cc, 21GF-DEFAULT, 2026-12-13 (the table in section 1).
- Not consulted directly: Root and Pavlicek, *Modern Bridge Conventions*;
  Grant and Rodwell, *Two Over One Game Force*.
