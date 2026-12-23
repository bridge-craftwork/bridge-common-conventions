# splinters (`splinters.bid`): notes

Splinters over a major opening, by responder and by opener, and the
slam-or-game decision over them. Cases: `splinters.test`.

## What the card says

`major_openings.splinters.play` (BBA's `Splinter`; on Rick's card, on
21GF-DEFAULT and 21GF-GIB) switches the module on.
`splinters.by_responder` and `splinters.by_opener` default to on: a card
that says only "Splinters" plays both, as BBA does with its one switch.
`mini_splinters.play` (BBA's `Mini Splinter`, set by no corpus card) is
not played.

## The structure

- **Responder's splinter**: a double jump in a new suit over 1♥ (3♠, 4♣,
  4♦) or 1♠ (4♣, 4♦, 4♥): four or more trumps, 12-15 HCP (11 with a void)
  and a singleton or void that is not an honour. It agrees the suit and
  forces to game (`trump=M, forcing=game`), so the slam machinery
  (slam/) runs from there. Above 15, and with a singleton honour, Jacoby
  2NT. A passed hand splinters with 10-11 and four trumps (ahead of
  Drury).
- **Opener's splinter**: after 1x–1M (a one-level major response), a
  double jump in a new suit (1♣/1♦–1♥–3♠; 1x–1M–4y below 4M): four
  trumps, 17-21 HCP (16 with a void), a singleton or void that is not an
  honour.
- **The partner of the splinterer** counts support points less the
  honours wasted in the short suit (K 3, Q 2, J 1; the ace is not
  wasted). Over responder's splinter: 14 or more make a slam try; over
  opener's: 11 or more. The try is the cheapest control bid below game
  when a side suit is bare (two or more cards, neither ace nor king) and
  the card plays control bids, otherwise the keycard ask (Rick's rule in
  control-bids.bid: control bids before keycard when a suit is
  unprotected). With less, game.

Not a jump shift: strong jump shifts are single jumps (1♥–2♠),
invitational ones single jumps to three (1♠–3♣); the double jumps had no
meaning before. `rebids.bid`'s answers to an invitational jump shift
(`after 1x (P) 3y (P)`) now require no agreed trump, so they no longer
read 1♥–3♠ as natural spades (opener used to raise to 4♠).

## Evidence

**BBA's responder** (`probes/splinter-resp-1H.toml`, `-1S.toml`, 1000
hands each with four trumps and shortness, 21GF-DEFAULT): its splinter
is "12 to 20 total points", but it splinters only with 12-15 HCP (11
with a void) and a small singleton; a singleton honour, the ace
included, goes through Jacoby 2NT, as does 16+. 8-9 HCP bid 4M
(preemptive), 10-11 Jacoby 2NT. Agreement 685/1000 and 658/1000.

**Opener over the splinter** (`probes/splinter-opener-1S-4D.toml`,
`-1H-4C.toml`, 800 hands each): BBA's line is about 13 HCP outside
wasted honours (mixed at 11-13, always a try from 14), and its try is
always a control bid. Ours: 355/800 and 380/800; the difference is
mostly that we ask 4NT when no side suit is bare.

**The slam line, on the corpus** (Exclusion_After_1M, Gavin_Strong_Splinter,
Splinters, the four Jacoby_2N scenarios, Gavin_Weak_Splinter,
Slam_After_Major_Fit, Splinters_By_Opener; −3,506 before):

| Opener's slam try from | vs BBA |
|---|---|
| 13 HCP less waste (BBA's line) | −3,860 |
| 12 support points less waste | −3,118 |
| 13 support points less waste | −3,014 |
| **14 support points less waste** | **−3,001** |
| 15 support points less waste | −3,256 |

Counting HCP alone missed the hands whose value is shape: a void and a
seventh trump. The splinter's range: 12-16 −2,984 and 11-15 about equal
(noise); 12-15 kept, BBA's and the books' range.

**Opener's splinter** (`probes/splinter-by-opener-1D-1S.toml`, 800
hands): BBA splinters from 17 HCP (16 with a void), about half the time
(the rest raise to 4♠). Splinters_By_Opener −1,107 → −859; the
responder's threshold (9, 11, 13) changed nothing measurable.

**Corpus, the whole change** (with Drury, same commit): Splinters −33 →
−13, Gavin_Strong_Splinter −23 → +138, Jacoby_2N +33 → +126,
Jacoby_2N_4x_void −57 → +19, its Leveled form −129 → −2,
Splinters_By_Opener −1,107 → −859.

## Accepted differences from BBA

- Over a splinter with every side suit protected we ask for keycards;
  BBA cue-bids (Rick's control-bid rule, control-bids.bid).
- The slam line is on support points (shape counts); BBA's is on HCP.
- Opener splinters every time the hand qualifies; BBA sometimes raises
  to game instead.
- A passed hand's splinter needs four trumps; BBA's takes three at 11.

## Gaps

- **Minor-suit splinters**: responder's splinters in support of a minor
  live in `inverted-minors.bid` (13+ HCP, only with inverted minors) and
  are not gated on this field. Splinters_after_Minor is −1,242; BBA
  splinters there with less (1♦–3♠ and 1♦–3♥ are its two costliest
  divergences). Left for a separate change.
- Mini-splinters (the field exists, no corpus card sets it).
- Splinters after a jump or a 2/1 rebid (1♠–2♣–2♦–4♥), and Rick's
  card's `slam.control_bids` text is not read. Opener's splinter over the
  2/1 itself and responder's over opener's raise or second suit are
  written ("Later splinters", below).
- Splinters in competition: only responder's in their suit over a
  two-level overcall (below); the rest need the opponents to pass.
- **Transfer Walsh** (2026-10-05): opener's splinters stand aside after
  1♣-1♦/1♥ when the card plays transfer responses
  (`minor_openings.one_club.transfer_resp`): they read the transfer as
  the natural suit and agreed the wrong major (Transfer Walsh self A/B,
  transfer-walsh.notes.md). Opener's splinters in the transfer's major
  are not written.

## Their double of the splinter (2026-10-15)

Brill daily 2026-10-11 board 1 (MP): 1♠ (P) 4♦ (X) 4♠ (P), Rusty South
the splinterer with AKT87.KQT62.3.64 (12 HCP). On the day it bid 4NT and
reached 6♠ (12 tricks double dummy, one off at the table); the replay
passed 4♠ under rebids.bid's "Nothing to add: partner's rebid was a
minimum". Not a regression in the slam rules: on the day opener's 4♠
over the double was read by rebids.bid as "Game: six or more spades,
19+" (no rule here covered the doubled splinter), which made South's
keycard ask look right; since 2026-10-09 it was read as total-tricks'
"ten trumps, 10-12". Both are misreadings: opener's 4M is the sign-off
whether or not they double the artificial splinter (it takes no room).
The opener's block now covers `1M (P) 4x (X)` and `1H (P) 3S (X)`, so 4♠
reads "Game: no slam interest", and the splinterer with no extras passes
it, as he does uncontested (`1S P 4D P 4S P` passes too). 12 HCP
opposite a sign-off is no slam try by any count here; the slam on the
day was the misreading's luck. Opener's redouble or pass over the
double (control-showing) is not written.

## Later splinters (2026-10-30)

Gaps found by comparing Brill's convention files with our rules (calls
we had no rule for; brill_probe/brill_cases, the "Splinter" and
"Overcall1HSplinter" groups). Brill's definitions were the hint, not the
spec; the ranges are ours.

- **In their suit over a two-level overcall**: 1♥ (2♣) 4♣, 1♥ (2♦) 4♦,
  1♠ (2♣/2♦/2♥) 4 of their suit: the responder's splinter (4+ trumps,
  12-15 HCP or 11 with a void, a small singleton or void in their suit),
  not by a passed hand. The simple cue bid stays the limit raise or
  better. Opener answers as over the uncontested splinter (the opener's
  block takes `1M (2x) 4x (P)` too). BBA plays it: the corpus boards
  where we now bid it (After_Opp_Overcalls 176, Dealing_with_Overcalls_Weak
  240, Transfer_Advances 23) are BBA's own call.
- **Opener over a two-over-one** (seat 1 or 2 only: a passed hand's 2♣ is
  Drury): 1♠–2♥–4♣/4♦, four hearts, a small singleton or void, 14+ HCP:
  the fast 4♥ (1♠–2♥–4♥, rebids.bid 14-17) is the other hand, so the
  splinter carries slam interest. Responder counts support points less
  waste from 16 (4♥ or a control bid / keycard, as above).
- **Natural for now** (Rick, 2026-10-31: "advanced splinters deserve
  research as a whole"): opener's splinters raising a two-over-one minor
  (1♥–2♣/2♦–3♠, 1♠–2♣–4♦) and 1♠–2m–3♥. The 1♥–2m–3♠ splinter was
  written and taken out again; BBA bids it (Two_Over_One 380, Serious
  15, Slam_After_Major_Fit 445), so those boards go back to differing.
- **Responder over opener's single raise**: 1m–1♥–2♥–3♠ and
  1x–1M–2M–4y (y a new suit below 4M): 4+ trumps, a small singleton or
  void, 18+ support points (slam interest: the raise is 12-15 and plain
  game values bid 4M). Opener tries for slam from 15 less waste.
- **Responder over opener's second suit**: 1♣–1♥–1♠–4♦ and
  1♦–1♥–1♠–4♣ agree spades as a splinter over 1♠ would (12-15, 11 with
  a void); opener counts from 14 as over the splinter of his opening.

The shared conditions are named once (`spl_short(s)`, `spl_bare(t, s)`,
defined in splinters.bid). Every count is `tp(t) - wasted_hcp` since
2026-11-07 ("Working HCP", below).

Measured: `compare` on Splinters, Splinters_By_Opener, the Gavin
splinters, Slam_After_Major_Fit, Two_Over_One, Reverse_After_Two_Over_One,
After_Opp_Overcalls, Dealing_with_Overcalls_Strong/Weak and
Mixed_Raise_In_Comp (500 boards each): 6 boards changed, every new
splinter BBA's own call; errors +11 on one board (Slam_After_Major_Fit
86, 7♥ for 6♥), 0 on the rest. The all-scenario tripwire (`--limit 50`,
17,100 boards): 2 boards changed (Serious 15, Transfer_Advances 23), both
to BBA's call; totals unchanged.

Accepted difference: Dealing_with_Overcalls_Weak 203, 1♠ (2♥) with a
heart void and 13 HCP: we splinter 4♥, BBA cue-bids 3♥; both reach 5♠.
Slam_After_Major_Fit 86: opener with seven hearts and four clubs
splinters 1♥–2♣–3♠ (void); showing the hearts first may be better, but
it reached the grand that par wants.

**Left out**:
- **Advancer's splinter** (Brill's Overcall1HSplinter: (1♣) P (1♦) 1♥
  (1NT/P/1♠/2♣/2♦) 3♣/3♦/3♠/4♣/4♦, a passed hand's jump in their suit
  raising the overcall). No card field covers it, so it cannot be self
  A/B'd, and the position (both opponents bid, advancer passed) is rare
  enough that 500 random boards would not show it. Our rules have no
  meaning for those jumps, so nothing conflicts (fit-showing jumps are
  in new suits; the mixed-raise jump cue is direct-seat `(1x) 1y (P)`).
  Rick, 2026-10-31: not now.
- **After Stayman** (1NT–2♣–2♥–4♣/4♦): 4♣ there is Gerber on many cards;
  left to the notrump modules.
- 1♥ 1♠ 2♠ (P) 4♣ (the task excluded it) and the splinters over 1NT
  interference.

## Working HCP (2026-11-07)

Rick, 2026-11-07, of modified Jacoby, Jacoby 2NT and splinters alike:

> "keycard should be the stronger hand. the idea of the relays is it
> will allow us to find low HCP slams when there is a good fit. one of
> the hands had 4-5 weak spades in responder's hand, and opener had a
> spade void, i think, which means all the combined HCP are 'working',
> which is the goal of this system (and the standard jacoby 2nt, and
> splinter bids). this may be a concept we haven't introduced yet."

The splinter rules already counted that way (support points less K 3,
Q 2, J 1 in the short suit); the eight spelled-out combinations per
call are now the engine's term, `tp(M) - wasted_hcp`
(slam-entry.notes.md, "Working values"). Same thresholds, so a pure
rewrite: compare on the matching set (5,000 boards, standard card)
changed 0 boards from it.

## The long hand counts its own points (Rick, 2026-11-25)

Rick (2026-11-25): support points (HCP plus shortness) belong to the hand with the shorter trumps, the one raising; the hand with the long trumps counts its own points, HCP plus length (`hcp+length_points`, the engine's "decl"). The long trump hand counting support points "isn't normally done" (engine repo docs/BIDDING-MODEL.md, 3.3).

Opener after responder's splinter (1♥-3♠, 1M-4x) and responder after
opener's 1♠-2♥-4♣/4♦ hold the long trumps (five or more opposite four)
and count `hcp + length_points - wasted_hcp`. The thresholds stayed (14,
16): a 5-3-3-2 hand counts the same either way, and 14 is BBA's line of
13 HCP less waste plus the fifth trump. The four-four splinters (opener's
1m-1H-3S, responder's after opener's raise) keep support points.

## Minor splinters (Rick, 2026-11-28)

Rick: the double jump in a new suit over 1C/1D (1C-3D/3H/3S, 1D-3H/3S) is
a splinter. Five or more trumps, a singleton or void (not an honour), no
four-card major, 11-15 HCP and 14+ support points: game in a minor needs
more than the major splinter's 10-12 (GIB "5+ C, 1- in the suit, 3- in
the majors, 14+ total points"; Brill "Responses to 1Mi-P: Splinter").
Opener bids 3NT with the short suit stopped, else five of the minor; the
slam machinery takes stronger hands from there. Measured on 100,000 random deals (Random_Pavlicek_21GF, base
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
rebalance. In the earlier run: 1D
+104, 1C -44 (small samples; kept, Rick 2026-11-28).

## Call-grid holes (2026-12-02)

1H (1S) 3S, the jump cue, is a splinter: four hearts, at most one spade, game values. GIB: "Splinter, 4+ H, 1- S, 13+ total points"; Brill's 1H-1S rule set: Splinter. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 16 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Responder's splinter for opener's new minor (Rick, 2026-12-14)

1♠-2♦-3♣-4♥ (and 1♠-2♣-3♦-4♥) in a game force: the jump in the fourth
suit, below 4♠, agrees opener's minor with four or more, a singleton or
void in hearts (`spl_short`), two or fewer spades (with three, the
spade raise first: fast arrival, responder-rebids.bid) and slam
interest (`slam_interest`, slam-entry.bid). Before, 4♥ was base.bid's
"Game in the heart fit" in a suit nobody bid, read as "12-18 HCP, 3+
spades" by denial. GIB's tree agrees: "Splinter -- 4+ C; 5+ D; 1- H;
17+ total points". Opener goes on by the slam rules with clubs agreed;
no follow-ups of its own yet.

## GIB gap scan, 2026-12-14

Rick, 2026-12-14 ("yes to all"):
- **Double-jump splinters over minors** (batch b): responder's 1D-4C (short clubs, five diamonds, 11-15 HCP, 14+ support points, no four-card major: GIB "Splinter -- 1- C; 5+ D; 3- H; 3- S; 14+ total points"; 177 call-clusters, 16,117 PBS boards at 1D-P) and opener's 1C-1D-3H/3S (four diamonds, short in the suit bid, 17-21 HCP, 19+ support points: GIB "Splinter -- 4+ C; 4+ D; 1- H"; not under Transfer Walsh). Answers: 3NT with the short suit stopped, else five of the minor; the slam machinery carries on. Not written: the 4D double-jump raise (GIB 1C-1D-4D, four clusters).
- **1m-1M-3x** (batch c): GIB's card makes opener's jump below responder's major a splinter (1C-1H-3D, 1C-1S-3D/3H, 1D-1S-3H), the default card keeps it the natural jump shift. New treatment `opener_three_level` (default false, the default card); the GIB card sets it in `cards/json/21GF-GIB.json` (rusty-bidding-bot). A jump shift denies four of the major, so a hand that splinters never jump-shifts. Responder signs off in game or asks for keycards; the control bids of the four-level answers are not written for these. Ahead of the same hand's four-level splinter (priority 3).

## The splinter singleton (Rick 2026-11-24; built 2026-12-14, not adopted)

Rick, 2026-11-24: three treatments of the singleton, any singleton (the
ace included; the most common), no singleton ace, no singleton ace or
king; nobody bars a queen or jack. `spl_short` barred all four honours.
Built as the treatment `singleton` (no_honour | any | no_ace |
no_ace_king), every splinter reading `spl_short`. **Rick, 2026-12-14: the
default stays `no_honour`, today's bidding (no honour in the short suit);**
the treatment lands as cleanup, and a valuation follow-up (the singleton
honour counted once, opener's wasted values opposite the splinter) comes
before `any` is measured again. The numbers below are `any` as first built.

Measured against bottom-review 4314e43 (errors_diff, the actor's
contract errors, p default):

- 2,000 selected deals (Pavlicek, North a five-card major, South four
  of it, 9-16 HCP, a singleton honour): `any` 590 boards changed,
  **-296.8** (halves -51.7 / -245.1, agree); every group is the
  splinter taking Jacoby 2NT's place (1S-4H -84 on 102, 1H-4D -68 on
  90, 1S-4C -58 on 111). `no_ace_king` (queen and jack allowed) 297
  changed, **-108.7** (halves +25.9 / -134.6, differ).
- Splinter scenarios and Two_Over_One: -53.7 (halves differ).
- Tripwire (--limit 50): -50.6 (halves agree).

So a splinter with a singleton honour loses to Jacoby 2NT here, even a
queen or jack: the singleton's HCP count in the splinter's range and its
shortness again, and opener's waste count (`wasted_hcp`) does not see the
honour. Ruled 2026-12-14: keep today's default until the valuation
discounts a singleton honour.

## The splinter singleton, valuation follow-up (2026-12-14)

Rick, 2026-12-14: keep `no_honour` the default (landed in #281, 0 boards
changed), then count a singleton honour once and discount opener's wasted
values opposite the splinter.

- **Singleton honour counted once.** A splinterer's HCP range now leaves out
  the short suit's honour: `hcp - hcp_in(s)` (the term `hcp_in(x)`, my HCP in
  a suit, is rbb pull request "hcp_in"; this branch needs the release and a pin
  move before it can merge). The honour is paid for by the shortness points
  in `tp(M)`, so a splinter with a singleton K is judged on its other HCP.
  With `no_honour` the short suit holds no honour, `hcp_in` is 0 and the gate
  is as before; what partner *reads* is not (below).
- **Opener's wasted values** were already discounted: `wasted_hcp` (K 3, Q 2,
  J 1; the ace keeps its value, wasted only opposite a void) in every
  opener's response, `hcp + length_points - wasted_hcp` and
  `tp(M) - wasted_hcp` (Rick 2026-11-25). Nothing changed there.
- **Source for the discount:** standard practice; I found no Bergen or Kantar
  text to cite. Club handouts state it: honours in partner's splinter suit
  other than the ace are largely wasted, "deduct any points in the suit that
  partner has the singleton in, except for the ace" (Western Wales bridge
  club, "Splinter Bids", https://www.bridgewebs.com/westwales/SPLINTER%20BIDS.pdf;
  see also Wikipedia, "Splinter bid"). Not yet cited to a book.
- **Partner's reading** (rbb pull request "hcp_in", engine `knowledge.rs`):
  `hcp - hcp_in(s) = a..b` is read as HCP a..b+m, m the most the short suit
  can hold (a void 0, a singleton an ace 4, ...; the jack is not tracked, so a
  honour-free singleton still reads +1). To keep the default exactly as it was,
  each range is written `(sstyle is no_honour, hcp=a..b) | (sstyle is not
  no_honour, hcp - hcp_in(s)=a..b)`: with no honour in the short suit the
  reading is the old one. `any` reads 10-16 where the default reads 10-12.

Measured with the hcp_in build (rusty-bidding-bot hcp-in-primitive, with the
reader), errors_diff, the actor's contract errors, p default; base = pack at
98602e1 (#281 merged). S-SPL: the same 2,000 deals as above. SC: Splinters,
Splinters_By_Opener, Gavin_Strong/Weak_Splinter, Splinters_after_Minor,
Two_Over_One. Runs: spl-runs/w/.

| Comparison | Set | Boards changed | VERDICT | per changed board | halves |
|---|---|---|---|---|---|
| default+fix vs base | S-SPL | 0 | +0.0 | | |
| default+fix vs base | SC | 0 | +0.0 | | |
| default+fix vs base | all scenarios (--limit 50) | 0 | +0.0 | | |
| `any`+fix vs default+fix | S-SPL | 710 | -11.1 | -0.02 | +129.1 / -140.2, differ |
| `any`+fix vs default+fix | SC | 469 | +301.0 | +0.64 | +140.2 / +160.8, agree |

`any` without the fix was -296.8 on S-SPL (section above). With the fix the
loss is gone (-11.1 over 710 boards, halves disagree: break-even), and on
the splinter scenarios `any` gains. Both clear the -0.1 per changed board
line.

**Separate finding: the reading of a splinter's HCP.** In the base pack,
every splinter's `shows hcp=a..b` was split (rules only, branch
`splinter-loose-reading`) into `shows hcp>=a` with the original range in a
selection-only `when`: the same bids, but partner no longer reads the top of
the range. A/B against base: S-SPL 1 board, 0.0; SC 73 boards, **+137.7
(+1.89 per changed board; halves +45.8 / +91.8, agree)**. The tight "10-12
HCP" reading misleads opener's slam tries: the changes are opener's calls
after the splinter (first differing calls P 3N P: pass -> 4N / 6C / 6D). The
gain is not credit for the singleton fix.

## Splinters show their floor only (Rick 2026-12-14)

Every splinter's `shows` carries the HCP floor alone (`hcp>=a`, the lowest
floor of its alternatives, e.g. the void alternative's); the full range
(`hcp=a..b`, with its void alternative) moved to the rule's selection-only
`when`. The bids are the same, but partner no longer reads the top of the
range: the tight "10-12 HCP" reading misled opener's slam tries.

Measured against bottom-review 4b6ec07 with errors_diff (the actor's contract
errors, p default; probes/tools/errors_diff.py):

| Set | Boards | Changed | VERDICT | per changed | per population board | halves |
|---|---|---|---|---|---|---|
| Splinter scenarios + Two_Over_One (SC) | 3,000 | 73 | +137.7 | +1.89 | +0.046 | +45.8 / +91.8, agree |
| S-SPL (2,000 Pavlicek deals, singleton honour, EW <= 9) | 2,000 | 1 | +0.0 | 0.00 | 0.000 | |
| S-SPLU (2,000 Pavlicek deals, `rbb select`: North 5+ major 11-20, South 4+ of it 9-16 with a side suit of 0-1; East-West unrestricted) | 2,000 | 10 | -13.0 | -1.30 | -0.0065 | +0.0 / -13.0, differ |

The S-SPLU loss is one board (7H -> 6H), the rest of its changes are
zero-IMP. The SC changes are opener's calls after the splinter (first
differing call after "P 3N P", pass to 4N / 6C / 6D).

**Combining with `hcp_in` (pull request "Splinters: a singleton honour counts once")**:
that branch writes each range as `(sstyle is no_honour, hcp=a..b) | (sstyle is
not no_honour, hcp - hcp_in(s)=a..b)`. On top of this change the floor is
`shows (sstyle is no_honour, hcp>=a) | (sstyle is not no_honour, hcp - hcp_in(s)>=a)`,
and the `when` takes the capped form of the same split. The reader reads
`hcp - hcp_in(s)>=a` as hcp>=a, so floor-only needs no further engine work.

## Follow-ups answer a splinter, not an auction shape (2026-12-22)

The follow-up contexts (`after 1m (P) 3x (P)`, `after 1D (P) 4C (P)`,
`after 1M (P) 4x (P)` and the others) matched the auction's shape, so on a
Precision card they answered the natural 1D-3H/3S (seven cards, 6-9) and
1D-4C (both minors) as diamond splinters: 3NT "hearts stopped" or 5D (the
KK-vs-2/1 match, 27 boards, -159 IMPs; board 8549, 5D for 4H). Every
splinter sets the agreed suit, so each follow-up now also needs `we.trump`
to be the splinter's suit. On the 2/1 cards nothing changes (the splinter
is the only rule making those calls). Swept the other generic blocks that
follow partner's Precision calls in the same match (1D's natural responses,
the 1NT system after 1C-1D-1NT, inverted minors and Reverse Flannery over
1D): those follow the card's own agreements over a natural 1D and are
meant; no other shape capture found.

## Sources

- **1♠-2♦-3♣-4♥** (2026-12-14): Rick's explorer feedback; GIB's
  bidding tree (archived answer); the definition above, applied after
  opener's three-level new suit. The values are slam-entry's.
- **Convention description**: Wikipedia, "Splinter bid" (double jump in
  a side suit; four-card support, a singleton or void, game values,
  "typically 10-15 HCP"; opener re-values, "Axxx is ideal whereas KJ9x is
  almost worthless" in the short suit; opener's splinter with 15-18). We
  take the lower end from BBA (12, or 11 with a void) and opener's range
  from BBA (17-21), and we exclude singleton honours as BBA does.
- **Bridge-Classroom** `conventionCatalog.js`: `splinters.play` ("double
  jump shows shortness").
- **BBA probes** (2026-09-28): `probes/splinter-resp-1H.toml`,
  `probes/splinter-resp-1S.toml`, `probes/splinter-opener-1S-4D.toml`,
  `probes/splinter-opener-1H-4C.toml`,
  `probes/splinter-by-opener-1D-1S.toml`.
- **Corpus measurements** (2026-09-28): the slam line and the ranges,
  the tables above.
- **Later splinters** (2026-10-30): the splinter in the overcaller's
  suit, opener's over a two-over-one and responder's over a raise or
  opener's second suit follow the Wikipedia definition (double jump, or
  a jump past a reverse, in a side suit; four trumps; shortness) applied
  one round later; the ranges are ours (above), standard practice, not
  yet cited beyond that. BBA bids the same calls on the corpus boards
  named above. Brill's convention files pointed at the gaps (no text
  taken from them).
- **Rick's rulings**: control bids before keycard when a suit is
  unprotected, and the 33-support-point slam count (control-bids.bid,
  rkcb-1430.bid, 2026-09-25/27); the wasted-honour count here is a
  refinement of that count, not a ruling.
- **The doubled splinter** (2026-10-15): opener's game bid stays the
  sign-off over a lead-directing double, standard practice, not yet
  cited; the Brill daily 2026-10-11 board 1 for the motive.
- **Working HCP** (Rick, 2026-11-07, quoted above): the wasted-honour
  count is the engine's `wasted_hcp` since then.
- **Rick, 2026-11-25**: the long-trump hand counts HCP plus length, never support points (engine repo docs/BIDDING-MODEL.md 3.3); GIB's bidding tree (`probes/tools/gib_tree.py show`, engine repo) for the ranges it states.
- Rick, 2026-11-28: minor splinters on the double jump. Call grid (rusty-bidding-bot branch `undefined-calls`) for the hole; GIB's tree and Brill's rule sets for the meaning; thresholds standard practice, measured on random deals.
- Rick, 2026-12-22 (approval): follow-ups conditioned on the splinter,
  not the auction shape.
