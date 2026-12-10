# wolff: Wolff sign-off after opener's 2NT rebid

Card field `other_conventions.wolff_signoff.play` (new, 2026-09-30; no
`.bbsa` key: BBA does not play it, so the corpus never turns it on).
After 1x-1y-2NT (18-19) responder's 3C asks opener to bid 3D; responder
passes with six diamonds or bids three of his major to play. Every other
call but pass forces to game (game-force.bid).

Built for weak hands only (0-6 points and a six-card diamond suit or
responder's major). The other use of 3C in the full convention (a slam or
game try through the relay, and 3D/3H/3S follow-ups showing shape) is not
built.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 1 cut under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Sources

- Rick, 2026-09-30 ("There is a convention where 3C there is to stop in
  part score (Wolff?)").
- The Wolff sign-off (Bobby Wolff): standard practice, not yet cited; the
  weak-only subset built here is ours.
