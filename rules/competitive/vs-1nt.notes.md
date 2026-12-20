# Defences to their 1NT (`vs-1nt.bid`): notes

The shared part of the defences to the opponents' 1NT opening: the
three-level preempts, the pass, and the answers every defence uses
(partner has both majors, a major and a minor, both minors, a suit and
another, one long suit; the penalty double). Cases: `vs-1nt.test`. The
defences themselves: `cappelletti.bid` (Cappelletti and Modified
Cappelletti), `dont.bid`, `meckwell.bid`, `multi-landy.bid` (Landy and
Multi-Landy); the natural defence stays in `overcalls.bid`. How our side
reads their calls: `nt-interference.notes.md`.

## Guidance (Rick, 2026-09-28)

"Implement the common defences against the opponents' 1NT opening, so
our bot is compatible with the cards people play: Cappelletti (a.k.a.
Hamilton), Modified Cappelletti, Meckwell, and DONT. We can do
comparisons to see which appears most effective, but since people play
all of these, we'd like our bot to be compatible with their cards."
Each partnership's card chooses; a card that sets nothing keeps the
natural defence of before.

## The card

`competitive.vs_1nt_strong.system` is the field, the path Bridge-
Classroom's editor writes (`VsNtDefense.vue`: a system name, picked from
`ntDefenses.js` or typed, and one text cell per call). The older
`competitive.defense_vs_strong_nt.convention` loads into it as an alias.
Options: `cappelletti`, `modified_cappelletti`, `landy`, `multi_landy`,
`dont`, `meckwell`, `other` (natural). Since the editor stores display
names, the field has `value_aliases` (a new field attribute, 2026-09-28):
an enum value matches ignoring case, spaces and hyphens ("Meckwell",
"Multi-Landy", "DONT", "Modified Cappelletti"), and "Hamilton" /
"Pottage" load as `cappelletti`, "Penalty" / "Natural" / "Standard" as
`other`. The per-call cells (`.dbl`, `.2c`, `.2d`, `.2h`, `.2s`, `.2nt`,
`.other`) and the whole `vs_1nt_weak` block are text fields: they load
and round-trip, the rules do not read them. `competitive.dont.play`
(the editor's catalog switch for DONT) plays DONT when the system is
unset or `other`.

`.bbsa`: `Cappelletti`, `Landy` and `Multi-Landy` were mapped already
and now write the new path. BBA has no key for DONT, Meckwell or
Modified Cappelletti. No new key was mapped and none was guessed.

## The weak part (2026-12-13, the Suction work)

`defence_to_1nt.weak` is read. Rick 2026-12-13 (answer 4 of the Suction
design, pack #242): **a weak 1NT is a range whose top is 14 or less**;
14-16 and up are strong. The range is read from THEIR side: the
announced range their card gives the 1NT, `rho.hcp.max` at `(1N)` and
`lho.hcp.max` at `(1N) P (P)`. Our card says only which defence we play.
`vs-1nt.bid` defines it once, for every module:

```
define their_nt_weak_top = 14
define nt_weak_part = !(defw is none), (rho.opened, rho.hcp.max<=their_nt_weak_top) | (lho.opened, lho.hcp.max<=their_nt_weak_top)
```

Every defence module (Cappelletti and Modified Cappelletti, Multi-Landy
and Landy, DONT, Meckwell, Suction, the natural overcalls, and the
shared preempts and answers) now reads `(def is X, !nt_weak_part) |
(defw is X, nt_weak_part)`. With `weak` unset `nt_weak_part` is false
everywhere, so a card that fills only `strong` plays exactly as before
(the tripwire: 0 changed calls on 21GF-DEFAULT, 21GF-GIB and Brill).
`competitive.vs_1nt_strong_includes` (a card integer, never read) is
superseded by the rule above and stays unread. Tests: the end of
`vs-1nt.test` (Cappelletti, DONT, natural; the 14-16 and 10-12 edges;
the balancing seat) and one block each in the Meckwell, Multi-Landy and
Suction tests use
an `ew-card` with `notrump.one_nt.range_min=12 range_max=14`.

## The shared answers

- **Both majors** (Cappelletti 2♦, Landy/Multi-Landy 2♣, DONT 2♥,
  Meckwell X then 2♥): the longer major, hearts when equal (BBA and GIB
  both); a jump with four and 10-12 support points; game from 13; a
  six-card minor with at most two of either major plays there.
  BBA (`probes/vs-1N-capp-2D-adv.toml`): 2♥ 183, 2♠ 191, 3♥/3♠ invites
  90 (11-14 total points), 4♥/4♠ 87, pass with long diamonds 17.
- **A major and a minor** (Cappelletti and Multi-Landy 2♥/2♠, Modified
  2♣ then 2♥/2♠): pass with two or more; 3M invites with three (10-12
  support points), 4M from 13; 2NT asks for the minor with a singleton or
  void; a six-card suit of one's own is to play. BBA
  (`-2H-adv`, `-2S-adv`): pass 328/342, 3M 88/94 (8-14), 4M 99/87
  (from 11), 2NT "ask for minor" 46/55. It raises more than we do.
  The overcaller answers 2NT with his minor (`-2H-2N`: all 300).
- **Both minors** (2NT): the longer minor, diamonds when equal (BBA,
  `-2N-adv`: 98 of 98), 5♣/5♦ with a fit and 14.
- **A suit and another** (DONT 2♣/2♦, Meckwell 2♣/2♦): pass with three,
  else the next step asks, and partner passes or bids his other suit.
- **One long suit shown**: raise a major with two, 11-12 invites, 13+
  game.
- **The penalty double** (Cappelletti): sit with 5+ HCP or no five-card
  suit; run to a five-card suit with 0-4. BBA (`-X-adv`) runs more
  (0-7 total points, to any four-card suit) and passes from about 8;
  running with four-card suits was not tried.
- Every answer needs RHO to pass or double (the relays also allow a
  redouble); when they bid, the fallback is a pass.
- **Preempts**: with a conventional defence a seven-card suit jumps to
  the three level only below the one-suited call (4-8 HCP), as BBA on
  21GF-DEFAULT (6-8 HCP; 2♣ from 9 with seven). The natural defence keeps
  its 4-10 (overcalls.bid).

## Measured (2026-09-28, full corpus, 170,633 boards)

Baseline (this branch before the change): vs BBA **-114,604** IMPs.
After: **-116,953** (-2,349 by par distance), with the cards as they are
(21GF-DEFAULT, NS in 208 scenarios, and 21GF-GIB, EW in 316, both play
Cappelletti; seven cards play Multi-Landy). By the competitive yardstick
(`probes/tools/sideimps.py base.json final.json 3`): **5,106 boards
changed, +6,027 IMPs to the side that changed its call** (the direct
seat +5,454 on 4,309 boards, balancing +579 on 793), par distance -2,349.
The two yardsticks disagree, as they did for the natural overcalls
(overcalls.notes.md, "For Rick: which yardstick"): the defending side
gains, and par distance counts its gains as losses. No-rule positions
in live auctions 2,835 → 2,779; artificial contracts 133 → 133.

By call (base → final, side IMPs / par distance): X +2,186 / -1,286
(1,367 boards); 2♣ +396 / +271 (955); 2♦ +690 / -202 (601); 2♠ +739 /
-92; 2♥ +399 / -287; 2NT +326 / +30; balancing 2♣ -137 / +99 (261),
balancing X +627 / -407. Only the balancing 2♣ loses on the side
yardstick (cappelletti.notes.md, Gaps). By side: EW (mostly 21GF-GIB)
+4,137 / -2,026 over 3,006 boards, NS +1,890 / -323 over 2,100.

Replay agreement with BBA: 76.6% → 76.9% of calls (NS 63.6 → 63.9, EW
89.5 → 89.8); identical auctions 16.4% → 16.9%.

## Comparison of the defences (for Rick: information, not a choice)

Each defence forced on for both sides (`compare --set
competitive.vs_1nt_strong.system=X`), against the natural defence forced
the same way (`=other`). "Side" is sideimps from the natural run to the
defence's run, from the side that made the first differing call; "par"
the change in distance from par over the same boards (positive: closer).
"vs BBA" is the full-corpus total of each run.

| Defence | vs BBA | boards changed | side IMPs | par distance | EW side / par | NS side / par |
|---|---|---|---|---|---|---|
| natural (`other`) | -115,733 | | | | | |
| Cappelletti | -117,155 | 5,141 | **+2,963** | -1,422 | +1,951 / -1,338 | +1,012 / -84 |
| Meckwell | -117,321 | 4,058 | +2,676 | -1,588 | +2,442 / -1,982 | +234 / +394 |
| Modified Cappelletti | -116,607 | 5,014 | +2,401 | -874 | +1,362 / -925 | +1,039 / +51 |
| Multi-Landy | -116,689 | 4,188 | +1,694 | -956 | +1,268 / -1,084 | +426 / +128 |
| DONT | -117,082 | 4,758 | +726 | -1,349 | +798 / -1,497 | -72 / +148 |
| Landy | -115,591 | 1,317 | -58 | +142 | -94 / +18 | +36 / +124 |

Reading it:

- Every defence except Landy gains for the side that uses it, by the
  side yardstick; every one loses by par distance, which counts a
  successful intervention against it. Landy is close to natural (only
  2♣ differs) and is the one par favours.
- Most of Cappelletti's, Modified Cappelletti's and Meckwell's gain is
  the penalty double (Cappelletti: X over a natural pass +1,464 on 908
  boards, balancing X +654) and, for Meckwell, its double (+775 over a
  pass, +707 where natural bid 2♠). DONT has no penalty double and gains
  least; its passes where natural overcalled 2♠/2♦/2♣ lose (-306, -193,
  -124): our DONT has a 15 HCP ceiling, so a 16-17 overcall now passes.
- Cappelletti's one-suited 2♣ where natural bid 2♦ or 2♠ loses (-258
  over 379 boards, -240 over 218): showing the suit a round later costs.
  Modified Cappelletti's 2♣ loses the same way over 2♥ (-125).
- These boards were dealt for other scenarios, with our engine on both
  sides; the corpus has no BBA reference for DONT, Meckwell or Modified
  Cappelletti, so only the two double-dummy yardsticks judge them.

Runs: local `rbb compare --json` outputs (`base.json`, `final.json`,
`f-<defence>.json`, one per defence forced on with `--set`), not kept.

## `natural` (2026-11-03)

convention-card 0.43 added `natural` to the defence options; "Natural"
used to load as `other`. Both play the natural defence in overcalls.bid,
and `natural` also says no DONT, whatever `dont.play` says.

## Call-grid holes (2026-12-02)

After partner's major-and-minor overcall of their 1NT, 3NT is to play: 15+, at most two cards in partner's major, balanced. GIB at 1N-2H-P-3N: 16-23 HCP. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## Strength bands in competition: cuts left literal (2026-12-10)

The contested game cuts that reproduce today's calls read `strength(mine, his[, floor])` (P3g group 1, pack #177; floors from the card: opening, response, overcall and advance minimums, Rick 2026-12-10). These stay numbers, since a band would change calls:

- 7 cuts under a context several auctions reach with different partner floors (the audit could not place one): a band would move with the floor, which the fixed cut does not.

## The cue as a two-suiter, `bba` only (bba-gap, 2026-12-11)

`tuning competitive.vs_1nt.cue_transfer_two_suiter` (default false;
`general.style=bba` true): after (1N) P (2D) a 2H cue shows spades and a
minor, after (1N) P (2H) a 2S cue shows hearts and a minor, five cards each
at least and any strength from 5 HCP (BBA alerts "Michaels Cuebid"; probed
hands 5-17 HCP, 5-5 and 6-5 shapes). 10 random / 59 corpus boards, -4 / -49
IMPs with us passing; the default cue is the takeout cue above, the two-suiter stays the `bba` profile.

## Over their transfers and Stayman (Rick 2026-12-13)

**The bug** (the explorer, NS 21GF-DEFAULT, EW 21GF-GIB, `1NT P 2D`, West to
call): West's list was Pass, 2H "extra values, six or more hearts, 16+", 2S, 3C
and 3D likewise, and no double. `rbb bid rules -a "1NT P 2D" -d N -c 21GF-GIB
--all`: the four suit bids were `advances.bid:699`, `:703`, `:707`, `:711`
(priority -6, "extra values, six or more X, 16+"); the pass was
`advances.bid:749` (and `:740`); nothing else matched, since the natural
overcalls (`overcalls.bid`, `after (1N)`) and every defence start at the
1NT itself, one call earlier.

**Root cause.** Those rules are "A defender with extra values does not fall
silent" (`advances.bid`, commit 2fc664e, the bba-gap study of 2026-12-11).
They are written for a defender who has already called ("my earlier call (an
overcall or a takeout double) did not show 16+ HCP") and exclude a pass, but
their guard `!(me.last=P)` is also true of a hand that has not called at all.
West over `1NT P 2D` is one: his partner passed the 1NT, and he has not
spoken. So the "bids again" rules, with their 16+ floor (the point of the
rule: bid again with extra values after a lower call), read him as a
defender bidding a second time, and since the artificial 2D names no suit
`!lho.named(H)` held, so even the hearts the transfer shows came out as a
natural 6-card suit. Guard now `(has_bid | me.last=X)`: a defender who has
bid, or doubled. Nothing else is touched in advances.bid.

**The defence added** (`vs-1nt.bid`, the seat of `(1N) P (2x)`: the second
defender, partner having passed the 1NT):

| over | X | the cue (anchor suit) | natural |
|---|---|---|---|
| 2D (Jacoby to hearts) | lead-directing, 5+ diamonds, two of A K Q, 6+ HCP | 2H takeout: short hearts, 3+ in each other suit, 16+ total points | 2S: five spades, 12+ total points; 3m: six cards, 14+ HCP; the seven-card 3-level preempt |
| 2H (Jacoby to spades) | the same in hearts | 2S takeout, 16+ | 3m, 3H as above |
| 2C (Stayman) | the same in clubs | (none: clubs is the only artificial suit) | 2D/2H/2S, 3C, the preempts |
| 4D / 4H (Texas) | the same in the transfer suit | 4H / 4S takeout, 20+ | 4S over 4D: five spades, 15+ |

The natural overcalls use the very values of the natural defence over the 1NT
(`overcalls.direct.level_2_12.points_min` 12, `level_2_17.hcp_max` 17, the
level-3 and preempt values, all read from `overcalls.bid`'s tuning keys), with
the suit's quality (`quality >= fair`). Not written: 2NT and the jump cues
(unusual or two-suited), 5-level calls, and anything once partner has bid.

**Completed transfer, and the balancing seat.** After `1NT P 2D P 2H` (next
seat) and `1NT P 2D P 2H P P` (balancing) the suit is natural and the double
is for takeout: short in the completed suit, three or more in each of the
others, 14+ total points. GIB's tree gives the same at both positions
(`1N-P-2D-P-2H`: "Takeout double -- 3+ C; 3+ D; 2- H; 3+ S; 14-20 total
points"; `1N-P-2D-P-2H-P-P`: the same), so the structure does carry over to the
balancing seat, with the double now a takeout and no cue (their suit is
natural). `penalty-doubles.bid` keeps the hands long in the suit: the takeout
rule needs at most two of it. GIB's other balancing calls there are the
natural ones (`2S` 4+ spades 10-20, `3m` 6+ 10-20); not written: partner has
not bid, our own pass is the default.

**Card-dependent?** There is no card field for the defence to transfers or
Stayman. `competitive_bidding/lead_directing_doubles` is the one field that
touches it (the double of every artificial bid, `lead-directing-doubles.bid`:
three of the top five, or six with two of the top three; no stock card plays
it). The default here is the double on a decent suit; a card that plays the
convention keeps the convention's own, stricter, rule (`when !ldd`), and the
Stayman double of `lead-directing-doubles.test` now holds with the field off
too. The cue is the one treatment that varies by source:
`tuning competitive.vs_1nt.cue_transfer_two_suiter` (BBA's style, tuning
profile `bba`, true: a two-suiter in the other major and a minor, Michaels
style) against the takeout cue (default, GIB). It stays a tuning switch, not a card field (Rick,
2026-12-13; rulings below).

**Measured** (2026-12-13, 2,000 deals, `rbb select` from the 10M index with
north 15-17 balanced, south a transfer or Stayman hand, west 8+ HCP or a
six-card suit, all four rotations; base `origin/bottom-review` at
e466c2d, variant this branch; NS 21GF-DEFAULT, EW 21GF-GIB; BBA's
auctions as the reference; `errors_diff.py`, p default). 141 of 2,000 boards
changed (halves 21 / 120). **Verdict: the acting side's contract errors +11.2
IMPs (+0.08/bd), halves +0.0 / +11.2, differ: not settled; taken as doubled
(p = 1) -21 IMPs, halves +0 / -21.** Distance from par -193 IMPs, the actor's
doubling errors +32. By first differing call (p-weighted, boards): `1N P 2H`
P -> X -10 (12), P -> 2S -8 (3), `1N P 2D` P -> X -6 (13), P -> 3S +12 (3),
P -> 2S +2 (10), `1N P 2C` P -> 2D +10 (19), P -> X +4 (29), P -> 3D +8 (7).
The lead-directing double is the call that loses on double dummy, as it must:
DD cannot see the lead it asks for. Kept on Rick's ruling (it is a convention
call; its worth is the lead, not the contract). **Tripwire**, `--limit 50`, all
scenarios: 335 boards changed; verdict +26.0 IMPs (halves +13.5 / +12.5, agree),
p = 1 +6; the same `1N P 2D` X -6 (59 boards), `1N P 2D` 2S +9 (20), and a
handful of one-board changes from the advances guard (`3N P 4C`, `1S 3C P`,
`1H P 2H`: a defender who has not called no longer bids "extra values"; -11,
-6, -5).

**Rulings (Rick, 2026-12-13, after pack #264).**
1. Lead-directing doubles of their transfer or Stayman are universal: no card
   field. The X is the default on every card; a card that plays
   `competitive_bidding/lead_directing_doubles` may still make it stricter.
2. The cue's two-suiter (BBA) against takeout (GIB) stays an internal tuning
   switch, `competitive.vs_1nt.cue_transfer_two_suiter`, not a card field.
3. Natural overcalls at the natural defence's values (12+ total points at the
   two level, where GIB has 11+ with a good suit) are accepted.
4. The takeout X of the completed transfer (direct and balancing, 14+ total
   points, from GIB's tree) stays.
5. Not written, on the GIB gap-scan queue for later: 2NT and jump cues, the
   five level, natural overcalls after the completed transfer.

## GIB gap scan, 2026-12-14

Rick, 2026-12-14 ("yes to all"), on the follow-ups of ruling 5 above (pack #264):
- **2NT over their transfer or Stayman:** natural, balanced, 19+ HCP, their transfer's anchor suit (clubs over Stayman) stopped. GIB's tree says "Invitational to 3NT game, 24 HCP, stop in H", which a defender cannot hold behind a 15-17 notrump and a pass from partner; 19 is our own floor for a strong balanced hand, to confirm. Tuning `competitive.vs_1nt.transfer_2nt.hcp_min`.
- **Natural overcalls once the transfer is completed or Stayman answered** (1N P 2D P 2H: 2S five cards, 3C/3D six, 3m/3S seven-card preempts; 1N P 2H P 2S: 3C/3D/3H; 1N P 2C P 2D/2H/2S: the suits above): the natural defence's values (12+ total points at the two level, 14+ HCP with six at the three level).
- **The balancing seat** after the same completions: five cards at 10+ total points at the two level, six at the three (GIB: "2S 4+ S, 10-20 total points"). Tuning `competitive.vs_1nt.completed_transfer_balancing.points_min`.
- Not written: jump cues over the transfer or Stayman (GIB's "25+ HCP forcing to 3N": no usable meaning) and the five-level calls over it; both stay on the gap list. A 2NT over the completed transfer ("20+ HCP, stop") is not written either.
Tests in `vs-1nt.test`.

## A strong balanced hand passes and waits (Rick, 2026-12-14)

Rick, 2026-12-14: responder's transfer or Stayman is forcing, so a strong hand (19+, the natural 2NT's floor, which he accepted) normally passes and waits. If responder then passes or signs off, the balancing seat shows the strength; if he invites or forces to game, stay out (no hope of a contract, and a call gives them a roadmap).
- **No direct 2NT** over 2C/2D/2H (the 2NT of the 2026-12-13 batch is gone). No narrow case is kept: with 19+ opposite a 15-17 notrump the opponents cannot hold the values to invite or force, so the wait costs nothing, and the balancing seat has both calls below.
- **Balancing seat after the weak completion or Stayman answer** (1N P 2D P 2H P P, 1N P 2H P 2S P P, 1N P 2C P 2D/2H/2S P P): 2NT natural, balanced, 19+, the suit they showed stopped, ahead of the double (priority 2 over 1). **The double stays takeout** (3+ in each other suit, 2- in theirs, 14+ total points, ruling 4 above): it is also the call of a strong unbalanced hand and of a strong balanced one without a stopper; a strong double shows itself by bidding again. No separate "strong" double.
- **After their invitation or game call** (1N P 2D P 2H P 2N/3H/3N/4H and the Stayman and spade-transfer analogues) a balanced 19+ hand passes, by a rule ahead of the general penalty doubles (`vs-1nt.bid`, "stay out"). Without it the generic penalty doubles fired (X of 3NT, of 4M). **Observation:** 19+ opposite 15-17 leaves responder under 5 HCP, so an inviting or forcing responder cannot exist on a real deal; these auctions come from the engine's own bidding on inconsistent deals and the rule only keeps the strong hand quiet. The `.test` cases use the 20-HCP hand.

- **The stay-out pass shows nothing (2026-12-20, Rick's board 26, Strong Club & 8+ Resp).** It was written `shows tr_strong` (balanced, 19+) at priority 30, so partner read every pass in these auctions by it, put 19 opposite his own hand and doubled their game for penalty with next to nothing. After the transfers 19+ contradicts the deck and the reading fell back to the plain pass; after Stayman, where responder may be weak, it stood. On the 500-board Stayman scenario (21GF-DEFAULT both sides) 303 of 318 games reached through Stayman were doubled and 231 of those make; now none is. The pass is `hcp>=0`.

**Measured** (2026-12-14, 797 deals, `rbb select` from the 10M index, all rotations: north 15-17 balanced, south a transfer or Stayman hand, east balanced 19+ in the direct seat; BBA's auctions on 21GF-DEFAULT both sides as the reference; base `origin/bottom-review` aed3a13, variant this branch, `--rules-at`; `errors_diff.py`, p default). Only 5 boards changed (the sample is all the index holds). **Verdict: the acting side's contract errors +16.1 IMPs (+3.2/bd), halves +16.1 / +0.0, differ: not settled**; p = 1 +19, distance from par +1. The changes are first calls at the balancing seat (2N for 3C/3D/3S) and the 2N of the 2026-12-13 batch becoming a pass or a later call. Too few boards to say more; the rulings stand on Rick's judgment, not on this measure.

## Sources

- Rick, 2026-12-13: a weak 1NT is a range whose top is 14 or less (the Suction design, pack #242, answer 4). Our own reading of "weak" from their announced range, not a card integer.
- Bridge Bum: "Cappelletti (Hamilton)", https://www.bridgebum.com/cappelletti.php
  (with its Modified Cappelletti section); "DONT",
  https://www.bridgebum.com/dont.php; "Meckwell Defense to 1NT",
  https://www.bridgebum.com/meckwell_defense_to_1nt.php; "Multi-Landy
  (Woolsey)", https://www.bridgebum.com/multi_landy.php.
- Wikipedia: "Cappelletti convention",
  https://en.wikipedia.org/wiki/Cappelletti_convention; "DONT",
  https://en.wikipedia.org/wiki/DONT; "Meckwell convention",
  https://en.wikipedia.org/wiki/Meckwell_convention.
- ACBL Unit 390 (Simon): "Modified Cappelletti",
  https://www.acblunit390.org/Simon/modcapp.htm; "Meckwell defense to
  1NT", https://www.acblunit390.org/Simon/meckwellnt.htm.
- GIB (what the GIB corpus plays): its bidding database, as browsed at
  https://netbridge.dk/gib.html (sequences `1N-*`, `1N-P-P-*`,
  `1N-D-P-*`, `1N-2C-P-*`, `1N-2C-P-2D-P-*`, `1N-2D-P-*`, `1N-2H-P-*`,
  `1N-2N-P-*`): Cappelletti, X penalty 16+, the same in the balancing
  seat.
- Bridge-Classroom `src/utils/ntDefenses.js` and
  `src/components/conventionCard/VsNtDefense.vue` (the card paths and
  the editor's meanings).
- BBA, as a black box: the probes listed under each module.


- Bridge Bum, "Lead-Directing Double",
  https://www.bridgebum.com/lead_directing_double.php (accessed 2026-12-13):
  when the bid suit is artificial, "such as Stayman or a Jacoby transfer", a
  double "indicates length and strength in that suit, and asks partner to lead
  it"; the article warns the double is overused.
- GIB's bidding tree (BBO's `gibrest`, archived in `.rbb-cache/gib-tree/xml/`,
  read 2026-12-13, nothing newly fetched): `1N-P-2D`: X "6+ HCP; rebiddable D;
  !DKQ", 2H "Takeout double -- 3+ C; 3+ D; 2- H; 3+ S; 16+ total points", 2S
  "Overcall -- twice rebiddable S; 11+ total points", 3C/3D "Overcall -- 7+; 11+
  total points", 2N "Invitational to 3NT game -- 24 HCP"; `1N-P-2H`: the same
  with the suits shifted (2S takeout 16+); `1N-P-2C`: X "rebiddable C", natural
  2D/2H/2S "Overcall -- twice rebiddable; 11+ total points"; `1N-P-4D`: X "6+
  HCP; rebiddable D", 4S "Overcall -- 5+ S; 15+ total points", 4H takeout 20+;
  `1N-P-2D-P-2H` and `1N-P-2D-P-2H-P-P`: X "Takeout double -- 3+ C; 3+ D; 2- H;
  3+ S; 14-20 total points". **Disagreements.** GIB's natural overcalls at the
  two and three level say 11+ total points with "twice rebiddable" (six cards or
  a very good five); ours are the natural defence's own (five cards, 12+ total
  points, 6 cards and 14+ at the three level), kept as Rick asked ("normal
  direct-overcall values"). GIB's double needs no top-honour test beyond
  `!DKQ`; ours asks for two of A K Q (a good suit), a little narrower. GIB's
  cue at the two level is 16+ with the shape of a takeout double of the anchor
  suit; ours is the same.
- BBO Forums, "Double of a Jacoby Transfer for Takeout",
  https://www.bridgebase.com/forums/topic/76336-double-of-a-jacoby-transfer-for-takeout/
  and La Jolla bridge, "Defense against transfer bids" (biddinghandbook 12-5-1),
  https://www.lajollabridge.com/French/biddinghandbook/12-05.pdf (both found
  2026-12-13 by search, not read in full): the takeout double of the transfer
  shows the other three suits, and the cue of the transferred-to suit is the
  natural takeout; pass the transfer and double the completion for takeout.
- Rick, 2026-12-13 (the explorer): X of an artificial transfer is
  lead-directing, the cue of the anchor suit takeout or two-suited according
  to the defence's source, natural overcalls at normal direct-overcall values.
- BBA, as a black box (bba-gap 2026-12-11): the Michaels-style cue, kept as
  the `bba` profile.


## Probes (all `our = []`, 21GF-DEFAULT unless named)

`probes/vs-1N-capp.toml` (direct, 1,500 hands), `vs-1N-capp-bal.toml`
(balancing, 800), `vs-1N-capp-2C-adv`, `-2D-adv`, `-2H-adv`, `-2S-adv`,
`-2N-adv`, `-X-adv` (advancer, 600 each), `-2C-2D` and `-2H-2N` (the
overcaller's answers), `vs-1N-mlandy.toml` (21GF-Multi, 1,000).

## Gaps and open questions

- **Which yardstick** decides the thresholds (the penalty double at 15,
  the minimum for the two-suiters)? The card decides the defence; the
  thresholds follow BBA and the sources where they agree.
- **Natural against a weak 1NT, a convention against a strong one**:
  `defence_to_1nt.weak` unset means "the strong part, every range", so
  there is no card setting for natural over a weak 1NT beside a
  conventional strong part. (`weak = landy` is the nearest: natural
  except 2C.) Needs a convention that names "natural", or an explicit
  `none`.
- Competitive continuations when the opener's side bids over our call
  are not written (the fallback is pass).
- Systems (Stayman, transfers) by the advancer of a 1NT *overcall* are
  unrelated and unchanged.
- Suction and Hello (in the editor's list) are not options: a card
  naming them loads with the field reported invalid and plays natural.
