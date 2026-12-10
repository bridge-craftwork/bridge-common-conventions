# lebensohl (`lebensohl.bid`): notes

Lebensohl after a natural 2♦/2♥/2♠ overcall of our 1NT, on with
`notrump.lebensohl.play` (BBA "Lebensohl after 1NT": on
for every 21GF card, off on Basic-Bridge). Cases: `lebensohl.test`.

## What is played (2026-10-05)

Larry Cohen's "slow shows" Lebensohl, which is also how the PBS
`Lebensohl` scenario describes it:

| responder | meaning |
|---|---|
| 2♥/2♠ | natural, to play (nt-interference.bid, unchanged) |
| 2NT | relay to 3♣: weak with a long suit below theirs, invitational with a five-card major above theirs, or game with a stopper (3NT or Stayman next) |
| 2NT–3♣–P / lower suit | to play |
| 2NT–3♣–higher major | invitational, five cards; opener 4M with three and 16-17, 3NT with two and 16-17 |
| 2NT–3♣–their suit | Stayman with a stopper, forcing to game |
| 2NT–3♣–3NT | game with a stopper |
| direct 3-level new suit | natural, forcing to game (the jumps to 3♥/3♠ too) |
| direct cue-bid | Stayman without a stopper, forcing to game |
| direct 3NT | game without a stopper |
| X | unchanged: the negative double of nt-interference.bid |

Opener answers Stayman with the unbid four-card major, else 3NT (after
the fast cue only with their suit stopped), else four of his longer
minor; responder then bids five of it.

Only a natural overcall (`rho.y>=4`, not both majors) gets the full
structure; both majors get the shorter one below (2026-11-28). Their
2♣ and their double keep the calls in nt-interference.bid.

Without the switch the natural structure stays (2NT invitational, 3NT
any game): it was fitted to BBA on Basic-Bridge.

## Over both majors (2026-11-28)

Rick (2026-11-28): Lebensohl after interference over our 1NT on the
Brill and 21GF-GIB cards, a setting elsewhere. Both cards already play
it over a natural overcall; the hole the call grid found
(docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, "Our 1NT and
their 2♣ / 2♦") was their two-suiter in the majors (Cappelletti 2♦, DONT
2♥), where only the values double, the forcing 3♣/3♦ and 3NT with both
majors stopped existed (nt-interference.bid). It is under the same
switch, `over_1nt_interference`: no new card field, since a new one needs
a place in convention-card's card model and the 21GF-GIB card is a .bbsa
("Lebensohl after 1NT = 1").

| responder | meaning |
|---|---|
| X | values, 8+ (unchanged) |
| 2NT | relay to 3♣: weak, six or more of a minor; pass or 3♦ to play |
| 3♣/3♦ | natural, forcing to game (unchanged) |
| 3♥ | game values, a heart stopper, no spade stopper and two or fewer spades |
| 3♠ | the same with spades stopped, hearts not |
| 3NT | game, both majors stopped (unchanged) |

Opener after the cue: 3NT with the other major stopped, else four of
his longer minor; responder raises to five with three cards. With three
or more cards in the unstopped major the double stays: partner may
double the major they run to.

Deviations from Brill's `Lebensohl1N` (its /explain, cached):
- Brill's 2NT is clubs only (6+, 5-8 HCP); ours either minor, 4-9 points.
- Brill's cues are 9+ HCP with any shape; ours 10+ HCP (as the rest of
  this module), two or fewer in the unstopped major, no six-card minor.
- Brill reads 2♥/2♠ as game without a stopper (inferred, no rule set);
  we leave them undefined.

Over their 2♣ and their double the systems-on calls apply; Brill's
Minor Stayman 2♠, minor transfers and 3-level splinters there are Brill
card conventions, for the Brill-card round.

## Deviations

- **The negative double and Stayman.** With game values and four of an
  unbid major we cue-bid (fast or slow) instead of doubling: the cue is
  given priority over the negative double. BBA doubles with these hands
  (1N 2♠ X then 3♥/4♥, 14+ boards in the Lebensohl scenario) and uses its
  direct cue for "game values, no stopper" without a major. We follow
  the cited source; a question for Rick.
- **Invitational balanced hands** have no call (2NT is the relay): they
  double with a four-card major, else pass. Cohen: the price of Lebensohl.

## Scenario check (2026-10-05, `compare Lebensohl Lebensohl2 --limit 100`)

At the calls after `1N 2x` agreement went 90 → 79 of 164: the loss is
the double/cue difference above (BBA X, ours 3♠/2NT) and BBA's 2♠
then 3♠ with an invitational five-card spade suit where we relay. The
rest of the divergences are in the Cappelletti 2♦ branch (both majors),
which is not Lebensohl.

## The to-play floor on the balance of power: measured, not adopted (2026-12-10)

After 1NT (2x), the weak hand's to-play calls through the 2NT relay
start at 4 HCP (`hcp>=4`). With the balance of power in the engine
(rbb #127: `power is ours | theirs | even`, our likely combined HCP
against 21, `valuation.power_majority`), the floor was tried as `power
is ours | power is even` (competes unless the balance is theirs; on a
15-17 notrump that is about 3 HCP, and on a 12-14 notrump it would rise
on its own). Four sites (the three 2NT relays over 1NT (2y) and the one
over their two-suiter). Measured on the 100,000 random deals, the
acting side's contract errors, p-weighted (halves even / odd):

- offset 1: -3.8 IMPs on 26 boards (-2.7 / -1.1, agree); taken as
  doubled -31 (-24 / -7). The new relays were 1N 2S: P -> 2N (13
  boards, -6; -72 at p = 1), 1N 2D (5, -4), 1N 2H (8, +6).
- offset 2: +22.7 IMPs on 10 boards (+7.8 / +14.9, agree); taken as
  doubled +13 (+0 / +13).

The two sets disagree, so it is not adopted (the adoption rule needs
both); BEN was not run. The floor stays `hcp>=4`. The 3-HCP relay over
their 2S is the loss: a three-level contract on 3 HCP opposite 15-17
is often doubled.

## Open questions

- Should the negative double take game-forcing hands with a four-card
  major (BBA), leaving the cue-bid for "no stopper"? Decided: no, the
  source's Stayman cue.
- `Lebensohl after 1m` (a .bbsa key with no field) is not mapped and
  not guessed at.
- Over their 2♣ with `vs_2c` off, Lebensohl is not applied: their 2♣
  keeps the natural structure.

## Sources

- Rick, 2026-11-28: Lebensohl on the Brill and 21GF-GIB cards (the call-grid fill-in).
- Brill's `/explain` (Thorvald's public service), rule set `Lebensohl1N` over Cappelletti 2♦: the two-suiter structure above, with the deviations listed.

- Larry Cohen, "Lebensohl", https://www.larryco.com/bridge-articles/lebensohl
  (slow shows, fast denies; the structure above).
- PBS `btn/Lebensohl.btn` chat text (same structure).
- Robert S. Todd, "Responding to 1NT in Competition - Lebensohl",
  https://www.advinbridge.com/this-week-in-bridge/545 (cited in
  convention-card `competitive_bidding/lebensohl`; not re-read here).
