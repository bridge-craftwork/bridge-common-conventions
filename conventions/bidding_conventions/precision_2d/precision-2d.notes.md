# Precision 2♦: notes

## Decisions

- 11-15 HCP; 4-4-1-4 or 4-4-0-5; 4-3-1-5 or 3-4-1-5 when the clubs hold
  fewer than two of the top three honours (Bridge Bum: "too weak for a
  Precision 2♣"; we have no Precision 2♣ yet, so this stands in).
  Written as an opening of its own: it does not depend on the forcing
  1♣, and any card with `Precision 2D` turns it on (Precision.bbsa,
  Precision-14-16.bbsa).
- Responses as Bridge Bum: pass with six diamonds; 2♥/2♠/3♣ sign-offs
  (2♥ with equal majors, opener's 3-4-1-5 is as likely as 4-3-1-5); 2NT
  game-forcing ask with Bridge Bum's answers; 3♦ six diamonds inviting
  3NT (opener accepts with 14-15); 3♥/3♠ preemptive.
- After the answer responder places the contract: a known 4-4 major fit
  (or five opposite three), 3NT with diamonds stopped, else 5♣. Since
  2026-12-22 also after the minimum's answer to the 3D ask (2NT-3C-3D-3H/
  3S/3NT): nothing was written there, and the natural development of
  precision-1c-gf described suits at the four level (KK-vs-2/1 match, boards
  7761 and 5267, 5C for 3NT and 4S). The 2NT asker is the captain (`sets
  captain=me`; Rick 2026-12-22: whoever starts an asking sequence is captain).

## BBA (probes/b2-Precision-openings.toml, 2026-10-05)

- With the Precision card BBA opens 2♦ on 4-4-1-4 and 4-4-0-5 14, as we
  do. With `Precision 2D = 1` set on 21GF-DEFAULT it ignores the key and
  opens 1♣; we honour the field on any card.
- Tripwire (batch-1 baseline): 4 boards in SCS_* now open 2♦ (expected).
  On the Precision card the weak 2♦ is now off (`Weak natural 2D = 0`
  there; before, the default kept it on): five third-seat boards in
  Weak_NT_* that opened a weak 2♦ on a six-card ten-count now pass, where
  BBA opens 3♦. Our three-level preempt wants seven cards (preempts.bid).

## Open questions (decision taken)

- Invitational hands with a major (10-ish and four cards) have no
  natural invite in Bridge Bum's scheme; they sign off at two or use 2NT.
- No defence to interference beyond opener passing.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 5 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## Responder passes the 4-3 correction (2026-12-24)

After 2D-2H-2S (opener's 4-3-1-5 out of a 3-3 fit) responder had no rule and
passed: the pass is right (he signed off) and has a rule now.

## Sources

- Bridge Bum, "Precision 2D", https://www.bridgebum.com/precision_2d.php:
  shapes, range, every response and the 2NT answers.
- Rick, 2026-12-22: the placement after 3C-3D and captaincy by asking;
  Neill, Standard Modern Precision 2nd ed., pp. 83-84 (the answers; the
  placement is ours).
- 2026-12-24: the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`): 15 no-rule passes after 2D-2H-2S.
