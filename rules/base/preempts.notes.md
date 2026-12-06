# preempts (`preempts.bid`) and the opening rules: notes

Weak two-bids, three- and four-level preempts, and the seat rules in
`base.bid`. Cases: `preempts.test`.

## Guidance (Rick, 2026-09-22)

- **A weak two is 4-9 HCP with a six-card suit.** Vulnerable it needs two
  of the top three or three of the top five honours.
- **Third seat is looser**: a five-card suit will do (we ask for a good one:
  BBA passes those hands, so an unqualified five-card weak two costs about
  200 calls).
- **Fourth seat has no weak two**: two of a suit there shows a six-card
  suit and the values of a minimum opening.
  Rick, 2026-11-09: the hand that would open one and rebid two of the
  suit, **12-15 total points**; 18 with a six-card suit is too strong.
  The rule allowed 12-21 HCP until then.
- **With a seven-card suit, open at the three level**, not the two.
- **Third seat may open one of a good four-card major** with 10-11.
- **Fourth seat opens by the rule of 15**: HCP plus spade length, 15+.
- **A one-level opening needs 12 total points** — HCP plus one for each
  card beyond four in every suit — not 12 HCP, so nothing falls between a
  weak two and an opening bid.
- The same guidelines apply to a weak jump overcall (not written yet).

## Evidence

Basic_Weak_2: calls 61.9% → 76.0%, identical auctions 0.2% → 13.2%.
Basic_What_To_Open: 68.4% → 76.6%. Whole corpus: calls agreeing 70.3% →
71.9%, first-call divergences 37,868 → 15,699.

**The rule of 20 was measured** as an extra requirement for hands without a
six-card suit (it rules out 11 HCP with 5-3-3-2). BBA opens those hands far
more often than it passes them: 2,939 calls lost against 225 gained, so the
12 total points stand alone.

**Rick, 2026-09-23: a major weak two goes up to 10 HCP** (preemptive
value), where a 10-count with six cards used to open at the one level (12
total points). BBA does the same (about 70 Basic_Weak_2 boards). Measured
against par it costs: −243 IMPs on the corpus over 1,106 changed boards,
−42 on Basic_*. Most of the first measurement (−515) was a bug it exposed:
"no feature" over the 2NT ask was capped at 9 HCP, so a 10-count passed a
forcing 2NT (fixed in weak-two-responses.bid). What remains is the
preempt's own price: partner passes 2M with hands that would reach game
after 1M, and par does not reward the preemption here. Kept as Rick's
ruling; the trade is his to revisit. Diamonds stay 4-9 (par favoured our
1♦ on those boards, +29).

**A side four-card major** (Rick: modern style allows it, depending on
the relative suit quality) was tried as "the six-card suit holds more of
the top five honours than the major": −51 IMPs on the corpus, −26 on
Basic (−75/−33 with the 2NT fix). Not adopted; **question for Rick**
whether a different quality test is worth trying.

## Accepted differences from BBA

- BBA opens weak twos and three-level preempts on hands outside these
  rules: 10 HCP diamond weak twos, weak twos with a side four-card
  major, and 3♦ on a six-card suit.
- BBA opens 11 HCP with 5-3-3-2 where the rule of 20 says pass; we open
  (12 total points).
- Fourth seat: BBA opens some hands the rule of 15 passes.

## Gaps (not built yet)

- Weak jump overcalls and preempts in competition; defences to preempts.
- Responder's continuations after a preempt above the two level.
- Lebensohl over a weak two (card field exists).

## Treatments (2026-09-24)

`general.style = bba`: every weak two goes to 10 HCP, and a side
four-card major does not stop one (Basic_Weak_2: BBA opened about 110
ten-counts with six cards at the two level, and 15 weak twos held a side
four-card major, junk ones included). Refined by the probes below: a side
major stops the weak two when it holds the jack or better. With the BBA style it adds 0.2
points of identical auctions on Basic_* and costs 0.1 of same contract.
Our default keeps diamonds to 4-9 and no side major, both on par (+29 for
1♦ on the ten-counts; the side major cost 75).

## BBA treatment (2026-09-24): ten-counts, side majors, six-four minors

What BBA opens with a six-card suit in first or second seat, Basic-Bridge
card both sides. Corpus first (Basic_* boards, the opener's hand against
BBA's call), then `rbb probe` with the South hand fixed, dealer South,
one feature changed at a time. BBA's opening does not depend on the
other hands, so one layout per hand is enough; every probe was repeated
at love all and vulnerable where vulnerability could matter.

**Corpus, ten HCP and a six-card suit** (seats 1-2): diamonds 1♦ 24,
2♦ 42, pass 3; hearts 1♥ 45, 2♥ 35, pass 1; spades 1♠ 36, 2♠ 35, pass
3; clubs pass 3.
At 9 HCP it is a weak two (116 of 129, the rest passes), at 11 always
one of a suit (19 of 19).

**Majors, 10 HCP, 2-6-3-2 or 2-6-2-3** (probes, same result at love all
and all vulnerable):

| South | feature | BBA |
|---|---|---|
| Q2.AKJ862.T95.93 | ♥AK | 1♥ |
| J2.AKQ862.T95.93 | ♥AKQ | 1♥ |
| Q2.AK8762.J95.93 | ♥AK | 1♥ |
| K2.AK8762.T95.93 | ♥AK | 1♥ |
| 92.AK8762.QJ5.93 | ♥AK | 1♥ |
| 92.AK8762.K95.93 | ♥AK | 1♥ |
| A2.AQ8762.T95.93 | two aces | 1♥ |
| 92.AQ8762.A95.93 | two aces | 1♥ |
| 92.AJ8762.AJ5.93 | two aces | 1♥ |
| K2.AQJ862.T95.93 | ♥AQ, side K | 2♥ |
| A2.KQJ862.T95.93 | side A, ♥KQ | 2♥ |
| A2.K98762.K95.93 | A K K | 2♥ |
| 92.A98762.K95.K3 | A K K | 2♥ |
| Q2.K98762.A95.J3 | one ace | 2♥ |
| AK2.QJ8762.95.93 | side AK | 2♥ |
| 92.QJ8762.AK5.93 | side AK | 2♥ |
| 92.AK8762.Q95.93 (9) | ♥AK, 9 HCP | 2♥ |
| AKQ762.92.95.932 (9) | ♠AKQ, 9 HCP | 2♠ |

A ten-count opens one of a major when the suit holds the ace-king or the
hand holds two aces; otherwise it is a weak two. Controls do not decide
it (A K K is 2♥), nor does a side ace-king.

**Diamonds, 10 HCP**: 2♦ with ♦AKJ, ♦AQJ, ♦AKQ, ♦AKQJ, ♦AK and a side
king, A K K (92.Q2.AKJ862.T93, 92.K2.AQJ862.T93, 92.J2.AKQ862.T93,
92.K2.AK8762.T93, 92.A2.K98762.K93, K92.2.AK8762.T93: all 2♦); 1♦ only
with two aces (92.A2.AQ8762.T93, A2.92.AQ8762.T93, A2.J2.AJ8762.T93). The
ace-king does not lift a minor.

**Clubs, 10 HCP**: pass (92.K2.T93.AK8762, 92.A2.T93.AQ8762,
9.KJ82.93.AQ8762, 9.K982.93.AK8762, K9.J982.9.AQ8762, 9.93.KJ82.AQ8762:
all pass). There is no weak 2♣ on this card.

**A side four-card major** (corpus, six-card diamonds, hearts or spades
with 4-10 HCP and four cards in a major): with no honour above the ten,
a weak two 24 times, pass once, one of a suit 4 (ten-counts with the
ace-king); with the jack or better, never a weak two: pass 26 (7 of them
at 10 HCP), one of a suit 36 (all at 10 HCP). Probes:
9.9832.AQ8762.KJ 2♦; 9.93.AQ8762.KJ82 (four clubs) 2♦;
9.J982.AQ8762.Q3 (9) pass; 9.Q982.KQ8762.Q3 (9) pass.

Between one of a suit and pass, at 10 HCP with the honoured side major:

| South | aces + kings | BBA |
|---|---|---|
| 9.KJ82.AQ8762.93 | A K | 1♦ |
| KJ82.9.AQ8762.93 | A K | 1♦ |
| 9.K982.AQ8762.J3 | A K | 1♦ |
| 9.J982.AQ8762.K3 | A K | 1♦ |
| 9.QJ82.AK8762.93 | A K | 1♦ |
| 9.Q982.AK8762.J3 | A K | 1♦ |
| 9.Q982.AJ8762.K3 | A K | 1♦ |
| 9.A982.KQ8762.J3 | A K | 1♦ |
| 9.Q982.AQ8762.Q3 | A | pass |
| 9.QJ82.AQ8762.J3 | A | pass |
| 8.QJ82.AQ8762.J3 | A | pass |
| QJ82.9.AQ8762.J3 | A | pass |
| J8.QJ82.AQ8762.5 | A | pass |
| 9.QJ82.AQJ762.93 | A | pass |
| 9.QJ82.KQJ762.J3 | K | pass |

In the corpus the same split holds for the majors (1♠ with KQ9643.KJ74,
KQT732.AJ83, AQ6542.JT65.97.K; pass with KQ7643.Q983, AQJ863.QT92,
AQJT86.JT85, Q653.KQ7653) and for 72.KJ73.KQJ542.5 and
K743.7.KQ7532.Q5 (two kings: 1♦). So the rule is two of the aces and
kings, queens and jacks not counting: in the rules, controls 3+ or two
kings.

**Six-four in the minors**, 4-8 HCP:

| South | vul | BBA |
|---|---|---|
| 9.84.AQT654.8642 (6) | none | 3♦ |
| 9.J4.KQT654.8642 (6) | none | 3♦ |
| 98.4.AQT654.8642 (6) | none | 3♦ |
| 9.84.AQT654.K642 (9) | none | 2♦ |
| 9.84.AQJ654.K642 (10) | none | 2♦ |
| 9.842.AQT654.642 (6-3) | none | 2♦ |
| 9.84.8642.AQT654 (6) | none | 3♣ |
| 9.84.8642.AQJ654 (7) | all | 3♣ |
| 9.84.8642.AQT654 / 98.4.8642.AQT654 | all | pass |
| 9.84.AQT654.8642 | all | 2♦ |

Corpus: 3♦ on 6♦-4♣ with 5-8 HCP 9 times (8 not vulnerable; the
vulnerable one AKJT52), 2♦ once vulnerable with 8 (AQ9762), and 2♦ with
9-10 (12 of 14; the other two hold two aces and open 1♦). Modelled not
vulnerable only; vulnerable BBA wants a better suit (3♣ with AQJ, pass
with AQT) and that is left open.

**The rules** (`general.style = bba`, seats 1-2):
- preempts.bid, bba weak twos (one rule not vulnerable, one vulnerable
  with the suit-quality test, all hand conditions in `shows`): 4-10 HCP
  as before; no weak two with a
  four-card other major (for 2♦ either major) holding the jack or better;
  at 10 HCP no weak two in a major with the ace-king or with two aces,
  none in diamonds with two aces.
- preempts.bid: 3♦ with 6♦-4♣ and 3♣ with 6♣-4♦, 4-8 HCP, not vulnerable.
- base.bid: the one-level openings are written twice, `when style is not
  bba` and `when style is bba`; the bba ones add to `shows` that at 10 HCP
  with a six-card suit the opening needs two aces or kings (controls 3+,
  or controls 2 without an ace) when the other major has four cards, and
  that 1♣ needs 11. A pass rule with the same
  style says "10 HCP and a six-card suit" so that the pass has a meaning.
- The probed hands agree with the engine (`rbb call` with the bba card):
  60 of 60 at love all, 3 of 4 vulnerable (not the vulnerable 3♣ on
  AQJ654).

**Measured** (`measure2.sh`, `--set general.style=bba`; calls agreeing /
identical auctions / same contract, par):

| | before | openings | with the responses |
|---|---|---|---|
| corpus | 75.7% / 16.0% / 31.2%, −185,676 | 75.7% / 16.1% / 31.3%, −184,932 | 75.8% / 16.3% / 31.5%, −183,355 |
| Basic_* | 84.1% / 37.3% / 46.8%, −2,298 | 84.5% / 37.9% / 47.7%, −2,247 | 84.9% / 39.8% / 49.0%, −2,068 |
| Basic_* NS alone | 90.5% / 52.6% / 61.6%, −1,243 | 90.9% / 53.5% / 62.8%, −1,200 | 91.5% / 56.5% / 64.7%, −1,045 |

"Before" and the last column were measured back to back on two copies of
the sandbox rules, one with these three modules reverted, so other
modules' changes do not enter the difference.

The opening divergences left on Basic_Weak_2 under the bba style: 7
boards (two 5-HCP vulnerable weak twos BBA passes, two ten-counts with
seven clubs in second seat that BBA opens 3♣, one vulnerable 6-4, an
eight-card 4♦ where we bid 5♦, and K76.QJ8542.T5.K5 vulnerable in second
seat, which BBA opens 2♥ and our quality rule passes).

**Our default is unchanged**: `measure2.sh` without `--set` still gives
corpus 75.4% / 14.7% / 30.9%, par −173,271; Basic_* 83.4% / 33.4% /
44.9%, −1,926; Basic_* NS alone 89.2% / 46.6% / 58.5%, −838. Board by
board over the whole corpus (170,161 boards) our auctions are identical;
one replayed call differs (Muiderberg_Two_Bids 279, opener's answer to
2NT after a 2♥ opening: 3♠ now, 3♣ before, BBA 3♣; 1,340,079 → 1,340,078
calls agreeing). The cause is the earlier bba 2♦/2♥ rules: their `when`
mixed `style is bba` with hand terms, and the engine keeps such a rule
possible when reading a call, so they widened what a default 2♥ shows.
Putting the hand conditions in `shows` and leaving `when` public fixed
that; restoring only the old bba 2♥ rule brings the 3♣ back. Rick's
rulings above stand: diamonds 4-9, 12 total points for an opening, no
side four-card major in 2♦ or 2♥ (2♠ allows one). Where the default
differs from BBA: we open 2M on a 10-HCP major with the ace-king or two
aces (Rick's 10-HCP ruling of 2026-09-23 was about preemptive value), 1♦
on every ten-count with six diamonds, 1♣ on ten with six clubs, and 2♦
on 6-4 in the minors.

**Questions for Rick** (not measured against par):
- BBA's line for a ten-count major is "ace-king or two aces opens one,
  otherwise a weak two". Worth trying as our default beside the 10-HCP
  weak two?
- Should a side four-card major with an honour (J or better) stop a weak
  two in our default too (BBA never opens one)? The earlier trial was a
  quality comparison, not this test.

## Rick, 2026-09-24: the default opens weak twos as BBA does

BBA's opening rules (above) are now the default: a 10-count with six
cards opens a weak two unless the major has the ace-king or the hand two
aces; a side four-card major stops a weak two only with the jack or
better. The previous default (4-9, a major 4-10, no side four-card major,
a good suit vulnerable) is the `standard` treatment. The 6-4 minor
preempts stay `bba` only.

## Responder to a three-level preempt (2026-09-25)

Responder had no rule at all after 3x-(P): about 700 corpus boards where
BBA bid, mostly on 21GF-DEFAULT. Probed with 2,000 random hands each
over 3S and 3C (`probes/preempt-resp-3S.toml`, `3C`):
- **Over 3M:** BBA raises to game with four trumps at any strength, with
  three and about 9 support points, and with two and 15 HCP. Agreement
  with our rules: 77-90%.
- **Over 3m:** a preemptive 4m with three trumps and under 12 HCP; 5m
  with four and a singleton, or with 12+. Strong hands without a fit
  pass: BBA never bids 3NT on a preempt.
- **Vulnerability:** BBA follows relative vulnerability. At unfavourable
  it passes weak hands and makes 4m invitational. At favourable it bids
  5m more. At equal it is mixed.

Corpus par:

| Rules | Par |
|---|---|
| None (before) | -165,434 |
| No split | -163,785 |
| Relative vulnerability | -163,691 |
| Split on our vulnerability | -163,528 (adopted) |

## Responder's pass, 3NT and a long major; the preempter after 4m (2026-09-30)

The rules above had no pass: with a hand that fits none of the raises
the engine fell back to "no rule in a live auction" and passed (vanilla
SAYC set: 3S P 128, 3D P 89, 3H P 86, 3C P 74, and the same after a
leading pass). What BBA does after 3x-(P) on the vanilla SAYC set
(bare SAYC card, 95,558 random deals, BBA's own auctions):

| Preempt | BBA's calls |
|---|---|
| 3♠ | P 240, 4♠ 136, 6♠ 4, others 3 |
| 3♥ | P 171, 4♥ 128, 6♥ 5, 3♠ 2, 6NT 1 |
| 3♦ | P 264, 4♦ 31, 5♦ 31, 3NT 15, 3♥ 12, 3♠ 7, 6♦ 3, 4♥ 3, 4♠ 1 |
| 3♣ | P 301, 4♣ 38, 5♣ 31, 3NT 14, 3♥ 11, 3♠ 5, 4♠ 5, 6♣ 5, 3♦ 4, 4♥ 3 |

BBA's passes run from 1 to 20 HCP: misfits and strong hands without a
fit alike. So:

- **Pass** is a rule now, the lowest of the responses: "no game: no fit,
  or not enough".
- **3NT over a minor** (BBA 15-26 HCP, nearly always with the ace or
  king of partner's suit and the side suits held): from 16 with the ace
  or king of the minor and a stopper in each side suit, ahead of 5m.
  This corrects the 2026-09-25 note "BBA never bids 3NT on a preempt":
  it does, on the bare SAYC card. `probes/preempt-resp-3D-strong.toml`
  (400 hands, 14-22 HCP, at most three diamonds, love all and all
  vulnerable) shows BBA's 3NT is not the same test: of our 60 3NTs per
  column BBA bid 3NT 14 (love all) and 23 (vulnerable), passing 24/17 and
  bidding 5♦ 21/13; it bid 3NT on 6/17 hands we do not (some with three
  aces and no diamond honour). Par decides: the 3NTs gain (below). The
  16-HCP floor is a judgment call, not BBA's line.
- **Four of a major over a minor** with seven cards and 12+: to play
  (BBA: 4♥/4♠ with 7-8 card suits, 12-20 HCP).
- **The preempter passes the raise to 4m** (BBA passed all 45 times on
  the vanilla set, 6-10 HCP). Over a major the raise is game and base.bid's
  "game reached" pass already applies.

Not built: BBA's forcing new suit over a minor (3♥/3♠ with a good
six-card major and 14+, ~35 boards in the vanilla set) and the
preempter's answers to it; slams (6M with 19-21+). The rules have no
card parameters, so the vanilla and 21GF cards respond alike.

**Measured** (vs BBA in IMPs with par as yardstick; calls agreeing; no
rule in a live auction):

| Set | vs BBA before | after | calls agreeing | no rule |
|---|---|---|---|---|
| vanilla SAYC (95,558) | −42,209 | −42,147 (+62) | 798,209 → 798,225 | 1,641 → 1,097 |
| corpus | −93,855 | −93,830 (+25) | 1,396,350 → 1,396,335 | 2,607 → 1,694 |
| 21GF random | −43,948 | −43,892 (+56) | 842,275 → 842,282 | 1,378 → 835 |

`sideimps.py` on the vanilla set: 41 boards changed, +94 IMPs to the side
that changed its call (3C P 18 boards, 3D P 23), par distance +62. All
the changed boards diverge over a minor: the pass rules make the call the
engine made anyway, and the gain is the 3NT and 4M rules.

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

Weak twos: six cards, 5-10 HCP (Brill 5-11; our top stays at 10 so that
the choice against a one-level opening is the default's), with no five-card
side major; a four-card one is allowed whatever its honours. Brill's "Weak 2
S": `hcp<= 11 and S == 6 and hcp> 4 and bestsuit('S') and loserlevel >= 2
and S_points >= 6 and H <= 4 and not shapeopenings` (its second rule:
`HasTopHonors('S', 2, 3) and H <= 3`); 2D `S <= 4 and H <= 4`. No
vulnerability condition in Brill's rules; ours keeps none for brill either.
Three-level preempts: a side major of four is allowed, never five ("Preempt":
`clubs >= 7 and hcp>= 5 and hcp<= 11 and totalpoints >= 6 and not
shapeopenings and H <= 4 and S <= 4`; 3H `S <= 4`, 3S `H <= 4`).

Four of a minor (the Brill card has no Namyats): a natural preempt,
eight cards or seven and a void, no five-card major; five of a minor
with nine ("Preemptive_4_Level_Openings": `C >= 8 and hcp>= 5 and
hcp<= 11 and loserlevel >= 3 and H <= 4 and S <= 4 and not
shapeopenings`, and `C >= 7 ... loserlevel >= 4`;
"Preemptive_5_Level_Openings" `C >= 8 ... loserlevel >= 5`). A void
stands in for Brill's `loserlevel >= 4` with seven (we have no loser
level term). Seen at the table: 2026-10-14 IMP board 5, Brill opened 4C
with KJT8763 in clubs, which 21GF-GIB (Namyats) reads as a strong heart
preempt. No card had a natural 4m opening before: without Namyats an
eight-card minor opened 5m.

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): weak twos 0% -> 100% of 7,839 boards; three-level preempts 0% -> 100% of 2,254.

## Fourth seat two-bids capped at 12-15 total points (2026-11-09)

The Brill dailies showed our fourth-seat 2♦/2♥ on 14-19 HCP. Every other
entrant at the same table opened one of the suit on the same hands (7 of
7 positions). Brill's robots read them as a fourth-seat preempt, 5-11 or
10-12, which Rick takes to be a Brill error (a question for Thorvald).
Our rule showed `hcp>=12, hcp<=21`, against these notes' "values of a
minimum opening", and its description ranked it over the one-level opening.
It now shows `points>=12, points<=15`. The rule of 15 still decides
whether fourth seat opens at all (`base.bid`), so a 10-11 HCP six-card
hand that passes it now opens two, not one.

Tripwire, `compare --limit 50` of all scenarios before (`--rules-at
origin/main`) and after, `errors_diff.py`: 17 boards changed. The actor's
contract errors improved by 29 IMPs, and the two halves agree
(+18 / +11). Distance from par improved by 33. 2♠→1♠ +37 and 2♥→1♥ +12
(twice each in the listing), 2♦→1♦ −20 (6 boards), and the new
1♠/1♥→2♠/2♥ on 10-11 HCP 0. The advances.bid 2NT change in the same
commit moved no corpus board.

## Weak twos are read with no side void (Rick, GIB tree, 2026-11-25)

Rick: the description is normal shape even where the licence is wider
(BIDDING-MODEL 3.6). The default-style weak twos in first and second
seat, and the third-seat ones, are read with one to four cards in each
side suit (third seat: 1-3 in a side major); the rules that bid still
open a hand with a side void. GIB's tree: 1-3 or 1-4 in each side suit.
Side-suit minima wide: 5,341 call-boards (2♦ 2♥ 2♠), now none; left
are the maxima, 4 against GIB's 3, our default style's four small in
a side major (2026-09-24).

How it is written: a second rule for the same call, never chosen
(`when bare(C), !bare(C)`: no hand meets it, and a reader cannot judge
it, so it stays possible when the call is read), one priority above the
rule that bids. Partner reads the call by the higher rule alone
(docs/LANGUAGE.md section 8), so the description narrows and no call
changes (BIDDING-MODEL 3.6; the idiom of rkcb-1430.bid). The cost: these
calls count in compare's "calls read as a higher rule than chose them".

## The gib style (Rick, 2026-11-26)

`general.style=gib` plays GIB's weak two in first and second seat: no
side four-card suit but clubs (2♦: ♥ and ♠ 1-3; 2♥: ♦ and ♠ 1-3; 2♠: ♦
and ♥ 1-3; clubs 1-4), read with that shape. The rest is the default's
(the top at 10, the ace clause, a good suit vulnerable). GIB's tree at
the opening and after one pass, 2026-11-25. Third seat is unchanged
(not seen in the comparison). settings/styles.md lists every style item.

## Responder's new suits, 3NT and the other major (call grid, 2026-11-28)

Over a three-level preempt responder had no new suit, no 3NT over a major
and no other major to play; over 4C/4D (not Namyats) not even a rule for
the pass. Added (GIB's tree and Brill's rule sets define them all):
- over 3C/3D a new suit, over 3H the 3S: natural, forcing, 5+ and **15+
  HCP**; 3NT over 3H/3S: to play, **15+**, at most a singleton in
  partner's suit, the side suits stopped, no six-card other major. Both
  floors are common values set on Rick's ruling (2026-11-28). Random deals
  lost at them because of our follow-ups (the preempter's answer and
  responder's next call), to be fixed in the higher-level rebalance: the
  3m new suits about 200 IMPs at 15 (about even at 17), 3NT 124 IMPs at
  15 (about even at 18);
- 3S-4H and 3H-4S: to play with six cards and 13+ (standard; a seven-card
  3S-4H was tried and is not used: its 46-IMP loss is the same follow-up
  problem);
- 3M-4C/4D: natural, forcing, 6+ and 17+ (rare);
- the preempter raises a new suit with three or a doubleton honour, else
  rebids the suit; over 3m-3M-4m responder bids 4M with six, 5m with 17+,
  or passes;
- over 4C/4D: 4H/4S to play (six, 13+, two at most in partner's suit),
  five of the minor with three and 14+ (two and 17+), otherwise pass.
- 3C-4D and 3D-4C stay undefined (Rick, 2026-11-28). GIB and Brill play
  them as natural and forcing; some partnerships play them as Kickback or
  Redwood, keycard in the preempter's minor. No Brill robot bid them in
  the field data.

Measured on 100,000 random deals (Random_Pavlicek_21GF, base
bottom-review db07ca7, `errors_diff.py`), all four modules of this fill-in
together, with the floors at the common values (Rick, 2026-11-28): the
actor's contract errors -112 IMPs over 780 changed boards (halves +146 /
-258, differ), distance from par +411. By family: 1m-4M preemptive +476,
minor splinters +60, 2M-3NT +30, 3H-3S +28; the losses are the follow-up
problems recorded in weak-two-responses.notes.md and preempts.notes.md
(weak-two new suits -370, 3m new suits -196, 3NT over 3M -124, the other
major over a weak two -108, 3S-4H/3H-4S -20). With the floors tuned up
(new suits 20+/17+, 3NT 18+, eight- and seven-card majors) the same rules
measured +344 (halves +305 / +39): the floors are kept at the common
values on Rick's ruling, and the follow-ups are fixed in the higher-level
rebalance.

## The other minor at the four level (grid round, 2026-12-02)

3♣–4♦: six diamonds, 19+ (the cheaper 3♦ is the natural force from 15). 3♦–4♣: six clubs, 17+. Both forcing; the preempter raises with three, else rebids his suit. Both rank ahead of the minor game.

## Vulnerable preempts on one top honour (2026-12-03)

**Finding.** A 10,000-board match against BEN (rusty-bidding-bot
`.rbb-cache/match/s6-dblfixb31756a-meanings-vs-ben-pavlicek-5000000-10k/`,
our 21GF-GIB card, which plays the default style) had 203 boards where
we passed in first or second seat (base.bid "No opening bid") and BEN
opened a weak two or a three-level preempt: −480 IMPs. What stopped
them: **vulnerable with less than a good suit** (two of A K Q, or three of
the top five) on 155 boards, −410 (126 two-level, 29 three-level); a
side four-card suit the style excludes on most of the rest (a side
diamond under the gib-shaped description, a side major beside a seven-card
minor); a seven-card suit BEN opens at the two level (13), 3♣ on six
clubs and four diamonds (11, the `bba` style's treatment), fewer than
4 HCP (13). Almost every vulnerable hand held exactly one of A K Q.

**Fix.** Vulnerable, a weak two (default, `bba` and `gib` styles) and a
three-level major preempt need a good suit **or one top honour with 6+
HCP**. 4-5 HCP with one honour still passes, a three-level minor keeps
the good suit, and `general.style = standard` keeps Rick's 2026-09-22
guidance unchanged. Rick approved fixing the passes (2026-12-03).

**Measured** on 100,000 random deals (Random_Pavlicek_21GF, NS 21GF-DEFAULT,
EW 21GF-GIB, `errors_diff.py`, base dd73167):

| Variant | Boards | VERDICT: actor's contract errors | halves | distance from par | actor doubling errors | side IMPs to actor |
|---|---|---|---|---|---|---|
| V1: vulnerable, one top honour (any HCP, all suits) | 2,022 | −104 | −161 / +57 | −1,368 | −242 | +2,097 |
| V2 (adopted): one top honour and 6+ HCP; minors at three keep a good suit | 1,475 | **+241** | +42 / +199 | −843 | −280 | +1,565 |

V1 lost on the 4-5 HCP weak twos in diamonds and hearts (2♦ −162, 2♥
−142 on the actor's contract errors) and on the three-level minors (−77);
the majors and the 6+ HCP hands gained. V2 drops those. The 10-HCP
hands that used to open one of the suit and now open a weak two gain
(+126, 217 boards). Distance from par and the opponents' errors move
the other way: the preempt makes the other side (our own engine)
misjudge, which the actor-only verdict does not count; the actor's own
doubling errors rise (−280) and are a question for the doubling work, not
for this call.

**Not changed** (left for Rick or other work): the 5♣/5♦ openings on
eight-card minors where BEN opens 4m (21 boards, −113 in the match):
21GF-GIB plays Namyats, so 4♣/4♦ are taken, and 21GF-DEFAULT has no
natural four-level minor opening at all; third-seat rows (base.bid,
another branch's work); side four-card suits; seven-card weak twos.

## A card setting: `preempts.vul_one_honour` (Rick, 2026-12-05)

Rick ruled (decisions group 3b) that the one-honour floor of 2026-12-03
is a card agreement, not the default: `preempts.vul_one_honour` (bool,
default **off**). Off, a vulnerable weak two and a vulnerable three-level
preempt need a good suit again (two of A K Q, or three of the top five),
as in the 2026-09-22 guidance; the default and textbook cards play that.
On, one of A K Q with 6+ HCP also does, in the weak twos (default, `bba`
and `gib` styles) and the three-level majors; a three-level minor keeps
the good suit and `general.style = standard` ignores the field. The field
is **on for the Brill, BEN and 21GF-GIB cards** (rusty-bidding-bot
`cards/json/`: `Brill.json`, and `21GF-GIB.json` and `BEN-GIB-BBO.json`,
the `.bbsa` cards as JSON with the field, since no `.bbsa` key carries
it). The rules read it as `vul1`, one more part in each one-honour
alternative (`(vul1, quality(x)>=fair, hcp>=6)`), so a card with it on
bids exactly as at bba8707.

A comparison that reads the cards from Practice-Bidding-Scenarios'
`bbsa/` (`rbb compare`, which imports the `.bbsa` and not our JSON) plays
21GF-GIB with the field off unless it is set:
`--set ew:preempts.vul_one_honour=true` for the random deals' East-West.

**Checked** (rbb e453958, against bba8707): `bid test` 3,840 cases pass.
100,000 random deals (Random_Pavlicek_21GF, NS 21GF-DEFAULT, EW 21GF-GIB
with `--set ew:preempts.vul_one_honour=true`): East-West makes no first
differing call; 729 boards change, every one at North-South's opening in
first to third seat, vulnerable, where bba8707 opened 2♦ (186), 2♥ (239),
2♠ (211), 3♥ (46) or 3♠ (47) and the default now passes or opens one.
Twenty-three preempt and weak-two scenarios (11,500 boards) with the field
on for both sides: identical; the 21GF-GIB and Brill cards
(`cards/json/`) bidding all four seats of the same deals: identical. The
10,000-board BEN match (Pavlicek from record 5,000,000, `card=21GF-GIB`
with meanings; run `vulpre-new-meanings-vs-ben-pavlicek-5000000-10k`):
every auction as in run `s8-open4bba8707` (−1.193 IMPs a board, the same).
Complexity: no rule, priority line or `|` alternative added (102 rules,
49 priority lines, 114 `|`); one `param` and 16 condition parts
(`vul1` in each one-honour alternative).

## Phase A: card fields read (2026-12-05)

The weak twos read `two_level.two_<suit>.min_hcp`, `max_hcp` and
`min_length` instead of the literals 4, 10 and 6 (Rick's "plays my card"
bug: a 5-11 card bid 4-10). The fields have no default, so an unset card
bids exactly as before; where a rule's own number differs (standard's 2♦
4-9, the Brill card's floor 5, third seat's top 9) it reads the same field
under its own param and default. The ace clause's 9 is the top less one;
the six-card suit is `min_length..6` (seven opens at three). Left literal:
the vul1 `hcp>=6` (that setting's own number), third seat's five-card
suit, the fourth-seat and three-level preempts. Changed on purpose: the
SAYC, Natural and Natural-4CM cards state 5-11 and now play it (no
`.bbsa` card maps these fields). `.test` cases at the end of preempts.test.

## Natural 4♣/4♦ without Namyats (Rick, 2026-12-04)

Rick: when the card does not play Namyats, 4♣/4♦ openings are natural
preempts. Before this the default cards had no four-level minor
opening: every eight-card minor opened at five (the `5C`/`5D` rules),
and 4m was opened only on the Brill card. Now, with
`bidding_conventions/namyats` off and not the Brill system:

- 4♣/4♦: exactly eight cards, 4-10 HCP, at most three cards in either
  major (as the 5m rules), first to third seat;
- 5♣/5♦: nine or more cards, the same strength (more distribution, one
  level more preemption; Brill's split, eight at four, nine at five);
- with Namyats on (21GF-GIB) nothing changes: 4♣/4♦ are the strong
  major preempts and an eight-card minor opens at five.

Not built: a seven-card minor with a void at four (Brill opens it;
SAYC does not mention it; the 3m rules keep it). An open question for
Rick.

Responder after 4m-(P) already had rules (2026-09-30 section): the
other major to play with six and 13+, game in the minor with three and
14+ (two and 17+), pass otherwise. Added: not vulnerable, four trumps
raise to five whatever the strength (twelve trumps; the preemptive
raise Rick asked for), not on the Brill card, where the test line
`4C P` with four small clubs and 9 HCP passes. Nothing else claims 4♣
over an opening (`rbb bid rules -a "4C P" --all`: Gerber's answers are
context-false; Namyats' relay needs the card field).

BEN evidence (10k boards against BEN, s7-preemptd093193, early-diffs;
the rules then at preempts:240/242): 21 boards where we opened 5m with
eight and BEN 4m ("8-9 cards, 4-10 HCP"), -113 IMPs to us. All 21 hands
had exactly eight cards; this change opens all of them at four.

Measurement (100k Random_Pavlicek_21GF, one binary, `--rules-at` the
fourth-seat commit against this one; `errors_diff.py`; runs in
`bcc-worktrees/open4-runs/`, c1.json -> c2.json): 92 boards change, all
NS (21GF-DEFAULT; EW's card plays Namyats). VERDICT, the preempting
side's contract errors: +85 IMPs (+0.92 a board), halves -11 / +96
(21 and 71 boards: they differ, the small half slightly negative).
By call and vulnerability, every cell gains: 5C->4C not vulnerable +27
on 28, vulnerable +5 on 18; 5D->4D not vulnerable +40 on 39, vulnerable
+13 on 7. Beside it: distance from par -55, side IMPs -148, the
preempting side's doubling errors -88, the opponents' +325 (they no
longer leave our 5m undoubled going down). Rick (2026-12-04): preempts
are judged on the preempting side's errors only, so a small gain.
Pairs as samples do not apply: only NS changes. Corpus tripwire:
Preempts, Preempt_Keycard and Slam_after_Preempt agree more with BBA
(75.9 -> 76.8%, 73.9 -> 75.0%, 76.8 -> 79.3%); errors against BBA
unchanged within 6 IMPs.

**Re-check, two pair samples (2026-12-05; parked).** Cherry-picked onto
bottom-review 98b6228 (branch `open-fourth-4m-rebased`). 100,000 random
deals, both runs with `--ew-set preempts.vul_one_honour=true --ew-set
bidding_conventions/namyats=false`, so both pairs play without Namyats
(runs in `bcc-worktrees/open4-runs2/`): 179 boards change, NS 92 and EW
87 by the side of the first differing call (every one 5m → 4m at the
opening). The actor's contract errors, p-weighted (default model):
NS **−26.5** (halves −25.3 / −1.3), EW **+57.5** (+27.8 / +29.7),
pooled +31.0. Taken as doubled (p = 1): NS +85 (the earlier figure,
reproduced), EW +167. Distance from par: NS −55, EW +25. By call and
vulnerability no cell pattern stands out (small cells, both signs). The
pairs disagree on the p-weighted verdict, so the adoption rule ("both
halves agree") is not met: **not adopted**. Tripwire (Preempts,
Preempt_Keycard, Slam_after_Preempt, 500 boards each): 99 boards,
−50.5 p-weighted (−10 at p = 1), agreement with BBA 78.4 → 77.2%. BEN
match (21GF-GIB plays Namyats): every auction as before. The
preemptive 4m–5m raise not vulnerable appeared on three boards of the
random set (EW raising), not measured on its own.

## Sources

- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- **Rick's rulings:** the opening guidelines (weak two 4-9 with six;
  looser third seat; no weak two in fourth seat; seven cards at the three
  level; third-seat four-card majors; the rule of 15 in fourth seat; 12
  total points for a one-level opening), 2026-09-22; a major weak two up
  to 10 HCP, 2026-09-23; the default opens weak twos as BBA does, with
  the previous default kept as the `standard` treatment, 2026-09-24;
  fourth-seat two-bids 12-15 total points ("would open 1x and rebid
  2x"), 2026-11-09; vulnerable weak twos and major preempts on one top
  honour with 6+ HCP, approved as a rule fix 2026-12-03 (the section of
  that date; standard practice varies, BEN opens these hands), made a
  card setting, off by default and on for the Brill, BEN and 21GF-GIB
  cards, 2026-12-05 (decisions group 3b; the section of that date).
- **Brill field PBNs** (`.rbb-cache/brill/`, 2026-10-22 to 11-08): the
  other entrants' openings on our fourth-seat hands, 2026-11-09.
- **Book practice:** the rule of 15 and the rule of 20 (measured and not
  adopted) are standard practice, not yet cited to a book or article.
- **BBA probes:** `rbb probe` with the opener's hand fixed, one feature at
  a time (2026-09-24, command lines and hands in the section); responder
  to a three-level preempt, `probes/preempt-resp-3S.toml` and
  `probes/preempt-resp-3C.toml` (2026-09-25); strong hands over 3♦ on
  the bare SAYC card, `probes/preempt-resp-3D-strong.toml` (2026-09-30).
- **Vanilla SAYC set:** BBA's calls after 3x-(P) and after 3m-4m
  (2026-09-30, section above).
- **BBA evidence:** Basic_Weak_2, Basic_What_To_Open and the Basic_*
  corpus (ten-counts, side majors, six-four minors).
- **Corpus measurements:** the opening rules, the rule of 20, the 10-HCP
  weak two, the side four-card major trial, the responder's pass, 3NT
  and 4M over a minor (2026-09-30), and the responder rules split
  on vulnerability.
- **Where we differ:** "Accepted differences from BBA", and the default's
  departures listed at the end of "BBA treatment".
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB (top 5,000 positions of 100,000 random deals), Rick 2026-11-25 (BIDDING-MODEL 3.6 and 4.3): the description rules in the section of that date above.
- Call grid, 2026-11-28 (rusty-bidding-bot branch `undefined-calls`): the holes; GIB's tree (3D-3S "twice rebiddable S, 16+ total points, forcing"; 3S-3NT "13+ HCP, 2- S, the side suits stopped"; 3S-4H "19+ total points") and Brill's rule sets ("Responses to 3Ma-PX: To play") for the meanings; thresholds by random deals.
- Call grid, 2026-11-27 (rusty-bidding-bot docs/reviews/2026-11-27-call-grid.md, branch `undefined-calls`): GIB's tree and Brill's named rule sets define the call; Rick, 2026-12-02: fill the basic holes before the rebalance.
- BEN match, 10,000 Pavlicek boards (rusty-bidding-bot `probes/tools/match.py`, run `s6-dblfixb31756a-meanings-vs-ben-pavlicek-5000000-10k`, 2026-12): the passes BEN opened, used to find the blocking condition only; the threshold is set by the 100,000 random deals at double dummy (section of 2026-12-03), not by BEN's calls.
- Natural 4♣/4♦ (Rick, 2026-12-04): SAYC (ACBL's Standard American
  Yellow Card, as summarised by Bridge Bum,
  https://www.bridgebum.com/sayc.php, read 2026-12-04): 4♣/4♦ "8-card
  suit, 5-11 HCP"; Richard Pavlicek, Lesson 8
  (https://www.rpbridge.net/1ta5.htm, read 2026-12-04): four of a suit
  or five of a minor "suggests an eight-card suit", about 8 HCP,
  typical figures, not absolute. Nine cards
  at the five level follows the Brill card (Brill /explain, 2026-10-15,
  above), not SAYC, which leaves 5m unsaid; our 4-10 HCP is the range
  the 4M and 5m preempts already used. The preemptive raise with four
  trumps not vulnerable is the total-tricks argument, standard practice,
  not yet cited.
