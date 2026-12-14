# Strong openings (`strong-openings.bid`): notes

2♣, 2NT and 3NT, and what follows them. Cases: `strong-openings.test`.

## Guidance (Rick, 2026-09-23)

**Balanced hands go up a ladder, and every rung is a place to stop:**

| | | | |
|---|---|---|---|
| 2NT | 20-21 | 2♣ then 3NT | 24 |
| 2♣ then 2NT | 22-23 | 3NT | 25-27 |
| | | 2♣ then 4NT | 28+ |

So the 22+ HCP branch of 2♣ steps around the two notrump openings: a
balanced 25-27 opens 3NT, not 2♣. (Until 2026-12-05 the 3NT opening
was 26-27 and 2♣ then 3NT 24-25; Rick then ruled the 3NT opening 25-27,
as the stock cards say: "Phase A" below.)

**Unbalanced hands** open 2♣ on 23 total points (HCP plus one for each
card beyond four), or on playing strength — within one trick of game,
which is nine tricks with a major and ten with a minor, since game there
is eleven. Playing tricks are counted as 13 − losers.

**Responder**: 2♦ waits. A suit is a positive, 8+ with a real suit — five
cards with two of the top three honours, or six with three of the top
five. 2NT is the balanced positive. After opener describes, the cheapest
minor is the **second negative**: a bust, less than a jack and a queen.

French 2♦ (`two_level.french_2d.play`, openings/french-2d.bid) caps
every 2♣ opening at 23 and takes the 3NT opening's 26-27 as well.

Card fields: `two_level.two_clubs.2d_response` (waiting/negative/steps),
`parrish_bust` for the treatment where 2♥ shows the bust and 2♦ is game
forcing, `notrump.two_nt.range_min/max`, `notrump.three_nt.range_min/max`.

## Evidence, and one open question

BBA opened 2♣ eighteen times across the Basic_* scenarios, on 17-21 HCP
with big shape — `2.AQJ872.AKQJ83.`, `A2.AQJT7542.A.A3`,
`KQT43.AKQ32..AKT`. Its stated meaning is "19 to 37 total points". Every
one of the eighteen has a six-card suit or 5-5.

Rick's rule reads as two **alternative** triggers: 23 total points **or**
within a trick of game. Implemented that way it opens 2♣ on 17 of BBA's
18, but also on 14 of the 67 strong one-level hands BBA opens at the one
level, and it measures worse — the false positives cost more than the
true ones gain:

| unbalanced trigger | calls | auctions | contracts | IMPs vs par |
|---|---|---|---|---|
| playing strength alone | 84.2% | 39.3% | 50.3% | -8,542 |
| and 20 total points | 84.4% | 40.2% | 51.6% | -8,225 |
| and 21 | 84.7% | 40.9% | 52.7% | -7,821 |
| and 22 | 84.7% | 41.1% | 53.2% | -7,636 |
| **and 23** | **85.1%** | **41.3%** | **53.5%** | **-7,574** |

So the rules currently require **both**: 23 total points *and* within a
trick of game. **This is a question for Rick** — his wording says either
one is enough, and the measurement says both. The cost of following his
wording is about 1,000 IMPs over 11,656 boards.

A suit-quality guard came out of the same measurement: the long suit
needs two of the top three honours, or the losing-trick count flatters a
hand like `Q98765.AQ7.AK6.A` (four losers, a suit not worth bidding
twice). BBA opens that 1♠ and so do we.

## Accepted differences from BBA

- BBA opens 2♣ on hands of 20-22 total points that we open at the one
  level (8 of its 18): `AKQ654.AK9.J5.K5` (22), `2.AQJ872.AKQJ83.` (21).
- BBA opens 1♥/1♠ on some hands within a trick of game that we open 2♣.
- After 2C P 2M P 2NT P: BBA jumps to 4M with some weak seven-card
  suits, bids 4NT rather than a four-card minor with 8-9, and shows
  hearts before rebidding six spades; opener cues a control where BBA
  asks at once (see "After a positive and opener's 2NT" below).

## Gaps and open questions

- **The 2♥ bust treatment** (`parrish_bust`, written 2026-10-05): 2♥
  shows 0-2 HCP and lifts the game force (`sets forcing=none`); 2♦ then
  waits with 3+ and the second negatives are off. Opener rebids
  naturally: 2♠ forcing one round (responder 3♠ with three, else 2NT),
  2NT 22-23 and three-level suits passable, 3♥ for hearts, 3NT 24-25.
  The positive-response blocks skip 2♥ on that card. Kokish's relay
  (2♣–2♦–2♥) is unaffected: it follows the waiting 2♦. Bust_Over_Strong_2C
  with the field set: 5 boards, the divergence is our 2♥ where BBA (not
  playing it) waits. Sources: Larry Cohen, "Two Club Opening"
  (larryco.com: 2♥ as the immediate double negative); opener's rebids
  are standard practice, not yet cited.
- `two_clubs.2d_response = steps` is not modelled.
- Opener's second call after the second negative.
- Slam bidding after a positive: covered for opener's raise (responder
  4M, opener asks), for 2C P 2M P 2NT P (below) and for the balanced
  positive; not for a minor second suit (opener bids 3NT over 3C/3D, and
  4NT in the minor is not tried), nor for the grand: after 2C P 3D P 3S
  P BBA reaches 7S with all the keycards where we stop in 6S
  (To_Finesse_Or_Not_To_Finesse 1, 15, 38, 89), because `grand_try`
  counts responder at his 8 HCP floor and there is no king ask.

## Raising opener's major after a positive (2026-09-25)

To_Finesse_Or_Not_To_Finesse was the corpus's worst covered scenario by
par (-2,292 over 500 boards). After 2C-2NT-3S (or 3m-3M), responder
held three trumps and 8-11 and bid 3NT: there was no raise. BBA drives
to slam. Responder now raises to 4M with three or more, agreeing the
suit; opener with the values asks with 4NT.
- Distance from par: +774.
- To the bidding side: +1,556 (165 boards).

BBA's lighter positive responses (any five-card suit with 7+ total
points; 2NT with balanced 7+) are left alone: Rick's guidance (8+ and a
real suit) stands.
- Opening 1M rather than 2NT with 20-21 and a five-card major, as BBA
  sometimes does: -1,717 by distance, -3,432 to the bidding side (626
  boards). Rick's ladder (2NT with 20-21 balanced) stands.

## After a positive and opener's 2NT; the balanced positive (2026-09-28)

NT_Ladder 426 (Rick: "we should be in 6S here like BBA"): 2C P 2S P
2NT P with `AK9876.J4.T9653.` opposite `J4.AKT.AKQ2.AJ75`. BBA:
3S, 4NT, 5H, 6S. We bid 3NT: there were no rules for responder here,
and the notrump-ladder catch-all (responder-rebids.bid) took over.

Opener's 2NT after a major positive is balanced, 22+, with exactly two
cards in responder's major. Responder now (priority order):
- **3M with six or more**: the eight-card fit is known, so it agrees the
  suit (`sets trump`), and the keycard or control-bid machinery in
  slam/ takes over (opener's 22 is always 18 of its own).
- **The other major with four**, then **a minor with four**: natural.
  Opener with four in responder's other major agrees it and asks at once
  (4NT, `trump=z, ask=keycards(z)`; game in it without RKCB on the
  card). Over a minor opener bids 3NT (the base fallback).
- **5-3-3-2**: a quantitative 4NT with 30-32 between us (opener at 22),
  6NT with 33+.

Opener's notrump after 2C P 2NT P now splits the ladder as over 2D:
3NT is 22, a quantitative 4NT 23-24, 6NT 25+; and both of opener's
balanced rebids after a positive show `hcp>=22` (the 2C opening's own
reading starts at 17 because of the playing-strength openings), so
responder's slam arithmetic over them counts opener at 22. That is what
found 6NT on Benjamin_2D 25 and 151.

BBA, probed:
- `probes/strong2c-2S-2N-resp.toml`, `strong2c-2H-2N-resp.toml`
  (responder, 8-13 with five or more in the major, opener 22-24 with two):
  six-card suits rebid (we always do; BBA jumps to 4M with some weak
  7-card suits and 8-9), four-card side suits are shown (BBA, with a
  minor and 8-9, bids 4NT about half the time; we show the minor),
  5-3-3-2 bids 4NT with 8-9 and 6NT with 10+ (we bid 4NT with 10: 22+10
  is 32, one short). BBA shows hearts before rebidding six spades on
  6-4; we rebid the spades.
- `probes/strong2c-2S-2N-3S-opener.toml` (opener, 22-24 with two spades,
  after 3S): BBA asks with 4NT on 289 of 300 and bids 4S on 11; we agree
  on 256. The rest are control bids: with a side suit holding neither
  ace nor king we cue first (control-bids.bid, Rick 2026-09-25), where
  BBA asks straight away.
- `probes/strong2c-2N-opener.toml` (opener balanced 22-25 after
  2C P 2NT P): BBA 3NT with 22, 4NT with 23-24, 6NT with 25; we agree on
  295 of 300.

Measured (after the catch-all change in responder-rebids.bid):
- Responder's rebid over 2NT and the 4NT ask: distance from par +48,
  to the side +135 (22 boards).
- Opener after 2C P 2NT P (3NT 22, 4NT 23-24) and `hcp>=22` on the
  balanced rebids: distance from par +452, to the side +951 (132 boards).
- The 2C-opened boards over all scenarios (either auction opened 2C,
  5,401 boards): vs BBA -11,726 → -11,226.

## Opener's raise of a positive shows 22+ (2026-10-01)

Rick (2026-10-01): after 2C-2H (a natural positive) opener's 3H is the
balanced 22-24 hand that was going to rebid 2NT; with a long suit and
fewer HCP opener shows his own suit. BBA raises on every 22+ hand with
three hearts, even 75.AKQ.AKQ95.AT9 with five diamonds (272 of 272 in
`probes/slam-2C-2H-opener.toml`, alert "21+ total points"); with 18-21
it bids 3H or 4H ("19-20", fast arrival), never its own suit. We read
the raise at the 2C floor (17) and bid our own suit on a third of the
22+ hands. The raise now shows 22+ and outranks the own suit, for every
positive (`2C 2y` / `2C 3y`). Vanilla +60 IMPs vs BBA, corpus +97, 21GF
random +40, both halves positive; responder's slams after 2C-2H-3H are
slam-entry's (slam-entry.notes.md, "Declarer points and support
points").

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only 2h-bust`.
IMPs by the errors yardstick, positive when the convention makes fewer;
"actor" is the side that made the first differing call. 2♥ bust
(`parrish_bust`), Bust_Over_Strong_2C (5 boards), Game_Forcing_2C and
Opps_Bid_Over_GF_2C: 174 boards changed; actor contract +180, other side
doubling +193, double-dummy +171, halves +94/+86 (z +2.6): gains.

## Systems on over opener's notrump (Rick, 2026-10-05)

Rick: 2♣–2♠–2NT and 2♣–2♥(positive)–2NT are systems on, like
2♣–2♦–2NT and 2♣ (2♠) P (P) 2NT (one-nt.notes.md, "Systems on"). So by
default responder answers opener's 2NT after a positive with the 2NT
system (Stayman, transfers: the six-card suit transfers and opener
declares). The natural rebids probed from BBA (2026-09-28, "After a
positive and opener's 2NT") are now BBA's treatment, `general.style =
bba` (strong-openings.test keeps their cases there). Measured on the
tripwire only: Grand_Slam_Invite 23 now stops in 4♥ after the transfer
where the natural 3♥ and keycard reached 7♥; slam continuations after a
transfer over a 22+ 2NT are the jacoby-transfers.bid ones.

**After their overcall and partner's pass** (2♣ (2x) P (P)) opener had
no rule at all. Added the balanced rebids only: 2NT with 22-23 and a
stopper (systems on over it), 3NT with 24-25 and a stopper. The suit
rebids and doubles there are still missing.

## Bridge-Classroom #94 and #92 (Rick, 2026-11-06; rules 2026-11-07)

**#94**, NT Ladder (Lev) board 38, dealer S, EW vul: North
`K973.AQT43.J942.-`, South (Rick) `AQJ.K8.AKT65.AK2`. Auction 2♣ P 2♥
(positive) P 2NT P 3♦ (transfer) P 4♦ (Rick) P 4NT (North:
"Quantitative, 5 ♥", alerted) P 5♣ (no rule) P P P: 5♣ in a 4-0 fit,
thirteen tricks in ♦, ♥, ♠ and NT. Rick: "Broken Rusty auction.
Strange 4NT alert."

1. **Systems stay on over 2♣–2♥(positive)–2NT.** Rick ruled this on
   2026-10-05 ("Systems on over opener's notrump" above), so the 3♦
   transfer is right: hearts are known, but the transfer makes the 22+
   hand declarer. Not reopened.
2. **Opener's 4♦ over the transfer is natural**: five or more diamonds,
   slam interest. Opener's 2NT denied three hearts (it would have
   raised), so a super-accept is impossible. It was unread (base.bid's
   runout fallback); responder still took it as "partner answered my
   transfer" and jacoby-transfers.bid's quantitative 4NT fired. Now
   read (`4C`/`4D` after 2♣–2M–2NT–transfer, priority -1: opener's own
   choice stays the completion).
3. **Responder over that 4m:** with three or more of the minor the fit
   is found and 4NT asks for keycards in it (`trump=m`), the card's RKCB;
   without RKCB, six of the minor; no fit, four of his major.
4. **The asker never passes an unread five-level answer to a
   quantitative 4NT** (base.bid, priority -40, above the game-reached
   pass): 6NT, taking the unread suit as an acceptance. The keycard
   answers already had their continuations (rkcb-1430.bid passes a
   5-of-trumps answer only with at most three keycards between us).
5. **Rusty's own auction on the board** went 2♣ 2♥ 3♦ (five diamonds)
   3NT: responder had no raise of opener's minor after a major
   positive. Responder now raises to 4m with four (agrees it), opener
   asks: 2♣ 2♥ 3♦ 4♦ 4NT 5♣ 6♦.

Calls on the board, before → after (stand-in card 21GF-GIB, modified
Jacoby 2NT, Kokish on): North over Rick's 4♦: Pass/4NT quantitative →
4NT keycard in ♦; over 5♣: Pass → 6♦. All-Rusty: 3NT → 6♦.

**#92** (kokish.notes.md has the diagnosis): with Kokish off, 2♣–2♦–2♥
is natural and responder had only the second negative, so the base
fallback bid 3NT on everything else. Responder now shows a five-card
suit without a fit (2♠ over 2♥, 3♦), waits with 2NT with no fit, and
opener over the 2NT rebids six of his major, shows a second suit or
bids 3NT. A natural 4♥ raise with few values was tried and dropped:
opener's 18+ asked for keycards over it (-81 IMPs on the actor's
contract errors over the strong-2♣ scenarios).

Measured (compare --limit 50 --par-all, Kokish_Relay, NT_Ladder,
Game_Forcing_2C, To_Finesse_Or_Not_To_Finesse, Bust_Over_Strong_2C,
Opps_Bid_Over_GF_2C; 255 boards): 13 changed, all at responder's call
over 2♣–2♦–2M (3NT → 2♠/2NT/3♦). `errors_diff.py` verdict, the actor's
contract errors: +10 IMPs (halves -5 / +15, they differ: small and
mixed), distance from par +13; vs BBA by par -185 → -172, by errors
-173 → -167. The 4m raise and the reading of opener's 4m over the
transfer did not occur in those 50-board samples (`.test` cases only).
All-scenario tripwire (`--limit 50`, 17,105 boards): 28 changed, every
one at responder's call over 2♣–2♦–2M or the new 4♦ raise after
2♣–2M–3♦ (+12 twice); nothing else moved. Actor's contract errors +22
(halves -5 / +27), distance from par +25; vs BBA by par -6,223 → -6,198,
by errors -7,734 → -7,716.

## 2♣–2♦–3NT with Kokish on (2026-11-07)

With Kokish (`two_level.kokish.play`) the 24-25 balanced goes through the
relay (2♣–2♦–2♥–2♠–2NT), so 2♣–2♦–3NT reads 26-27 there, not 24-25: the
ladder's next rung, and what BBA rebids on Kokish_Relay (85 boards: 59
at 26, 26 at 27; its relay 2NT 93 boards, all 25). Without a Gambling
3NT the 26-27 opens 3NT and our opener never rebids it, but a partner's
3NT reads 26-27 and over-3nt.bid counts from 26 (7 HCP: quantitative
4NT, where 24-25 passed). Kokish off: 24-25 as before. Rick (2026-11-07)
on transfers: "people playing jacoby transfers normally play them over
1NT, 2NT, 2C/2NT, and kokish relay, and sometimes 2C/3NT"; over 3NT
they are Texas (texas-transfers.notes.md). Details and measurements in
kokish.notes.md.

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

3NT is 25-27 (the card) with no five-card major ("Balanced hand, 25-27
HCP": `(balanced or semibalanced) and hcp>= 25 and hcp<= 27 and H<= 4 and S
<= 4`); a balanced 25-27 with a five-card major opens 2C. The 2C rule's
`hcp<=25` stayed for every other card until 2026-12-05; now every card stops the balanced 2♣ below its 3NT opening.

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): 0% -> 100% of 1,170 boards.

## Interference over our 2♣ (call grid, 2026-11-28)

Before, responder over 2♣ (2y) had only pass, and opener after
2♣ (2y) P (P) had only the balanced 2NT/3NT rebids, so a strong
one-suiter passed out their overcall (vs-preempts.bid's fallback pass
also covers our 2♣). Now:

- Responder: a new suit is a natural positive (five or more, a good suit
  or six, 8+), 2NT a balanced positive with their suit stopped, the
  double is for penalty (four or more of theirs, two of the top five,
  7+), and pass is waiting (marked artificial, so the game force allows
  it). GIB: "Positive -- 5+, 8+ total points; forcing", "Penalty double
  -- 5+ !H; 8+ total points"; Brill "Responses to 2C-2Ma: Penalty".
- Opener after the waiting pass: his five-card suit, the notrump
  rebids, else a cooperative double (three or fewer of theirs, forcing);
  partner passes it with four of theirs, else bids a four-card suit or
  notrump with a stopper.
- Over their double of 2♣ systems are on: the uncontested responses and
  opener's describing rebids after 2♦.

Open: opener's later calls after responder's positive over interference
use the uncontested and generic rules only; their raise of their
overcall after our positive is not written.

Measured on 100,000 random deals (Random_Pavlicek_21GF, the acting side's contract errors against pack 17aacbf; the whole branch -65 IMPs, halves -102 / +37, no verdict; distance from par +237): our 2♣ interfered: +7 IMPs over 2 boards (rare on random deals: the opponents seldom overcall a strong 2♣).

## Call-grid holes (2026-12-02)

Over 2C (2H/2S), the cue bid of their major is a positive with at most one card there and no five-card suit to bid. GIB's tree at 2C-2H-3H: "Shortness in H, 1- H, 8+ total points". Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## Responder over 2C-2D-3m (rebalance step 4, 2026-12-03)

2C-2D-3C / 3D had no responder rules but the second negative: every
other hand fell to base's "Game in notrump", six hearts included, and
opener passed 3NT (15 slams a minor that BBA bid, vsbba). A five-card
major (or any six) is shown at the three level; 3NT has none. +74 IMPs
(halves +47 / +27), par +72, 85 boards; 3S over 3C is the weak spot
(-33 on 19). A raise to 4m with three-card support lost 314 IMPs on 67
boards (it gave up 3NT on weak hands) and was dropped; slam-entry's
4m agreement still raises with values.

## Phase A: card fields read (2026-12-05)

The 2♣ floor reads `two_level.two_clubs.min_hcp` (`c_min`, default 22),
and a balanced 2♣ and the 2♣ rebids start above the 2NT opening
(`two_nt_max+1`). The 2♣ cuts that are not its floor (19 HCP, 23
declarer points) stay literal, and so do the 23 tops of the 2NT rebids
(no field).

**The 3NT opening is 25-27** (Rick, 2026-12-05): the param default moved
from 26-27 to 25-27, what the SAYC, Natural and Brill cards already say.
No migration: the setting declares no default (settings/notrump.toml),
the rule's param does. The 3NT rungs now read the field: the balanced 2♣
stops at `three_nt_min-1` and starts again at `three_nt_max+1` (the 4NT
rebids, both after 2♦ and after the 2♥ bust), and 2♣ then 3NT is 24 to
`three_nt_min-1` (24 to `three_nt_max` with a Gambling 3NT). Left
literal: Kokish's 2♣–2♦–3NT 26-27 (the rung above the relay's 24-25,
BBA's own numbers on a Gambling card, not the 3NT opening) and the
relay's 24-25 in kokish.bid; without a Gambling 3NT the 2♣ no longer
holds a balanced 25, so the relay reads 24 there. Benjamin's 4NT 28+
(benjamin.bid) is the same rung but declares no param; left for now.
Cards whose bidding changes (a balanced 25 opens 3NT instead of 2♣
then 3NT): every card with a natural 3NT opening, Gambling off:
21GF-GIB, 21GF-GIB-Bergen, 21GF-SPECIALS2, BEN-GIB-BBO, Basic-Bridge,
SAYC, Natural, Natural-4CM (`.bbsa` and `cards/json/`), and Brill.bbsa
(the `.bbsa` import is not `general.system = brill`). SAYC and Natural
already said 25-27, but their 25 opened 2♣ (the `hcp<=25` cap
outranked the 3NT opening). Unchanged: the cards that play a Gambling
3NT (21GF-DEFAULT and the other 21GF-* cards, Precision; their 2♣ then
3NT stays 24-27) and the Brill card (`cards/json/Brill.json`, cap
already 24).

**Checked** (rbb 0.20.0, against 98b6228): `bid test` 3,863 cases pass
(strong-openings.test: the 22 example is now 22, a 25 line opens 3NT;
two-nt-responses.test: the Kokish block plays Gambling, so the relay
keeps 24-25 and the quantitative 4NT its room). Scenarios (all 342,
`--rules-at`): 368 boards change, every one at the 3NT opening (318,
2♣ → 3NT: the 3N scenario, We_Overcall_Their_2C, After_2_Passes,
Gerber_By_Opener) or responder over it (50: 3NT P 4NT → P 45, 4♣/4♦
slam try → P 4, one 6NT → P). Responder's quantitative 4NT
(over-3nt.bid, `hcp + partner.hcp.min >= 32`) needs 7 opposite 25-27
where it took 6 opposite 26-27: the 6-counts now pass, and on the 3N
scenario (BBA's 21GF-GIB opens 3NT on 26-27 there) that costs. Actor's
contract errors, p-weighted: −21.7 (halves −87.8 / +66.0): openings
+196, responder −195. 100,000 random deals (`--ew-set
preempts.vul_one_honour=true`): 32 boards, all East-West (21GF-GIB;
NS's 21GF-DEFAULT plays Gambling): 27 openings 2♣ → 3NT, 5 responder;
−3.0. BEN match (10,000 boards, run
`nt3-8b6c9f8-meanings-vs-ben-pavlicek-5000000-10k`): 3 auctions
change, each a balanced 25 opening 3NT; IMPs unchanged (−11,927).
Open question for Rick: should the quantitative 4NT over 3NT count from
the top of the range (invite when `hcp + partner.hcp.max >= 33`), so a
6-count still invites opposite 25-27?

**Tuning follow-up, the card-field sites (2026-12-07).** The Phase A
inventory mapped 25 literals to existing card fields; most of the
mappings do not hold, so only one moves to the card:
- Kokish's 2♣–2♦–3NT top, 27, reads `three_nt_max`: the 4NT rung right
  after it starts at `three_nt_max+1`, so the two now meet on every
  card. Its floor, 26, reads the relay's own top (`tuning.openings.
  kokish.rebid.kokish.hcp_max` + 1, kokish.bid's 24-25): the rung above
  the relay, as above, not the 3NT opening (identical: no profile moves
  it). Bidding changes only on a card that plays Kokish with a 3NT
  opening whose top is not 27.
- Left literal then, questions for Rick: the 2♣ cuts 19 HCP and 23
  declarer points (the inventory read them as the 2♣ floor, 22 on the
  stock cards; they pair with base.bid's one-level top, `hcp<=18` and 22
  declarer points, not with the card); 2♣ (their overcall) P then 3NT
  24-25 (`hcp<=25`: the inventory read it as `three_nt_min-1`, which is
  24 on the stock cards; the uncontested 3NT rebid reads
  `three_nt_min-1 | gambling, three_nt_max`; should this one too?).
  Both ruled 2026-12-07, below.

**Rick's rulings on those two (2026-12-07).**
- The cuts and the one-level top are one tuning pair,
  `tuning.openings.strong.unbalanced_cut.hcp_min` (19) and
  `.declarer_points_min` (23): the 23+ declarer-point 2♣ (19 HCP, 23),
  the two playing-strength 2♣s (23), and base.bid's one-level top
  (`cut_hcp-1`, `cut_dp-1`). Not the card's 2♣ floor. A refactor:
  `bid test` identical (3,965 cases); `compare` over all 342 scenarios
  (171,633 boards), before and after with `--rules-at`, every board
  identical, on the stock cards and under `--set general.style=bba`
  (on bottom-review 1419d53, and again after the rebase onto 43e5133).
- 2♣ (their overcall) P (P) 3NT reads `t_stopper_hcp_min` up to
  `three_nt_min-1`, or `three_nt_max` with a Gambling 3NT, as the
  uncontested 3NT rebid: 24 on the stock cards without Gambling (it said
  24-25, but 25 opens 3NT), 24-27 with Gambling, where the 3NT-opening
  range opens 2♣ and with a stopper now rebids 3NT instead of the
  cooperative double. Measured against the refactor commit
  (bcc-worktrees/tfu2-runs): 100,000 random deals
  (`Random_Pavlicek_21GF --ew-set preempts.vul_one_honour=true`), 2
  boards changed (2♣ 2♥ P P: 3♣ -> 3NT, 2♣ 2♠ P P: X -> 3NT), the
  acting side's contract errors +3.0 IMPs (p default; halves +0 / +3,
  none against); BEN check, the 10k Pavlicek match's 102,559 positions
  replayed (21GF-GIB with meanings): no call changed, one explanation
  (this 3NT's), so the match is unchanged. Scenario tripwire (`--limit
  50`): one call changed, Kokish_Relay 12 (2♣ 3♣ P P: X -> 3NT); the
  rest only rule lines. `bid test` 3,967 cases pass (two new).
- Not card values (inventory misreadings, left as they are): the weak
  twos' `hcp>=6` in the `vul_one_honour` clause is that setting's own
  "6+ HCP", not the weak two's floor (4 on the stock cards); the weak
  jump shifts' `D>=6` is a suit length, not `general.min_hcp_respond`.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 1 cut under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.
- 2 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Strong 2C is forcing one round, not game forcing (Rick, 2026-12-14)

Rick 2026-12-14: strong 2C is forcing one round, not GF. The four 2C
opening rules set `forcing=round` (they set `forcing=game` before), so
the explorer shows F1, not GF. What the old game force did, now written
where it belongs:

- 2C-2D-2NT and 2C-2D-3NT carry no force: responder may pass a bust.
- Opener's new suit after 2C-2D: 2H and 2S set `forcing=round`; 3C and 3D
  set `forcing=game`.
- Responder's positives (2H, 2S, 3C, 3D, 2NT over 2C) set `forcing=game`.
- Responder's second call after 2C-2D-2M or 3m (a five-card suit, 2NT
  waiting, game in the fit) is not the second negative, so it sets
  `forcing=game`; the second negative sets nothing. A new rule bids four of
  opener's major with three-card support (it was base.bid's game-force
  fallback).
- With the 2H bust on (`parrish_bust`) 2C-2D shows 3+ HCP, so that 2D sets
  the game force (a second 2D rule).
- Kokish: the 2H relay sets `forcing=round`; opener's five answers set
  `forcing=game` (they relied on the opening's force).

Measured (rbb 0.25.0, rules at origin/bottom-review against this branch, 21GF-DEFAULT and the scenarios' own cards, `errors_diff.py`, p default):

- Strong-2C scenarios (Game_Forcing_2C, Bust_Over_Strong_2C, Opps_Bid_Over_GF_2C, Kokish_Relay, Vics_2C_Relay, SCS16_1or2C, We_Overcall_Their_2C, Benjamin_2D; 3,505 boards): 431 changed. Without the SCS16 boards played by the Precision card (274 changed, where a *natural* 2C reads as the strong 2C and its force; verdict +11.5, halves differ): 157 changed, the actor's contract errors +184 IMPs (+1.17/board, halves +57 / +127, agree), p = 1 +299, distance from par +181.
- First try (only the opening flag and the obvious follow-ups): -1,068 IMPs on 1,027 boards, all of it calls the old game force made for free through base.bid's fallback ("Game in notrump", "Game in the heart fit"): positives over an overcall, opener's suit after the waiting pass, 2C-X-2D second calls, opener's rebid with no better call. Each is a rule now.
- Tripwire, all scenarios, `--limit 50` (17,205 boards): 58 changed, all in 2C scenarios (SCS16_1or2C 30, SCS_Two_Clubs 10, Game_Forcing_2C 4, Opps_Bid_Over_GF_2C 4, We_Overcall_Their_2C 3, ...); the actor's contract errors +43 IMPs (halves +2 / +41, agree), p = 1 -10.
- Left as Rick's ruling: after 2C-2D-2NT a responder below game values passes (`responder-rebids.bid` "No game"); 13 boards of 3,505 lose a 3NT that way.

Open questions for Rick: (1) after an overcall, opener's suit over responder's waiting pass (2C (2x) P (P) 3m) is still a game force, as before: a pass there can be a zero count; one-round force instead? (2) Precision's natural 2C opening is read by partner with the strong 2C rule's force before and after: the rule's `when` is not applied to the read; separate bug.

Rulings (Rick, 2026-12-14, answering the open questions): `ask=strong_2c` is dropped from the 2C openings (no rule or engine code read it; it only showed an ASK chip and "answered strong_2c"), and from Benjamin's 2D, where it was equally display-only. The meaning line of a round force reads "forcing" until the engine words it "forcing one round" (rusty-bidding-bot PR); then ", forcing one round" comes out of the four 2C rule texts.

Precision's natural 2C (10-15, 6+ clubs) was read by the strong-2C response blocks: partner answered it with the strong waiting 2D, positives and so on. Cause, pack side: every `after 2C ...` block in this module applied to any 2C opening; the opening's own `when` (!prec) never reached its responses. Each block now carries `!prec`. Over a Precision 2C there is no response rule yet (a pass). **Queued gap:** natural responses to Precision's 2C (10-15, 6+ clubs: raises, new suits, 2NT) are not written. Measured on the Precision boards (SCS*, SCS16*, the strong-2C scenarios, `--limit 100`, 2,805 boards; 116 changed): the actor's contract errors +117 IMPs at p default (halves +127 / -10, differ), +340 at p = 1 (halves +237 / +103, agree).

## 2C (overcall): double = bust, pass = waiting (Rick 2026-12-14)

Rick 2026-12-14 ruled the structure over their overcall of our 2C (two-
and three-level, `2C (2x)` and `2C (3x)`):

- Responder: DOUBLE is the bust, a double negative (under 3 HCP, as the
  second negative; the 3 is my decision, mirroring the uncontested 2D /
  second-negative split). PASS is the game-forcing waiting call (3+ HCP,
  nothing to show) and replaces the 2D waiting. Positives are as before,
  natural and game forcing. The old penalty double is gone.
- Opener over the double: game in hand (3NT with 24+ balanced and their
  suit stopped; 4H or 4S with six and three losers at most), a bid to
  play (his suit, or 2NT with 22-23 and a stopper), non-forcing, or the
  cue of their suit asking for a stopper (round force, `ask=stopper`).
- Opener over the pass: as after 2C-2D, the game force set by his next
  call; the double stays cooperative (partner may pass for penalties);
  the cue of their suit asks for a stopper. Responder answers a stopper
  ask with 3NT and a stopper.
- The language lets a pass set a force only under `pass_forcing`, so the
  waiting pass does not set the game force itself.

Gaps left: the answer to the cue without a stopper (no rule: the runout);
2C (X) (lead-directing, systems on) and overcalls at the four level and
above are unchanged; opener's balanced 24+ hands without a stopper over
the double have the cue only. The structure is Rick's ruling; I found no
named convention to cite for it.

## Sources

- **Rick's rulings (2026-12-07):** the unbalanced strong cut as one tuning pair shared with base.bid's one-level top (not the card's 2♣ floor); 2♣ (their overcall) P then 3NT reads below the 3NT opening, as the uncontested 3NT rebid. Runs in `bcc-worktrees/tfu2-runs/`.
- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- **Rick's rulings (2026-09-23):** the balanced ladder (2NT 20-21, 2♣
  then 2NT 22-23, 2♣ then 3NT 24-25, 3NT 26-27, 2♣ then 4NT 28+;
  2026-12-05: the 3NT opening is 25-27, so 2♣ then 3NT is 24); the
  unbalanced 2♣ on 23 total points or within a trick of game; responder's
  2♦ waiting, positives with a real suit and 8+, the second negative.
  Rick's guidance also stands against BBA's lighter positives and against
  opening 1M with 20-21 and a five-card major (2026-09-25).
- **Book practice:** the ladder, playing tricks as 13 minus losers, the
  second negative, and after 2C–positive–2NT rebidding a six-card suit,
  showing a four-card side suit and the quantitative 4NT are standard
  practice, not yet cited to a book or article.
- **BBA evidence:** BBA's eighteen 2♣ openings in the Basic_* scenarios
  and its stated meaning "19 to 37 total points" (no probe spec for the
  opening itself).
- **BBA probes (2026-09-28):** `probes/strong2c-2S-2N-resp.toml`,
  `strong2c-2H-2N-resp.toml`, `strong2c-2S-2N-3S-opener.toml`,
  `strong2c-2N-opener.toml` (responder's rebid over 2NT, opener after
  the six-card rebid, opener after the balanced positive).
- **Rick's ticket (2026-09-28):** NT_Ladder 426, "we should be in 6S
  here like BBA".
- **Corpus measurements:** the unbalanced-trigger table, raising
  opener's major after a positive (2026-09-25), and the 2NT
  continuations (2026-09-28).
- **Where we differ from the source:** Rick's wording makes the two
  unbalanced triggers alternatives; the rules require both, because
  that measures about 1,000 IMPs better (open question for Rick). From
  BBA: see "Accepted differences from BBA".
- **Rick's guidance (2026-10-01):** the raise of a positive is the 22+
  hand; `probes/slam-2C-2H-opener.toml` (BBA bare SAYC) for BBA's raise.
- Rick, 2026-10-05: systems on over 2♣–positive–2NT and over 2♣ (2x) P
  (P) 2NT; the balanced rebids after interference are standard practice,
  not yet cited.
- Rick, 2026-11-06 (bridge-classroom-bug-artifacts #92, #94): the boards
  and notes. Opener's natural minor over a transfer that cannot be a
  super-accept, the raise of opener's minor after a positive, the
  keycard ask in it, 2NT waiting over 2♣–2♦–2M and showing one's own
  suit there: standard practice, not yet cited.
- Bridge Bum, "Kokish Relay" (https://www.bridgebum.com/kokish_relay.php,
  re-read 2026-11-07): relay 2NT "25+", no meaning for 2♣–2♦–3NT with
  Kokish; 2♣–2♦–3NT 26-27 with Kokish is the ladder's next rung and BBA's
  practice (Kokish_Relay corpus), not cited further.
- Call grid, competitive round, 2026-11-28 (rusty-bidding-bot branch `undefined-calls`, `docs/reviews/2026-11-27-call-grid/tables.md` section 4, "Competitive holes"): GIB's tree and Brill's `/explain` for the meanings, quoted beside each rule; WBridge5's own auctions (1,199 deals) for frequency only. Standard practice at common floors (Rick, 2026-11-28: common values, follow-ups fixed in the higher-level work; one-point differences from GIB or Brill stay).
- Rebalance step 4 (2026-12-03): 100k Random_Pavlicek_21GF against pack 79194a3 (bcc-worktrees/rebal-slam-runs).
- **Rick, 2026-12-14:** strong 2C is forcing one round, not game forcing.
  Evidence: `strong-openings.test` ("forcing one round" cases: 2C-2D-2NT
  and 3NT passed with a bust, 2C-2D-2M and 3m); `compare` of the strong-2C
  scenarios and an all-scenario tripwire, before and after (this file, PR
  against bottom-review). Standard practice, not yet cited to a book:
  the usual statement is that 2C is forcing to game unless responder
  has bid the second negative and opener rebids notrump; the pack plays it
  as Rick ruled.
- **Rick, 2026-12-14:** 2C (overcall): double = bust, pass = game-forcing waiting, positives as before; opener's replies as in the section above. Evidence: `strong-openings.test` (the cases under "2C (overcall): double = bust") and the measurement in the PR.
- **Rick, 2026-12-14:** `ask=strong_2c` dropped; Precision's natural 2C not answered by the strong-2C blocks (`!prec`). Evidence: `strong-openings.test` (the cases under those headings) and the measurement above.
