# game-force: when the auction forces to game

Rick, 2026-09-30: "we should have a state 'in game force' that 2/1
triggers, or 4th suit forcing, or xyz 2d, etc. there are also some
standard bidding scenarios - i'm not sure there is 100% agreement, but
like a 3rd bid by responder at the 3 level or higher is usually
considered a GF. Also 1x - 1y - 2NT, anything but pass is usually a GF.
There is a convention where 3C there is to stop in part score (Wolff?)."

The state is `we.forcing = game` (it existed). What was missing is what
creates it:

| trigger | where | status |
|---|---|---|
| a call whose meaning forces (2/1 on a 2/1 card, strong jump shift, reverse ...) | the rule's `sets forcing=game` | 2/1 built 2026-09-30 (responses.notes.md) |
| fourth suit forcing, game-forcing variant | fourth-suit-forcing.bid, the card's `fourth_suit_forcing.game_force` | built 2026-09-30 |
| XYZ 2D | a new module | not built |
| responder's third bid at the three level, below game (3C-3S), uncontested | `force game` here | built |
| after 1x-1y-2NT, anything but pass (Wolff's 3C excepted) | `force game` here | built |

`force game` (engine 0.4.0, LANGUAGE.md §3) is a declaration, not a rule:
it applies whichever rule made or explains the call, because these forces
belong to the shape of the auction.

## Measured (2026-09-30)

Random deals (20,000 Pavlicek, 21GF both sides) +23, corpus +7 IMPs vs
BBA, double-dummy par as the yardstick; no new "no rule" or broken-force
boards. Small because few auctions reach these shapes without a rule that
already forces; the declarations matter for the rules written against
`we.forcing = game` (control bids, the keycard ask, fast arrival).

## Open

- "Usually considered a GF": exceptions some partnerships make
  (responder's third-bid preference to opener's minor at the three
  level) are not carved out; say if they should be.

## Forces from the shape, and game when nothing else applies (2026-11-27)

Ruling: Rick, 2026-11-27 (after Thorvald's mail of 2026-11-25 on Brill daily 2026-11-24 MP-strong b6): "after a 1M-1N-2N, any bid should be GF. so we shouldn't stop in a GF sequence. We could add a rule not to pass after partner's unknown bid, but this could generate an auction to 7NT if both sides take that view."

- `force game after 1M (P) 1N (P) 2N (P) when !call = P`: the existing
  declaration's `1y` is a suit, so the forcing 1NT was left out. A
  declaration holds for a call no rule reads (checked: Brill's
  artificial 3H shows `[GF]` in `explain-auction`), so the force does
  not depend on understanding the call.
- The game catch-all (`when we.gf, !game_reached, !they.bid`, priority
  -70 to -77, below every other rule): with the force on and no rule left, the engine used to
  pass anyway (docs/CONTRACT.md, "No rule"). Now: a known fit's game,
  else 3NT, else game in my own five-card suit, a four-card major, then
  any game. Each is game, so it ends the force: this is the bounded form
  of "don't pass partner's unknown call" that Rick's 7NT worry asks
  for. Brill 2026-11-24 MP-strong b5 (2C P 2D P 3C P 4C P, passed with
  25 HCP) now bids 5C.
- Round forces are not caught: a round-forcing call no rule answers
  still passes. None of the nine Brill boards needed it.

## Game values and nothing else to say: place the game (2026-12-17)

Ruling, Rick, 2026-12-17 (paraphrased): a hand with clear game values
should not pass below game for want of a rule; the position can be
reached from many paths and the logic should be the same from all of
them, so one generic rule rather than a structure for each sequence.
Raised by a Brill daily (Brill-GIB-BBO, dealer N): 1C P 1S P 2C P 2H P
3C P, South KQJ952.AKT5.A.96 passed with "No rule applies". Rick's
addition the same day, on the full deal (North 4.QJ2.J73.AKJ874): the
best spot is the 7-card heart fit; South patterns out with 3H, and
North, with no diamond stopper, chooses 4H.

The 11-27 boundary holds: partner's unread call is not forcing and is
not answered (two such hands once ran to 7NT). This rule reads only
partner's natural, read calls; it is not a "never pass an unknown call"
rule.

### Design

One context in game-force.bid, beside the game-force fallback, in two
halves:

- **(a) Pattern out.** The strain is open (no strain agreed; no 8-card
  major fit known, `we.fit(M).min <= 7`), `we.game(N) is bid`, no game
  force yet, and I have bid two suits (`me.named`, public) with ten
  cards or more between them: the shorter again (at 5-5 the cheaper),
  below game (`under_game`), `sets forcing=game`. One rule per pair of
  suits, so the reading is exact: 4+ in the suit bid again, 5+ in the
  other and at least as many. It does not jump to game itself: partner
  places.
- **(b) Place.** In a game force, or with `we.game(x) is bid`: a known
  8-card major fit (4M); my own six-card major (seven opposite anything
  but a shown void); 3NT with every suit we have not bid stopped
  (`stop`; Rick 2026-10-16: notrump after they show a suit needs a
  stopper); without a stopper, the best 7-card major fit; a minor game
  in an 8-card fit, only without a force (below).

**Which 7-card fit.** The longer *known* fit, `we.fit(x).min`, spades on
a tie. On the Brill board North holds QJ2 opposite four hearts known
(3H shows 4+) and one spade opposite five known (3H may be 5-5): hearts
7, spades 6, so 4H, as Rick chose. With two spades and two hearts it is
4S (7 against 6). No new primitive was needed: "a 7-card fit counts when
the unbid suit is unstopped" is `!gp_stopped` with `we.fit(x).min >= 7`.

**Bounds.** No strain agreed (`we.trump is none`: an agreed suit has its
own raises and base.bid's game in it, and in an agreed minor a 3NT of
ours was read as a convention's "declines the slam try");
`!game_reached`; partner's last call a bid, natural
(`!partner.last_artificial`) and read (`!partner.unread`); no pending
question of partner's (`!asked`: an ask, an invitation or a sign-off has
its own answers); not after partner answered my invitation (`answered
invite`: he declined it, or the invitation's rules place it); RHO
passed (a call over their bid is the competitive judgment's).

**Captain.** A hand whose partner is the captain (`we.captain is
partner`: I limited first) places only when partner's last call forced
me (`we.forcing` round or game). The gate is OR-ed with `gp_reader`, as
slam-entry.bid's gates are (2026-12-15), so it restricts what we choose,
never how partner reads the call. After partner's sign-off, `!asked`
holds the rule off too.

**Priority.** -33 (pattern out) to -37: below every convention's
follow-ups (Rick 2026-12-14), above base.bid's game-force fallback (-38
to -41) and this file's (-70 to -77). So in a game force with partner's
natural call and no agreed strain, this placement, with its stopper
check, now decides; base.bid's fallback keeps the unread, contested and
agreed-strain cases, and its 3NT where we have no stopper and no 7-card
major fit (the 5m it would otherwise lose to; below).

**Choices made without Rick (answered 2026-12-17, below).**
- Direct game, not a forcing 3M, with a one-suited six-card major: a
  forcing 3M would need opener's answers, and none exist off the
  structured sequences.
- The minor game only without a force. In a game force without a
  stopper, 3NT beat 5m on the corpus (first run: 3NT -> 5m on 24 boards,
  -25 IMPs to the bidding side), so base.bid's 3NT stays there.
- A 6-4 hand bids the four-card suit again (Rick's 3H), not the six.

**Rulings, Rick 2026-12-17** (on the six questions of PR #354, paraphrased):
1. 3H covering 6-4 or 5-5, so partner reads 5+ and 4+ only: fine, for a
   6-4 hand that rebids the four-card suit.
2. After a 2C opening, this rule's 7-card 4S read as strong-openings'
   three-card support (partner may drive to slam): keep it; it gained
   (8 corpus boards, net +21).
3. The minor game only without a force (3NT without the stopper beats 5m
   in a game force): accepted.
4. No need to bar the rule from convention auctions; ranking below their
   own follow-ups is enough.
5. 7-card heart fits (-25 IMPs on 18 corpus boards, against +69 on 36 for
   spades): watch, no action now.
6. Contested auctions (the rule is off when RHO bid): to be covered later,
   as a follow-up task.

### Measured (2026-12-17, rbb v0.27.0 at main, rules at bottom-review)

Before/after with one binary (`--rules-at origin/bottom-review` against
the branch). The verdict is the bidding side's p-weighted contract
errors (`errors_diff.py`, p default); halves are even/odd boards.

| set | boards | changed | VERDICT | halves | p = 1 | distance from par |
|---|---|---|---|---|---|---|
| corpus, `--limit 50`, all scenarios | 17,205 | 92 | +130.1 IMPs (+1.46/bd) | +95.9 / +34.2 | +107 | +162 |
| random, 21GF-DEFAULT vs 21GF-GIB (first 20k of the 100k) | 20,000 | 92 | +167.5 (+1.82/bd) | +70.9 / +96.7 | +152 | +153 |
| random, Brill-GIB-BBO both sides (same deals) | 20,000 | 98 | +190.8 (+1.95/bd) | +86.1 / +104.7 | +177 | +170 |

The rule fires rarely (about one board in 200), so the targeted set is
every deal of the 20k on which it fired, not 2,000.

**The class** ("No rule applies" passes below game with partner's bid
holding the contract, RHO passed, the caller 13+ HCP): corpus 43 -> 31
positions, random 21GF 21 -> 7, random Brill-GIB-BBO 21 -> 8. What is
left is mostly contested (their overcall, our 2NT, Lebensohl-like
relays: `1N 2S 2N P 3C P 3H P`), or after an unread call.

**By rule** (corpus, the bidding side's errors at p = 1): a 7-card
spade fit +69 on 36 boards, a 7-card heart fit -25 on 18, six spades
+51 on 11, the rest small. A first version also bid 5m in a game force
without a stopper; 3NT beat it there (-25 on 24 boards), so the minor
game is now for unforced hands only.

**Identity.** On the corpus, every board whose auction did not change
has the same knowledge and problems (17,113 boards). Every changed board
changes at a call of this rule, or later at a call that reads it.

**Reading** (the foreign-partner check, 2026-12-15). `explain-auction
--json` on 424 BBA auctions (300 drawn at random, 124 from the changed
boards), with and without `--deal`: 383 identical, 41 differ, all at
calls this rule now reads. 27 were read by base.bid's game-force
fallback before (the same game, another explanation); 11 were unread
and are now read as a game placement; 3 changed only in the denial text
of a lower rule. A first version read the pattern-out on calls where
it could not apply (a DONT 3H, a 3S after Michaels), which widened what
was known; the bids are now public
conditions, one rule per pair of suits, and those readings are gone.

**read_as.** Calls read as a higher rule than chose them: corpus 6,198
-> 6,290, random 8,622 -> 8,724. Most are this rule's own 7-card fit
read as its 8-card fit (the same game). The rest are a game that a
convention reads otherwise: after 2C, a 7-card 4S read as
strong-openings.bid's "support, three or more spades" (partner then
drove to slam on 8 corpus boards, +21 there), and 3NT read as soloway's
balanced type.

**Priority sweep** (`conv_priority_sweep.py --check` against the
baseline): passes, no new priority offender. The rule shows up as a
leak, a fallback below a convention's own calls in its auctions (after
a transfer is completed, after fourth suit forcing), and it never
outranks those calls.

## Stoppers: their suits only (Rick 2026-12-20)

`gp_stopped` asked every suit we had not bid to be stopped, so with
partner's 2NT in 1H 2D P 2NT P and clubs held without a stopper, the 3NT
placement failed (Brill daily board 2). Rick's ruling: where the
opponents have bid a suit, the first notrump bidder on our side promises
a stopper in that suit (their suits only), partner's notrump covers
them (raising 2NT, like 1NT-3NT, needs none), and suits nobody has bid
never need one. Done in `gp_stopped` for contested auctions
(`gp_contested`). **Open question for Rick:** the 2026-12-17 tests in
game-force.test (uncontested; 4H/4S/5C chosen over 3NT with an unbid
suit unstopped) read the other way, and so does Stayman's quantitative
4NT; read literally, "suits nobody bid need none" would flip them to
3NT. They are left as they were (uncontested auctions keep the old
condition) until he rules.

## Sources

- Rick's rulings, 2026-09-30 (quoted above).
- Responder's third bid at the three level and the 2NT-rebid game force:
  standard practice, not yet cited.
- Rick's ruling of 2026-11-27 quoted above; Thorvald Aagaard's mail
  "Bidding misunderstanding" (2026-11-25); the round-3 "No rule applies"
  list in rusty-bidding-bot docs/reviews/2026-11-27-brill-gaps.md, (d).
- Rick's ruling of 2026-12-17 (paraphrased above) and his reading of the
  Brill daily board; the 11-27 ruling for the boundary; Rick 2026-10-16
  for the stopper; Rick 2026-12-14 for the convention priority; the
  captaincy rulings (2026-11-25, 2026-12-14). The placement order (a
  major fit, notrump with the suits stopped, a 7-card major fit without
  a stopper, a minor game) and the pattern-out with a 6-4 or 5-5:
  standard practice, not yet cited.
- Stoppers in their suits only (2026-12-20): Rick 2026-12-20 ruling.
