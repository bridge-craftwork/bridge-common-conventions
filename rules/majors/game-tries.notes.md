# game-tries (`game-tries.bid`): notes

Game tries after 1M-2M, uncontested. Cases: `game-tries.test`.

## What the card says

| Field | `.bbsa` key | Meaning here |
|---|---|---|
| `other_conventions.two_way_game_tries.play` | `Two way game tries` | GIB's two-way tries |
| `other_conventions.help_suit_game_tries.play` | none | a new suit is a help-suit try |

21GF-GIB (the EW card of nearly every scenario) and 21GF-PolishTwoSuiters
set `Two way game tries`, so the tries fire across the corpus.

## The structure (2026-10-05)

- Range 17-18 support points with 14+ HCP: the 3M invitation's range in
  rebids.bid. BBA passes 15 HCP with a singleton opposite a raise
  (Two-Way_Game_Try), and a singleton honour counts twice in tp.
- Two-way: the step (1♥-2♥-2♠, 1♠-2♠-2NT) shows a void or a small
  singleton (not K, Q or J) in a side suit. Responder declines (3M) with
  6 or less, accepts with 10, and asks with the next step otherwise;
  opener names the short suit, or bids 3M when it is a step suit (spades
  over 1♥, clubs over 1♠); responder bids game without a K, Q or J
  there. Any other suit below 3M is a long-suit try: three or more with
  an honour (GIB: "at least a 3-card suit with some honors"); over 1♥,
  2NT is the spade try and needs four spades with the ace or K-Q. BBA
  bids 2NT with such spades ahead of the short-suit try (AK62.KJT42.KT4.2,
  AJ98.AQT82.AT3.6) and the short-suit try with QJ86 or KT32.
- Help-suit (without two-way): a new suit below 3M with three or more
  cards and two or three losers.
- Responder accepts a long- or help-suit try with at most one loser in
  the suit or four of them, or the top of the raise (10), or 8+ with the
  ace or king there.
- Priorities 13-15, above the control bids (slam/control-bids.bid, 12):
  over a single raise a new suit is a game try and partner must read it
  so. The other way round, opener with 20+ who makes a control bid in the
  step suit (2♠ over 1♥-2♥) is read as the short-suit try (Benjamin_2D
  49): rare, left.
- base/game-force.bid: responder's third bid at the three level forced
  to game; three of the agreed suit is now excluded (the sign-off after
  the shortness exchange, 1♠-2♠-2NT-3♣-3♦-3♠).

## BBA

In Two-Way_Game_Try and Help_Suit_Game_Try (21GF-GIB both sides) BBA
always asks after the short-suit try, and invites only from 16 HCP. It
tries less often than we do with 17-18 support points and a singleton.

## The long hand counts its own points (Rick, 2026-11-25)

Rick (2026-11-25): support points (HCP plus shortness) belong to the hand with the shorter trumps, the one raising; the hand with the long trumps counts its own points, HCP plus length (`hcp+length_points`, the engine's "decl"). The long trump hand counting support points "isn't normally done" (engine repo docs/BIDDING-MODEL.md, 3.3).

`try_values` is now 16-17 HCP plus length (was 17-18 support points),
the invitational band of rebids.bid's ladder after 1M-2M (GIB: 16-17
for 3M and the tries, 17-18 for its shortness try). Tests moved: AK62.
KJT42.KT4.2 (14 HCP, a singleton) passes 1♥-2♥ instead of 2NT;
AQT65.KQ76.K.Q72 tries 3♣ instead of bidding 4♠; AQJ74.KQ5.K83.Q2 and
AQJ74.AK5.983.K2 (17 HCP, 18) bid 4♠, and 16-HCP versions of them keep
testing the help-suit try. KQJ96.Q62.AT95.K now tries 3♦, not 3♥: both
long-suit tries qualify and the count change moved a descriptiveness tie
between them (open question: should the cheaper or the weaker suit be
preferred explicitly?).

## The cheapest try first; responder shows help higher (Rick, 2026-11-26)

Rick (2026-11-26): when opener needs help in more than one suit, he
tries in the lowest-ranking one, since a responder with no help there
can still show help in a higher suit by bidding it, as long as it is
below three of the trump suit.

- Opener: a help-suit try (`first_help`) or a two-way long-suit try
  (`first_long`) in x shows that no cheaper suit qualifies: over 1♥, 2♠
  before 3♣ before 3♦; over 1♠, 3♣ before 3♦ before 3♥. This settles
  the open question above (KQJ96.Q62.AT95.K tries 3♦, the cheaper,
  whatever descriptiveness says).
- Responder, after a long- or help-suit try in x, with no help there
  (three or more cards without the ace or king), the middle of the raise
  (8-9 support points) and help in a higher suit y below 3M: 3y (`sets
  ask=help_shown(y)`). With 10+ he still accepts, with 7- declines.
- Opener after 3y: 4M when y needed help too, or with 17 (the top of
  the try); else 3M, which responder passes.
- `helps(x)` was misparenthesised (`,` binds looser than `|`): it read
  "four cards with an honour" only, so a singleton, A-K-x or K-Q-x in
  the try suit was not help. Fixed to what its comment says: at most one
  loser (a singleton or void, Ax/Kx, two of the top three), or four
  cards with an honour. Responder now accepts more tries.
- GIB's tree (1♠-2♠-3♣, 1♥-2♥-3♣) has only 3M and 4M for responder; the
  counter-try is ours.

Cases: the 2026-11-26 block at the end of game-tries.test.

## Over their double of the raise (2026-12-02, brill-conv)

The tries keep their meaning after 1M-P-2M-X (Brill's "TwoWayGameTryHearts" and "...Spades" read the same calls there). The Brill problem boards had partner's help-suit try after (X) answered as a control bid. This applies on every card that plays the tries.

## Thresholds moved (rebalance step 2, 2026-12-02)
Opener tries with 16 and bids game with 17 (was 16-17 and 18); responder accepts a try from 9 support points, or 7 with help in the try suit (was 10 and 8), and asks where the shortness is with 7-8. On the 100k random deals responder with 7-8 opposite a try reached game 9-16% of the time while game was worth about +1 IMP a board at double dummy. Measured in rebids.notes.md, "Game thresholds" (V3: +28 IMPs over the opener change alone).

## A new suit after the raise is a try, not a control bid (Rick, 2026-12-21)

1H-2H-2S, 1H-2H-3C and the spade equivalents are help-suit tries, never
control bids: control bidding starts at the 3 level and only in a game
force (control-bids.notes.md, same date). The control-bid rules no longer
make or read a new suit over a single raise at the 2 or 3 level; these
tries own it. Cases: `game-tries.test` (1H-2H-3C). Since the later rulings of the day:
the help-suit try is on by default on every card, and 1x-1M-2M-new suit
by responder is a try too (opener answers 4M with help or 14+ support
points, else 3M); with the slam route (control-bids.notes.md). Ordinary
rebids tests that passed or invited now show the try.

## The slam try, and a minor first suit (Rick, 2026-12-21)

A try in opener's first suit is allowed when it is a minor (1D-1S-2S-3D),
not in a major. The captain with slam interest tries the cheapest side
suit he cannot control, whatever he holds there, and goes on to 4NT over
either answer while the survey says slam (`slam_help_try`). Cases at the
end of `game-tries.test`; measurement in control-bids.notes.md.

## The try suit and the answers (Rick, 2026-12-21)

A help-suit try shows 3+ cards with exactly one of A, K, Q (bridgebum,
below), and is answered by losers in the suit: up to one loser accepts, two
accept except at the bottom of the raise, three only at the top
(control-bids.notes.md has the measurement). A doubleton is never the try
suit.

## Try before asking; the decline stops slam; no ask with a void (Rick, 2026-12-22)

On the help-suit-try set (CSel) ten boards that stopped in 4M under the
old rules bid a failing slam after the try change (232, 446, 490, 524,
891, 1205, 1331, 1769, 2295, 2789): in each the missing ace sat in a side
suit nobody controlled. Rick's rulings:

1. The captain with an uncontrolled side suit makes the slam try in it
   before any keycard ask ("at least try 3D"), and for the slam use the
   suit may be a doubleton (65, QJ): `slam_help_try` now takes `x>=2`.
   The game-try use keeps 3+ cards with one top honour (`needs_help`).
   A minor first suit of opener's is still a try suit, his major not.
2. Partner's decline says the suit is open: slam stops at game (the
   4NT over the decline is gone; "Game anyway" bids 4M). Over the
   acceptance the captain asks while the survey still says slam.
3. A hand with a void rarely asks 4NT (`no_void`, slam-entry.bid): the
   answer cannot say whether partner's keycard is the ace wasted in the
   void. Here and in rkcb-1430.bid's captain ask. Narrowed by the
   measurement below to a void in a suit partner has shown four or more
   of (a decision for Rick to confirm).

The slam try's own floor (16) counts by role (Rick 2026-12-12, slam
primitive by role): the long-trump hand HCP plus length, never
shortness; until now `tp(M)` counted South's void on board 232 as 5
points (19 instead of 16). The survey itself was never role-blind (the
counter deals partner's cards; the table uses length points for the
long hand).

Measured 2026-12-23 against pack main 878e140e with `--rules-at`, rbb
slam-make-rate binary (counter odds, played make rates), the actor's
contract errors, p default (errors_diff.py), on the four help-suit-try
sets of hsgt-runs (GT1, GT2, HSel 2,000 boards each; CSel 2,832):

| arm | GT1 | GT2 | HSel | CSel |
|---|---|---|---|---|
| rule 1 alone | 0 | 0 (2 bds) | 0 | +1 (+49 / -48) |
| rules 1 + 2, any void | -31 (-17 / -14) | -34 (-29 / -5) | -20 (0 / -20) | -256 (-132 / -125) |
| rules 1 + 2, void in his 3+ suit | 0 | -39 (-25 / -14) | 0 | -95 (-19 / -76) |
| rules 1 + 2, void in his 4+ suit (adopted) | 0 | 0 (2 bds) | 0 | -12 (+36 / -48) |

Rule 2 as first written (any void) gave up made slams everywhere: the
captain with a void has no other way forward over a single or limit
raise (no control bids there, no Exclusion on the card), so he bid
game. Narrowed to a void in a suit partner has shown four or more of
(his ace most likely there, and wasted), it costs nothing measurable.
Of the ten boards, 446 and 490 (rule 1) and 1205 (rule 2) now stop in
game; 232 still goes down (the void faces 1D, three cards shown); 524,
891, 1331, 1769, 2295 and 2789 go down after an acceptance made at the
top of the raise without help (Qx, QJx, Tx): the acceptance cannot tell
help from a maximum. New losses on CSel: 1408 and 147 (void in his 1H,
slam made), 2303 and 2453 (declined, slam made), 1813 and 929 (the
survey no longer asks after the acceptance). Tripwire (`compare --limit
50`, 17,205 boards): two boards changed, -24 (one half): Rabbis_Rule 30
on the Basic-Bridge card, where the keycard ask after the try was passed
out (the card plays plain Blackwood: the ask now needs RKCB on the card,
else blackwood.bid's own 4NT asks; fixed after the run), and
Soloway_Jump_Shift_Type-1 12 (21GF-SPECIALS2, Exclusion on the card): the
void hand now tries 3D (JT open) and reaches 6S where Exclusion reached a
making 7S. Before/after page:
rusty-bidding-bot `.rbb-cache/hsgt-examples/2026-12-22/slam-try-fix-before-after.html`.

## Sources

- BBO, "GIB system notes", Two-way Game Try,
  https://www.bridgebase.com/doc/gib_system_notes.php#Two-way_Game_Try
  (the step, the ask, "bids his major if the short suit is one of the
  step suits", long-suit tries, 3M general).
- Bridge Bum, "Help Suit Game Try",
  https://www.bridgebum.com/help_suit_game_try.php.
- Responder's thresholds (6 / 10, wasted K-Q-J): standard practice, not
  yet cited.
- **Rick, 2026-11-26**: the cheapest help-suit try first, responder
  showing help in a higher suit below 3M. The counter-try's 8-9 band
  and opener's answer are ours (standard practice, not yet cited).
- **Rick, 2026-11-25**: the long-trump hand counts HCP plus length, never support points (engine repo docs/BIDDING-MODEL.md 3.3); GIB's bidding tree (`probes/tools/gib_tree.py show`, engine repo) for the ranges it states.
- Brill's `/explain` (brillservice.aalborgdata.dk, cached in rusty-bidding-bot `.rbb-cache/brill-service/explain/`), fetched 2026-12-02 for the brill-conv branch; Rick 2026-11-28: the Brill card follows Brill (grid fill-in decisions); docs/reviews/2026-11-27-call-grid.md and 2026-11-27-brill-gaps.md in rusty-bidding-bot.
- Rebalance step 2 (2026-12-02): 100k random deals, rebids.notes.md "Game thresholds".
- **Control bids vs tries (2026-12-21):** Rick's ruling of that day;
  `control-bids.notes.md` for the measurement.
- **Try suit and answers (2026-12-21):** Rick's ruling of that day; bridgebum.com,
  "Help Suit Game Try" (cited, not copied); the answers' bottom and top are ours.
- **Try before asking, decline stops slam, no ask with a void
  (2026-12-22):** Rick's rulings of that day; measurement above.
