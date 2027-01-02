# new-minor-forcing (`new-minor-forcing.bid`): notes

After 1m-1M-1NT, two of the other minor asks: invitational or better,
responder's major (usually five) or both majors. Card field
`other_conventions.new_minor_forcing.play` (on in 21GF-DEFAULT, off in
Basic-Bridge). Cases: `new-minor-forcing.test`.

## Guidance

Rick (2026-09-22): New Minor Forcing is its own convention. Without it, the
same bid is natural and not forcing.

## Structure

Opener: three cards in responder's major first; after a 1♠ response four
hearts; else 2NT with 12-13 and 3NT with 14. Responder: with a fit 3M
invites, 4M is game; without one 2NT invites, 3NT is game; pass opener's
minimum 2NT with an invitation. NMF outranks a natural 2NT or 3NT.

## Gaps

- Opener's jump answers with a maximum and a fit (3M), and 2 of opener's
  minor as a minimum with five.
- Two-way NMF and NMF after a 2NT rebid (their own card fields).

## BBA treatment (2026-09-24)

No `bba` rules. On Basic_* uncontested NS under `--set general.style=bba`
no divergence after `1x P 1y P 1NT P` involves the new-minor ask (the
largest there are 1♦-1♠-1NT: BBA 2♠ where we pass, 3 of 44; BBA pass or
2♣ where we bid 2♣ or 2NT, 2 each), so there was nothing to model.

## For Rick: our NMF loses to no NMF by double dummy (2026-09-25)

With the module removed on the NMF cards, 2,415 boards change:
- distance from par +1,644;
- IMPs to the bidding side +1,891.

Where the difference comes from:
- **The fit found through NMF, then 4M, against a direct 3NT**
  (1D-1S-1NT-2C-2S-4S vs 3NT, and the heart versions): 3NT is better
  double dummy on these deals. Double dummy tends to favour 3NT over a
  5-3 or 4-4 major fit less than the table does, so part of this may
  be the yardstick.
- **Invitations:** NMF with 10-11, then opener's 2NT (minimum), and we
  pass. The natural 2NT invitation reaches 3NT more often, and makes it.
  Opener's NMF answer treats 12-13 as a minimum; accepting with 13
  might recover much of this.

Not changed: NMF is on these cards, and dropping a standard convention
on a double-dummy count is your call. Worth trying first: opener
accepts the NMF invitation with 13; responder with a 5-3 fit and a
flat hand bids 3NT rather than 4M (a known modern choice).

**Found (same day): a bug, not NMF.** After NMF, responder bid game or
invited "in the fit" whenever opener showed three cards. NMF promises
only four in responder's major, so four spades opposite three went to
4S on a 4-3 fit. A fit now needs five cards opposite three (or 4-4
where opener showed four hearts): +2,574 by distance, +2,850 to the
bidding side (1,468 boards). With the fix, NMF beats no NMF by 930
IMPs by distance (955 to the bidding side): the finding above was the
bug.

## The ask needs five of the major (2026-11-28)

2C/2D after 1m-1M-1NT claimed "5+ {M} or both majors" but showed only
`M>=4`, so it took every invitational or better hand with a four-card
major. Opener's 1NT denies four of responder's major (he would have
raised), so a four-card major has no fit to find: 2NT and 3NT describe
those hands. The ask now shows `M>=5 | (M is S, H>=4)`.

## NMF after a minor rebid (Rick, 2026-11-28)

Rick: "we should have a NMF treatment for 1D-1S-2D-2H, where 2H is
non-forcing, and 3C would be NMF. It's a problem in standard bidding
when opener rebids their minor and responder has a GF hand with no
clear direction... not playing that, you will still play a new suit as
forcing."

Card treatment `bidding_conventions/new_minor_forcing:after_minor_rebid`
(convention.toml, default on wherever NMF is played, so on every 21GF
card; off on the Brill card through `general.system=brill`, because
Brill's `/explain` reads 1C-1S-2C-2D as natural, "D>=4, hcp>=10, not
game"). After 1m-1M-2m:

- the new minor is artificial and game forcing: 1D-1M-2D-3C,
  1C-1M-2C-2D. It goes to hands without a clear call: five of the major,
  a fit for opener's minor, or an unbid suit unstopped. Balanced hands
  with stoppers bid 3NT; four spades after 1H bid the reverse 2S, which
  stays game forcing;
- a new suit below the major is natural, 4+ hearts with 5+ spades,
  6-12, not forcing: 1D-1S-2D-2H, 1C-1S-2C-2H. Opener passes, prefers
  2S with two or three spades, and with a maximum (14+) bids 3H with four
  hearts or 2NT without a fit;
- opener answers the ask: three of responder's major, four hearts after
  1S, notrump with the unbid suits stopped, else his minor again;
  responder bids 4M with a fit, else 3NT.

Without the treatment the new suit stays forcing one round
(responder-rebids.bid, rebids.bid), as before.

## 3NT with a known eight-card major fit (2026-12-06)

See responder-rebids.notes.md, the section of the same name: the 3NT here now leaves a known 8-card major fit to 4M (a long major opposite opener's known two).


## Walsh style: four spades behind 1m-1H-1NT (2026-12-07)

With `bidding_conventions/walsh:one_nt_hides_spades` on (off by default;
rebids.notes.md, "Walsh style"), opener's 1NT over 1H may hold four
spades. The ask then also takes four of each major (invitational or
better); opener answers 2S with four spades and at most two hearts
(three hearts still come first, 2H), and responder raises spades with
four (3S invites, 4S game: `S>=5 | (S>=4, partner.S.min>=4)`, which is
the old `S>=5` while the setting is off). Checkback, two-way NMF and XYZ
are not taught the spade answer yet. Standard practice for Walsh players
(the checkback finds the spade fit), not yet cited to a book.

## Total points and the vulnerable game: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 2): group 1's HCP-form bands here were tried on partner's total points (`strength(X, points)`) and, with that, on the vulnerable game threshold (`strength(X+25-game_points, points)` on the game cuts: game 24 at IMPs vulnerable). Measured on the two 100k random sets (MP, and rescored to IMPs for the vulnerable game), the actor's contract errors p-weighted. Not adopted; the family stays on HCP.

- Total points: offset 1 -25.6 IMPs on 24 boards (halves -1.4 / -24.3), offset 2 -20.5 on 24 (+0.9 / -21.3), as the NMF pilot (-25.6). It would have changed new-minor-forcing.test:10 (12 points opposite a 12-13 minimum with five clubs: Pass -> 3NT).
- With the vulnerable game (IMPs): offset 1 -35.6 on 108 boards (halves -14.7 / -20.9, agree), offset 2 -27.8 on 136 (-10.2 / -17.6, agree).
- The slam families (slam-entry, over-3nt, rkcb-1430) gained on total points and moved; the other group 1 families change no random board either way.

## After the answer: the slow calls (2026-12-13)

`when answered nmf` / `nmf_gf` are the minimum branch: 4H/4S gain
`!relay_interest(M) | !under_game(M)`, so a hand with slam interest does not
jump to game over the answer. `rules/slam/relay-continuations.bid` has the
slow call: 3H/3S with six cards when opener denied three (sets trump, game
forcing), 3M on opener's three cards after NMF (the NMF ask is only
invitational, so the game force is not set and slam-entry's "agrees" rule
does not fire), 3m on a known eight-card minor fit. Measurement and
decisions: `rules/slam/relay-continuations.notes.md`.

## Opener's 2D and responder's continuations (Rick, 2026-12-14)

Rick (2026-12-14, relayed): 1D-1H-1NT-2C-2D, opener's 2D denies three
hearts and four spades; after it 3H is game forcing with six hearts and
slam interest, 3D forcing diamond support, 3C natural and forcing, and
the structure matches the fourth suit's: 3M six and slam interest, 3m
support, 4M fast arrival (the minimum), then control bids or keycard.

- **Opener's 2D** was not in the module: 1D-1M-1NT-2C-2D was read as
  base.bid's "runout". It is now five diamonds, a minimum (12-13), no
  fit, after Todd ("New Minor Forcing Fundamentals", Adventures in
  Bridge #227: "2D 5-card D, minimum values"; "2NT 2-3-4-4 minimum";
  jumps to the three level show the maximum). The support answers rank
  above it, so it denies them. Four diamonds bid 2NT.
- **2M after the 2D is invitational** with six (Rick, 2026-12-14: weak
  hands with six sign off in 2M directly over 1NT, so after the ask 2M
  invites). Opener accepts with the top of his minimum (13: 4M on the
  six-two fit), else passes. (The first version, #290, made it a
  sign-off, derived from Todd's minimum 2D; Rick ruled otherwise.)
- **3C natural, game forcing** (five clubs beside the major) after 2D or
  2NT; 3D the same after 1C-1M-1NT-2D-2NT. Read ahead of
  relay-continuations' 3C (six clubs, slam interest). Opener bids 3NT.
- **3M, 3m, 4M** are the existing calls (relay-continuations.bid for the
  slow ones, `fit.bid` and this module for 4M); 4M is the minimum. Example
  hands: 12 HCP with six hearts bids 4H, 15 bids 3H, 10 signs off in 2H.
- **4S** after 1D-1H-1NT-2C-2D was read as "Game in the spade fit"
  (`fit.bid`, and this module's 4S): fixed with the fit the calls allow
  (fourth-suit-forcing.notes.md, same date). The fallback quantitative
  4NT now shows a balanced hand.
- Responder's invitational two-level calls and sign-offs elsewhere are
  unchanged.

**Measured (2026-12-14):** S-NMFX, 2,000 Pavlicek deals whose base
auction reaches the ask (fourth-suit-forcing.notes.md, same date, for
the method): 164 boards change, +32.0 IMPs (+0.19 per changed board,
+0.016 per board), halves -34.1 / +66.0, differ. Opener's 2D +23 (121
boards), opener's 3NT over the slow 3D +44 (12), over 3C -68 (9: after
the natural 3C, responder's 5-5 slam hands pass 3NT; open).

## Opener's 3D, and the raise of the natural 3m (Rick, 2026-12-14)

- **Opener's 3D** after 1D-1M-1NT-2C: five diamonds, a maximum (14), no
  fit (Todd: "3D 5-card D, usually 2-3-5-3, maximum values"). Opposite
  an invitation or better it is game, so it sets the game force; 3NT is
  now the maximum without five diamonds. Responder: 4M with six (the
  minimum, fast arrival), 3M with six and slam interest
  (relay-continuations.bid), 4D with three or more diamonds and slam
  interest (it sets the suit: control bids or keycard follow), 5D with
  four and shape and no interest, else 3NT. Responder's continuations
  are our structure, mirroring the fourth suit's; Todd lists only the
  answer.
- **Opener raises the natural 3C/3D** with four of the minor (4m, sets
  the suit) instead of bidding 3NT: after #290 the 5-5 slam hands passed
  3NT (S-NMFX -68 on 9 boards; 1D-1S-1NT-2C-2NT-3C, AK852.K9.9.AJT64
  opposite 97.T54.AKT2.KQ87, 6C cold). Responder then goes on with
  slam values, else 5m.

**Measured (2026-12-14)**, S-NMFX (2,000 Pavlicek deals reaching the ask;
fourth-suit-forcing.notes.md for the method), base d96517b against this
change, `errors_diff.py` VERDICT (actor's contract errors, p default):
101 boards change, +69.0 IMPs, +0.68 per changed board, +0.035 per
board, halves +41.0 / +28.0, agree. Opener's 3D +40 (76 boards), the
raise of the natural 3C +24 (17), 5 boards +5 after opener's 3NT. The
invitational 2M changed no board of the set. Losses remain where the
slam reached is not par (6C on 3NT+2 deals, 13 IMPs each).

## After #307: keycard with the fit, and the engine (2026-12-14)

#307 made 3M after opener's support NMF's invitation and removed the
slam-interest fit 3M. On S-SOLU (1,333 deals, responder 17-24, Soloway on)
4b6ec07 -> f4e3ac4 was -162.0 on 53 boards with the release engine (rbb
0.25.0, rule language 5), but -27.0 on 53 (halves agree) with rbb main
46d5824; S-SOLN -36.0 on 28. Nearly all of it is the slam-interest fit
hands now bidding 4M (3S -> 4S, 30 boards, -135 on the release engine):
the release engine never asks keycards after 1m-1S-1NT-NMF-2S (it bids
4S with 18-21 HCP), the main engine does (rkcb-1430's ask on the public
fit). Not fit.bid leaving the auction.

- **Keycard written in NMF**: after opener's support answer, 4NT asks
  keycards in the major with a known eight-card fit and slam values,
  hearts and spades. It covers the fit only responder sees (4-4 hearts
  after 1S-...-2H; S-SOLU board 111, AK974.QJ82.AK.J8, 6H cold), which
  rkcb-1430 does not, and makes the release engine ask after 2S.
  new-minor-forcing.test's "18 with the spade fit: keycard" now passes on
  both engines (it failed on 0.25.0).
- **Tried: a control bid as the slow slam call with the fit** (the
  cheapest control at the three level and up sets the major): S-NMFX
  -164.0 on 370 boards (halves agree), S-SOLU -11, S-SOLN -29 on the main
  engine; the 3H control under spades collided with NMF's own 3H (six
  hearts) and ended in 5H. Not adopted.

Measured (base 88bbc25 against this change, errors, actor, p default):
main engine S-SOLU +13.0 on 1 board, S-SOLN, S-NMFX, S-FSFX no change;
release engine S-SOLU +148.0 on 29 boards (+5.10 per changed board, +0.111
per board, halves +67.0 / +81.0, agree), S-SOLN -11.1 on 6 (-1.84, -0.017
per board, halves -14.1 / +3.0, differ). Left on the main engine: S-SOLU
-27 and S-SOLN -36 from #307 (15-16 hands keycarding or jumping to 4S
where the slow 3S found the right level), small and mixed.


## After 1H-1S-1NT (2026-12-14)

The one-level slam classification (slam-entry.notes.md) put 104 IMPs on major fits that ended in 3NT; most were 1H-1S-1NT-3NT with five spades and slam values (S-SOLU 869, 535, 1307; S-SOLN 352): the module only played after minor openings, so opener's three spades were never found. 2C now asks after 1H-1S-1NT as well (five or more spades, invitational or better; Todd, "New Minor Forcing Fundamentals", Adventures in Bridge #227: NMF after a one-level opening and a 1NT rebid), and the weak natural 2C (four clubs, five spades) gives way when the card plays NMF; a weak 5-5 passes 1NT. After the answer the module's keycard ask and game calls take over. No fast-arrival top was added to responder's 3NT: the ask outranks it for these hands.

Measured against #314 (pack 038d1ba rules), actor's contract errors, p default: S-SOLN +10.0 on 7 (halves +11.0 / -1.0, differ), S-SOLU +11.0 on 10 (-8.0 / +19.0, differ), S-OL12 0.0 on 1, tripwire `compare --limit 50` **+51.0 on 15 (+23.0 / +28.0, agree)**. bid test passes with three new cases.

## The ask's floor: one measure with the follow-ups (2026-12-25)

The 2026-12-24 KK-vs-2/1 match had 12 no-rule passes after 1m-1M-1NT-2m-2M:
NMF bid with 7-9 HCP (8-10 total points), then no call over opener's
three-card answer. The ask read `strength>=invite`, partner at his likely
top (8 total points opposite a 1NT up to 14 and more), while the
continuations (3M invites, 2NT invites) read his 1NT at the nominal 12
(`t_nt_rebid_floor`), where an invitation is 11. The ask now reads him the
same way, so the ask, the natural 2NT and the continuations share one
floor: 11 total points (all three asks: 1C-1M-1NT-2D, 1D-1M-1NT-2C,
1H-1S-1NT-2C). Weaker hands pass 1NT or sign off.

Rick asked (2026-12-25) whether NMF has different ranges by the level of
opener's rebid. It does, by the card field: after a 1NT rebid the ask is
invitational or better (now 11+ total points, forcing one round); after a
minor rebid (1m-1M-2m, `after_minor_rebid`, on in 21GF-DEFAULT) it is game
forcing (13+ total points, `nmf_gf`). Off on the Brill card (Brill plays
1C-1S-2C-2D natural). Invitational or better after 1NT is Todd's (Sources).

## Sources

- **The convention:** New Minor Forcing after 1m-1M-1NT. Standard
  practice, not yet cited to a book or article.
- **Rick's rulings:** NMF is its own convention; without it the same bid
  is natural and not forcing (2026-09-22).
- **BBA evidence:** Basic_* under `--set general.style=bba` showed no
  divergence involving the ask, so there are no `bba` rules (2026-09-24).
  No `probes/*.toml` spec yet.
- **Corpus measurements:** the removal screen and the 4-3 fit bug
  (2026-09-25): with the fix, NMF beats no NMF by 930 IMPs by distance.
- **Where we differ:** none recorded from BBA. Suggestions not yet tried
  (opener accepting with 13, 3NT with a flat 5-3) are in "For Rick".
- **Rick's rulings (2026-11-28):** NMF after a minor rebid (quoted in
  the section above); the ask needs what it claims. Brill's reading of
  1C-1S-2C-2D: `/explain` cache, 2026-11-28.
- Rick, 2026-12-06 (through the measurement session): fix the rules that bid 3NT with a known 8-card major fit; source rusty-bidding-bot 40a8e5c, docs/reviews/2026-12-06-sim-offline-check.md; measured on 100,000 random deals and the BEN match ("3NT with a known eight-card major fit" above, responder-rebids.notes.md).
- Walsh-style spade answer (2026-12-07): standard practice, not yet cited; measured with the setting in rebids.notes.md.
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
- **After the answer (2026-12-13):** `docs/strong-one-level-path.md`; Larry Cohen, "Two-Way New Minor Forcing" (2D the game force for game or slam hands), Bridge Bum "New Minor Forcing" (game-forcing hands jump after the answer); relay-continuations.notes.md.
- **Opener's 2D and the continuations (2026-12-14):** Rick's ruling relayed by the controller; Robert S. Todd, "New Minor Forcing Fundamentals", Adventures in Bridge, This Week in Bridge #227, https://www.advinbridge.com/this-week-in-bridge/227 (opener's answers by shape and strength; NMF then a minor raise as a slam try). Opener's 2D and 3D (five diamonds, minimum / maximum) are Todd's. Rick, 2026-12-14 (relayed): responder's 2M after opener's 2D is invitational; weak hands with six sign off directly over 1NT. Responder's continuations after opener's 3D and opener's raise of the natural 3m are our structure, not cited.
- 2026-12-25: the ask's floor at the follow-ups' measure; the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`, item 14). Standard practice (invitational or better, Todd), the 11 is our own cut.

## After their one-level heart overcall (Rick, 2027-01-01)

Brill daily, IMP board 3: 1C (1H) 1S (P) 1NT (P) 2D had no rule, so
South read nothing and passed a forcing call. Brill's 2D is New Minor
Forcing there and its South answers 2S. Now `after 1C (1H) 1S (P) 1N (P)`
and `after 1D (1H) 1S (P) 1N (P)` ask as uncontested (five spades,
invitational or better, the same floor; forcing one round), and the
generic answers (`when asked nmf`) and responder's follow-ups apply.
After 1C (1D) the two of diamonds is their suit (a cue bid), so not
covered; 1C (1D) 1S/1H and the other minor rebids are left. Card field:
`after_1nt_rebid` (as before; Brill-GIB-BBO, 21GF-DEFAULT and 21GF-GIB
play it).

Our answer with South's AQ9.K876.K83.J54 (13 HCP): 2S, three spades, the
same as uncontested (the answer shows no minimum or maximum split for a
three-card fit: only the no-fit answers split at `shown.hcp.max`). Rick
would answer 3S, three spades and a maximum. Not changed (a range): a
question for Rick: should the three-card answers jump with a maximum
(1NT range 12-14: 14? 13-14?) as Rick's 2026-12-25 "answers by level"
suggests? Local Brill asked as North with the board's hand answered 3NT
where the table's Brill bid 2D, so the local image may differ from the
table's; South's 2S was confirmed on the same auction.

**Sources:** Rick 2027-01-01; Brill local /bid probes 2027-01-01 (South:
2S); Brill IMP daily 2027-01-01 board 3.
