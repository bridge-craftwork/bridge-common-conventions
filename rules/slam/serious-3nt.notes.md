# serious-3nt (`serious-3nt.bid`): notes

Non-serious 3NT (2026-10-05). Gated on `slam.non_serious_3nt.play` and
on control bids (`slam.cue_bids.play`): without control bids there is
nothing for the 3NT to ask for. No `.bbsa` key; scenario `Serious`
(21GF cards) is the one that teaches it.

## What the rules do

- **Where:** a game force, hearts or spades agreed, partner's last call
  three of the major, neither of us shown balanced (`our_notrump`). The
  first hand to speak after the 3M:
  - **3NT, non-serious:** within two points of the slam values that
    make a control bid serious (`ns_count`: 28 for the long-trump hand,
    29 short, 30 equal, on partner's floor), short of the values
    themselves. Shown, so partner counts on it.
  - **A control bid:** serious, control-bids.bid's own (slam values and
    a side suit uncontrolled). With every suit controlled, the keycard
    ask as before.
  - **4M:** no interest.
- **Partner over 3NT:** with extras on the raised floor
  (`slam_interest`, 31/29), the cheapest control below game, which
  opens control-bids.bid's dialogue; with slam values and every side
  suit controlled, the keycard ask (RKCB cards); else four of the major.

## Deviations, open questions

- **Thresholds:** our slam values are lower than the source's (it puts
  the non-serious 3NT about 14-15 opposite a 2/1 and the serious control
  bid 16+); with Rick's 33-point count, 14 HCP with controls is already
  serious after 1♠-2♣-2♠-3♠, and the 3NT lands on 13-14. Decision taken:
  keep the engine's slam values and put 3NT just below them.
  **Question for Rick:** OK, or should serious move up to the source's
  16+?
- **Hearts:** some play 3♠ as the non-serious bid when hearts are
  trumps and 3NT as a spade control (the source mentions it). We use
  3NT in both majors; 3♠ stays a control bid.
- Only the non-serious version: the card has no field for "serious
  3NT" (the reverse meaning).
- The Jacoby 2NT auctions (1M-2NT-3M) qualify too; there our 3M shows
  extras, so responder is usually serious.

## Corpus (Serious, --limit 50, 21GF cards, `--set slam.non_serious_3nt.play=true`)

BBA's 3NT there is "surplus" (its alert): a **serious** 3NT, the
reverse of ours. So where BBA bids 3NT we usually control-bid (6
boards: BBA style, not a bug), and our 3NT came up twice. Two boards
changed contract: after 3NT, a control bid and partner's first-round
control past game (5♣), the dialogue stalled in 5♠ with every suit
covered (boards 17, 47). Fixed in rkcb-1430.bid: with every suit
covered and the values, once partner's control bid has passed 4NT, bid
the slam. That fix also changed 7 boards elsewhere in the tripwire (the
same stall without the 3NT): six slams that make, one 6♠ one down
(SCS16_Major_Open_2-Suit_Resp 10).

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only
non-serious-3nt`. IMPs by the errors yardstick, positive when the
convention makes fewer; "actor" is the side that made the first
differing call. Serious: 52 boards changed; actor contract +4,
double-dummy +14, halves +51/-47 (z +0.1): neutral.

## Thresholds by double dummy (rebalance step 4, 2026-12-03)

The five Lawrence-style cases that failed since the bottom review
(serious-3nt.test, the five-card 2S block) were decided by simulation,
not by moving the rules. Responder's 3S after 1S-2C-2S is slam-entry's
"Agrees: slam interest", 13+ HCP and 16+ support points; with that
hand drawn at random (2-3 spades, 4+ clubs) opposite each test hand,
200 deals each, `rbb dd`, the share of deals where 6S makes:

| Opener (five spades) | 6S makes | slam vs game, IMPs | call |
|---|---|---|---|
| AJ874.K5.Q83.Q92 (12) | 21% | -5.0 | 3NT (mild; partner decides) |
| AJ874.K5.K83.K92 (13) | 51% | +0.5 | 4NT (every suit controlled) |
| AKJ74.K5.Q83.Q92 (14) | 56% | +1.5 | 4H (serious) |
| AKJ74.K5.Q83.K92 (15) | 71% | +4.8 | 4C (serious) |

Six spades (the default style): QJ8742.Q5.Q83.Q9 4%, AJ8742.K5.83.Q92
25%, AJ8742.K5.K83.92 35%, AJ8742.K5.Q83.K9 50%; the existing
expectations (4S, 3NT, 3NT, 4C) stand.

Responder over the 3NT, which on these rules is 11-12 with five
spades: K52.Q74.A2.AK874 38% (-2.2), K52.A74.A2.KQ874 45% (-1.0),
K52.Q74.A2.KJ874 5%. So game, not the control bids the old
expectations had (they assumed a 13-14 3NT: then 71-72%, +4.9). The
engine already bid this way; the tests now say so. Tool:
`bcc-worktrees/rebal-slam-runs/tools/sim.py`.

## Sources

- **The convention:** Robert S. Todd, "Slam Bidding: Non-Serious 3NT",
  Adventures in Bridge #539
  (https://www.advinbridge.com/this-week-in-bridge/539): when it applies
  (a bid and supported major at the three level in a game force, an
  8+ card fit, neither hand balanced), what 3NT, control bids, 4M and
  4NT show, and partner's continuations. Convention-card
  `spec/conventions/bidding_conventions/serious_3nt.toml`.
- **Where we differ:** the point ranges, as above.
- DD simulation, rebalance step 4 (2026-12-03): the table above.
