# Mini-Roman 2♦: notes

## Decisions

- 11-15 HCP, 4-4-4-1 (any singleton) or 5-4-4-0 with the five in a
  minor; seats 1-4. A five-card major opens 1M. The Maxi half (19+,
  PBS `Mini-Maxi_Roman_2D`) is not written: the card has only
  `two_level.mini_roman.play`, and Maxi changes every response
  (responder may not pass 2♦).
- Spades are not guaranteed (the source lists that as a partnership
  choice; the PBS scenario deals only hands with four spades).
- Responder: pass with five diamonds and up to 10; 2♥ / 2♠ / 3♣ to play
  with a weak hand and four (clubs five); opener passes or, short there,
  bids his next four-card suit up the line. 2NT (11+, game forcing) asks
  for the short suit; responder then bids 4M with four, 3NT with the short
  suit stopped, else five of a minor. 3♥/3♠ invitational with five,
  4♥/4♠ to play with six.

## PBS (compare Mini-Maxi_Roman_2D --limit 50 --set ...mini_roman=true, 2026-10-05)

- BBA does not play Mini-Roman (`bba-works: false`; it opens these hands
  1♣/1♦), so the divergences at the opening (42 of 50) are expected.
- Passing 2♦ with five diamonds can leave a 5-0/5-1 fit when opener is
  short in diamonds (one board); the source's choice is kept.
- Weak responses can end in a 4-3 or 4-2 fit after opener's correction
  (inherent in the convention).
- Over 2♦ (X) 2♥ P 2♠ the doubler's side has no rule (competitive area).

## Open questions (decision taken)

- Maxi-Roman (19+) as part of the same 2♦: needs a card field. Not written.
- Four spades required? We take any 4-4-4-1.
- Over their overcall (2026-10-05, written from the self A/B, standard
  practice not yet cited): responder 3NT with a stopper, 4M with five
  (four over their other major), else a values double; opener defends
  with three of their suit, else bids his cheapest four-card suit.
- Left, for Rick (self A/B, below): a slam try after the 2NT ask (16+
  and a fit signs off in game now), responder's pass of 2♦ with five
  diamonds and 9-10, and whether the scenario's deals (all 11-15
  three-suiters) are the fair field for Mini-Roman against the weak 2♦.

## Self A/B (2026-10-05)

BBA does not play it, so it is judged against ourselves (CLAUDE.md,
"Pace"): the same deals with the card field off and on, every board,
`probes/tools/self_ab.py --batch probes/self-ab.toml --only
mini-roman-vs-weak-2d`. IMPs by the errors yardstick, positive when the
convention makes fewer; "actor" is the side that made the first
differing call. Against the card's weak 2♦, Mini-Maxi_Roman_2D: 416
boards changed. First -359 to the actor (z -3.3), part of it responder
passing every overcall of the 2♦ (13 HCP and a fit included). Fixed:
responder's game calls and a values double over their overcall, opener's
answer to the double, responder's game. After: 415 changed (56 without
par); actor contract -282, doubling -6; other side contract -59,
doubling -250; double-dummy +20; halves -146/-142 (z -2.7): loses. What
is left is the structure itself on these deals (11-15 three-suiters
opened at two instead of one): the weak 2♥ pass-or-correct (-71 on 67),
the pass of 2♦ with five diamonds up to 10 (-44 on 40), and no slam try
after the 2NT ask (responder signs off in 4M with 16 and a fit: 6♠
missed three times). Questions for Rick above.

## Rowberg treatment (card setting `rowberg`, default off; Rick 2026-12-14)

Rick confirmed the basic responder list after 2D P 2NT P 3x P is right for
the basic system; his partnership's slam structure is a setting on top
(`bidding_conventions/mini_roman_2d:rowberg`; no `.bbsa` key known, unmapped).
His definition, verbatim:

> Open 2D with 4441 or 5440 distribution with 11-15 HCP, no 5 card major.
> Weak responses are pass, 2H, 2S or 3C as opener can pass or correct to
> next suit up. Response of 2NT asks for shortness and subsequent bid by
> responder below game is invitational while rebidding short suit shows
> slam interest. Initial responses of 3D, 3H or 3S are invitational with a
> long suit. Be cautious using this with spade shortness and low HCP. Slam
> oriented bids...2D 2NT 3x 4C .... relay to 4D....next bid is game with
> mild slam interest (like quantitative, opener can pass or answer 1430)
> while 2D 2NT 3x 4D is a relay to 4H, responder passes or corrects, no
> slam interest and 2D 2NT 3x 4H/4S/4NT is RKCB 1430 in suit 1,2 or 3.
> With interference after 2NT..3 bid or x shows shortness, 3NT shows
> stopper, top of range and shortness below opponent's suit, all other
> hands pass.

Against the basic module (nothing in the basic behaviour changed):

- Agrees: 11-15 HCP; 4441 and 5440 (the basic `three_suiter` allows no
  five-card major); weak pass / 2H / 2S / 3C with opener passing or
  correcting up the line; 2NT asks the short suit; 3H/3S invitational with a
  long suit.
- **Contradicts:** the basic 2NT is game forcing (11+, `forcing=game`) and
  responder goes to game at once; Rick's is not forcing and a bid below game
  invites. Under the setting 2NT sets `forcing=round`.
- **Missing in basic:** the initial 3D invitation (basic passes diamonds);
  the caution about spade shortness with low HCP.

What the setting adds, after 2D P 2NT P 3x (x the short suit):

1. Invitations 3H / 3S (four or more, 11-12 HCP, the suit above x; 3NT, 4M
   and the rest are game); opener bids game with 12-15, else passes. The
   direct 4M placement of the basic list needs 13+ under the setting; 3NT and
   five of a minor stay as basic (first measurement: passing 11-12 hands
   without an invitation lost 33 IMPs on 10 boards).
2. 4C relay to 4D (16-17, mild slam interest); responder's next bid is 4H/4S
   with four (a keycard ask) or five of a minor; opener passes with 11-13,
   answers 1430 (rkcb-1430 answers) with 14-15, bids six over a minor game.
3. 4D relay to 4H (13-15 with a four-card major, no slam interest);
   responder passes with hearts (not when x is hearts), corrects to 4S or five of a minor.
4. 4H / 4S / 4NT are RKCB 1430 in opener's three long suits, counted from
   the lowest to the highest and skipping x (Rick 2026-12-14); trump is set to
   that suit and rkcb-1430 answers. Responder needs three in the suit and 18+.
5. Interference (3y over 2NT): opener's 3z with z above y shows z short, X
   shows y short, 3NT needs a stopper, 14-15 and shortness below y (a suit he
   could not show), else pass. Doubles of 2NT are not handled (the basic
   answers apply).

Decisions (Rick confirmed the first two 2026-12-14):

- Rick 2026-12-14: the HCP bands stand (invite 11-12, 4D relay 13-15, 4C relay 16-17, keycard ask 18+). The first cut was 13-14 / 15-16 / 17+, which lost 307 IMPs on the scenario, see the measurement;
  keycard suit needs three cards.
- Rick 2026-12-14: "rebidding the short suit shows slam interest" is deliberately NOT built; leave it off. Every 4-level bid that
  could rebid x (4C, 4D, 4H, 4S) is already one of the slam bids above; the 4C relay when x is clubs is that rebid, and no separate rule is added.
- 16-17 hands without a four-card suit other than x bid the basic 3NT;
  13-15 hands with no major bid the basic 3NT / five of a minor.
- Not written: 3D invitational first response, the spade-shortness caution.

Tests: `mini-roman-rowberg.test` (every branch with the setting on, and four
cases with it off; the off cases were run against the pre-change pack too and
agree).

## Rowberg self A/B (2026-12-14)

`probes/tools/self_ab.py`, base `mini_roman_2d=true`, variant plus
`mini_roman_2d:rowberg=true`, judged on the actor's contract errors (p
default, positive = fewer), halves even/odd of the boards.

- **Strong-responder set** (`MiniRomanStrong`): 2000 deals from a dealer
  script (the scenario's opener: 4441 or 5440 with no five-card major,
  short suit without an honour, 11-15 HCP; north 13+ HCP; seed 7; vul none;
  script and PBN not committed). VERDICT +522.6 IMPs on 1058 changed boards
  (+0.49 a changed board, +0.26 a board of the 2000); halves +299.8 /
  +222.8, agree. The p = 1 figure is +500 (halves +292 / +208); the doubling
  errors of the other side -78.
- **Scenario set** (`Mini-Maxi_Roman_2D`, 500 boards, random responder):
  VERDICT +26.4 IMPs on 51 changed boards (+0.52 a changed board, +0.05 a
  board of the 500); halves +16.3 / +10.1, agree.

The first cuts lost on the scenario set (-307, then -56): the 4D relay
passed 4H opposite a heart singleton; the bands were too low (4C relay
at 15-16 over 3NT); responder's 3NT/five-of-a-minor were gated off for
11-12; a quantitative 4NT beyond game (not in the definition: it asks for a
game bid) lost on the 16-17 hands; and after a double of the 2D the basic
placement has no patterns, so the Rowberg ask (not forcing) let responder
pass opener's answer. Fixed: the 4C relay is followed by 4M (1430 ask) or
five of a minor (opener passes or bids six), the X auctions place the
contract directly, opener accepts an invitation with 12+ (the fit is known),
3NT and five of a minor stay as basic. What is left in the losing groups is
the definition: an 11-12 hand with a major invites instead of bidding game
(it goes down when opener has 11-12 and the fit does not play), and the
4C relay over 3NT with a hand where 3NT would play. Judgment, not bugs.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 4 cuts under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.


## The answers carry the three-suiter's shape (Rick, 2026-12-15)

The KK reveal inventory found that after 2D the engine knew only 11-15 HCP,
and after 2NT-3H (short hearts) the other three suits read 2-8, not 4-5: the
shape is a disjunction (`three_suiter`) and the engine keeps a disjunction
only as far as it can write per-suit ranges. Approved by Rick, 2026-12-15:

- The opening now also says S<=4, H<=4, D<=5, C<=5 (a five-card major opens
  1M; the five of a 5-4-4-0 is a minor). After 2D: spades and hearts 0-4,
  diamonds and clubs 0-5.
- Each answer names the short suit x as 0-1 and the other three suits 4-5
  (4-4-4-1 or 5-4-4-0). After 2NT-3H: spades 4-5, hearts 0-1, diamonds 4-5,
  clubs 4-5; before, 2-8 each. The answers are shared by the Rowberg
  treatment, so the reading is the same with it on and off (checked both
  ways with `explain-auction`).
- No shape is lost: a void still shows as 0 of x, and the five-card minor is
  inside 4-5.

## Sources

- ACBL Unit 390 (Simon), "Mini-Roman",
  https://www.acblunit390.org/Simon/mini-roman.htm: range, shapes, pass,
  2♥/2♠ weak, 2NT asks the singleton.
- The up-the-line correction from a singleton, the invitational 3M and
  the placement after the ask: standard practice, not yet cited.
- PBS `btn/Mini-Maxi_Roman_2D.btn`.
- Rick 2026-12-14, Rowberg treatment (his wording above; the keycard-suit
  reading "suit 1, 2 or 3 = opener's long suits, lowest to highest, skipping
  the short suit" is his confirmation the same day). The HCP bands, the
  five-of-a-minor game and six, and the correction rules after
  4D-4H are ours, standard practice not yet cited. Rick 2026-12-14
  confirmed the HCP bands (invite 11-12, 4D relay 13-15, 4C relay 16-17,
  keycard ask 18+) and that "rebidding the short suit shows slam interest"
  is deliberately not built.
- Rick, 2026-12-15 (approved): the answers' per-suit ranges (above); gap found by the KK reveal inventory (rusty-bidding-bot docs/slam-reveal-inventory.md, 2026-12-15, sections 2d and 2e).
