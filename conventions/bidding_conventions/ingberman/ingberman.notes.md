# ingberman (`ingberman.bid`): notes

Ingberman 2NT (`other_conventions.ingberman_2nt.play`): after opener's
reverse (1x-1y-2z, 17+, forcing one round), responder's 2NT is weak
(up to 8 total points) and asks for 3♣. Cases: `ingberman.test`. No PBS
scenario, and no stock card switches it on.

## Structure

- A reverse is recognised as the two-level new suit that leaves the
  auction forcing one round (`we.forcing = round`): jump shifts force to
  game, lower new suits do not force.
- After 2NT-3♣ responder passes with clubs (opener's first suit, or five
  of them), signs off in three of opener's first suit, bids three of the
  reverse suit with four (invitational: opener passes a minimum reverse),
  or three of his own six-card suit.
- 2y (his own suit): five or more, forcing one round; opener raises with
  three, shows six of his first suit or five of the reverse suit, 3NT
  with 19+, else 2NT, which responder passes with 8 or less.
- 3x, 3z, 3y and 3NT: natural and game forcing, 9+.
- Off over interference, except that it is on after a takeout double of
  opener's one-level opening that responder then bid over (`1x (X) 1y (P)
  2z (P)`; Rick, 2026-12-22: Brill's 2NT there is the same relay). A
  call by them over the response or the reverse (an overcall, a double of
  the reverse) still turns it off.

## Questions for Rick

- The weak threshold: Todd's "5 to 7-" points. We use up to 8 total
  points (opener's 17 plus 8 is game). Decision taken: 8.
- Opener always bids 3♣ over 2NT, even with a game-forcing reverse
  (19+); some play that opener may then bid on. Decision: always 3♣;
  responder's invitational 3z lets a strong opener bid game.

## Brill plays it (Rick, 2026-12-22)

Brill's `/explain` for 2NT after a reverse: artificial, any weak hand,
at most 7 HCP, opener's 3C natural clubs or the relay accepted (not a
stopper ask). The two Brill cards (`Brill`, `Brill-GIB-BBO`) now set
`other_conventions.ingberman_2nt.play`, so South of the Brill daily
2026-12-21 (IMP strongest hand, board 2: P P 1D X 1S P 2H P 2NT) reads
partner as a weak relay (at most 8 total points) and no longer sees a game
in the spade fit (`game-force.bid` 4S, which read the old "No fit, 2-10"
forced minimum); his own 3-card spade support signs off in 3S, Brill's
call. A table of what Brill's opener does over the relay with a fit is
not on disk; the bypass is `tuning rebids.ingberman.opener_fit_bypass`
(Brill true, everyone else false: the book's opener always bids 3C).
Brill's "max 7 HCP" is the weak limit: `tuning/brill.toml` sets
`rebids.ingberman.later.band_9.total_points_min = 8` (weak up to 7 total
points, game forcing from 8: 17+ opposite 8 is game), the book's 9 stays
elsewhere.

Targeted paired test (rbb 0.32.0; both pairs `Brill-GIB-BBO` with the
brill tuning profile, main against this branch with the field on;
2,000 Pavlicek boards chosen with `rbb select` where South opens and
has a reverse shape, North 0-9 HCP with a four-card major; dealer South,
IMPs, every vulnerability, halves alternate independent of it): 198 boards
changed, the actor's contract errors (p default) **-89.1 IMPs, halves
-77.4 / -11.6 (agree)**; at the book's 8-point weak limit -115.0 (-97.4 /
-17.6). The whole convention loses against the natural forced 2NT in
Rusty-against-Rusty play (the weak 2NT then 3C then a sign-off misses
games opposite 17-21: first differing call `2NT -> 3C` -74 on 33 boards),
which the field's Brill partners do not have to answer for. Kept for the
Brill cards because partner's (and the opponents') 2NT must be read as
Brill means it and our own hand must bid what partner reads; not changed
for the other cards (no card but Brill's plays it). The open question for
Rick: the weak hands that now relay and then sign off could instead
bid 3NT or 3z more often, and the relay-accepting 3C of a big opener may
bid on; Brill's own table for it is not on disk.

On the default card (no Ingberman) 2NT stays the natural forced
minimum, read 2-10, and the 4S rule can still fire there: with 17+
opposite up to 10 points and a 7-card fit that is a game try the rule
takes (not changed).

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only ingberman`.
IMPs by the errors yardstick, positive when the convention makes fewer;
"actor" is the side that made the first differing call. There is a
scenario after all: Reverse_By_Opener and Reverse_After_Two_Over_One:
301 boards changed; actor contract +116, double-dummy +138, halves
+30/+86 (z +1.5): leans gain.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 4 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Sources

- **Robert S. Todd, "Lebensohl over Reverses", Adventures in Bridge #417**
  (https://www.advinbridge.com/this-week-in-bridge/417): 2NT relay with a
  bad hand, sign-offs after 3♣, everything above 2NT game forcing, the
  two-level rebid of responder's suit forcing one round.
- **"25 More Bridge Conventions You Should Know"**, chapter 11 (cited by
  convention-card `spec/conventions/bidding_conventions/ingberman.toml`);
  not consulted directly.
- Rick's ruling 2026-12-22 (approval of the fixes from the Brill dailies of
  2026-12-21): the Brill cards play it; 2NT after a reverse and a takeout
  double is read the same. Brill `/explain` of the 2NT on the IMP strongest
  hand board 2 (artificial, any weak hand, at most 7 HCP; 3C natural or the
  relay accepted), the daily's own auction P P 1D X 1S P 2H P 2NT P; measured
  as above.
