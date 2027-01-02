# base (`base.bid`): notes

Natural one-level openings. Cases: `base.test`. The ranges and BBA's
style are explained in the comments of `base.bid` and in
`preempts.notes.md` (the ten-count with a six-card suit).

## Card fields read (2026-10-05)

- `minor_openings.may_hold_5_card_major` (default on): with a five-card
  major and a longer minor, open the minor. Off, a five-card major always
  opens the major (1♦/1♣ deny one). Off on 21GF-WJS-MSS and
  Precision-14-16. The field's own description says "usually a longer
  minor (6+) with reverse strength"; on, we keep the rule we had (the
  longer suit opens, whatever the strength).
- `general.forcing_opening_2c` (default on): the 21 HCP cap on one-level
  openings holds only while 2♣ is the strong opening
  (strong-openings.bid). Off (the Precision cards, whose forcing opening
  is 1♣), there is no strong 2♣, and a strong hand opens at the one level
  with no cap. A card whose forcing opening is 1♣
  (`general.forcing_opening_1c`, the Precision cards) keeps the strong
  2♣ and the cap as a stand-in until a forcing 1♣ is built: switched off
  there, the tripwire showed 22-counts opening 1♦ and being passed out.
  So today "off" bites only on a card with no forcing opening at all
  (no PBS card).

## An unread answer to a quantitative 4NT (Rick, 2026-11-06)

Bridge-Classroom #94 (strong-openings.notes.md has the board): North
asked with a quantitative 4NT, South answered 5♣, which no rule reads,
and North passed (the game-reached pass) in a 4-0 fit. A five-level
suit over a quantitative 4NT is never a place to stop below slam: the
asker now bids 6NT (`answered quant` / `answered quant_major(M)`,
`partner.unread`, 5♣-5♠, priority -40). Keycard answers are read and
have their own continuations in rkcb-1430.bid.

## Open questions

- With the field on, should a minimum 6-5 (minor longer) still open the
  minor? The field's description suggests the major unless strong enough
  to reverse. Not changed.

## The openings against GIB's tree (2026-11-25)

The points tops of the WIP commit (`hcp+length_points<=22 | hcp<=18`
on the one-level openings, BIDDING-MODEL 3.4) close every "points open
top" row of the GIB comparison for 1♣, 1♦, 1♥ and 1♠ (70,041
call-boards on 21GF-GIB, now none): partner reads 12-22 declarer
points, GIB 12-22 total points.

Left: third seat, P P 1♠ / 1♥ (2,854 and 2,568 call-boards). Ours reads
4+ from 10 HCP, GIB 5+ from 11: GIB opens five-card majors in every
seat, and our light four-card major in third seat is Rick's guidance of
2026-09-22 (preempts.notes.md). A treatment difference, left. Open
question for Rick: the rule ignores the card's
`major_openings.min_length_3rd_4th` (default "5", which 21GF-GIB and
every stock card leave unset); should the light four-card opening
follow that field (and `general.third_fourth_light`)?

Left as well: the pass after game (`game_reached`, "No further bid",
3,603 call-boards; 1♠ P 2♣ P 2♠ P 4♠ P P: GIB 12-17). Its top comes
from the slam tries opener did not make, which is the higher-level
rebalancing (BIDDING-MODEL 3.2), not this pass.

## The gib style (Rick, 2026-11-26)

`general.style=gib` turns off the third-seat light four-card major:
GIB's 1M is 5+ in every seat. Our default keeps it (Rick 2026-11-25:
third-seat four-card majors are normal). The list of what each style
changes, with the setting each item would later get, is
settings/styles.md.

## Lighter openings, measured (rebalance step 3, 2026-12-03)

`general.min_hcp_open=11`: -7,708 on the acting side's contract errors
(halves -3,591 / -4,117), par -2,325, 11,622 boards; `=10`: -13,953,
par -4,890. The follow-ups still read 12+, so this measures the
mismatch as much as the style; a fair test wires the very-light card
fields and the follow-ups. Default unchanged (Rick decides on style).

## Light third- and fourth-seat openings (`general.third_fourth_light`, 2026-12-03)

Rick approved building and testing the field (2026-12-03); it was
defined (settings/general.toml, "Light openings in 3rd/4th seat") and
read by no rule. Default **off**: Rick decides on the numbers below.

**What it does (on).** `light_open(x)` lowers the strength floor of
the normal one-level openings, nothing else: the suit is the one the
normal rules choose. As built (variant 2, b8141b1): five-card majors
only, third seat with a good suit, fourth seat by the rule of 15.
Variant 1 (908a3a8), measured first: third seat, 10-11 HCP below
the floor with a good five-card suit (two of A, K, Q: a suit worth
asking partner to lead); fourth seat, 10+ HCP by the rule of 15 (HCP
plus spades). What the field adds is small, because third seat already
opens a good four-card major on 10-11 (Rick 2026-09-22 and 2026-11-25,
not gated by the field) and eleven HCP with a five-card suit reach the
normal floor: in practice it adds 10-HCP five-card minors in third seat
and 10-11 HCP rule-of-15 hands in fourth.

**The follow-ups.** Responder is always a passed hand after a third-
or fourth-seat opening and reads the opening from the union of its
rules, so from 10 HCP (`rbb bid rules -a "P P 1H P"`, `explain-auction`):
the ladders that use `partner.hcp.min` follow by themselves. Opener's
rebids are chosen from opener's own hand, so a light opener takes the
minimum rebid (1NT, two of his suit, pass of 1NT or of the passed hand's
2NT, the sub-minimum 2M over Drury); the `.test` cases pin them. One
real bug turned up: opener answered a passed hand's natural 2NT as
Jacoby (jacoby-2nt.notes.md), fixed for every card (0 boards changed on
the 100k random deals). No opener rebid needed a field-specific change.

**Measured** on the 100k random deals (Random_Pavlicek_21GF: NS
21GF-DEFAULT, EW 21GF-GIB), one binary (rbb 0.19.0), one pair playing
it (`--ns-set` / `--ew-set general.third_fourth_light=true`) against
the field off, `errors_diff.py`; the verdict is the bidding side's
contract errors. Field off against bottom-review dd73167 (and the
Jacoby fix alone): 0 boards changed. The board halves are confounded
with seat here (the dealer rotates with the board number), so the two
pairs are the two samples.

| variant | pair | boards | contract (verdict) | halves | doubling (actor) | par |
|---|---|---|---|---|---|---|
| 1: 3rd good 5-card any suit, 4th rule of 15 | NS | 138 | -141 | -43 / -98 | +12 | -15 |
| 1 | EW | 121 | -53 | -70 / +17 | +10 | +82 |
| 2: majors only (3rd good 5-card major, 4th rule of 15 in a major) | NS | 24 | -13 | -4 / -9 | +0 | +18 |
| 2 | EW | 16 | +9 | +0 / +9 | +0 | -3 |

Variant 2 drops what lost (the minors) and leaves 40 boards in 100,000
at -4 together: neutral, and too few to matter. The doubling column of
the other side (their failure to double our light part scores, -193 /
-134 in variant 1) says nothing about the call (Rick, 2026-10-31).

By seat and call (variant 1, contract, NS / EW): third seat 1C/1D on
10 HCP -97 on 67 boards / -62 on 58; third seat 1H -9 / 0; fourth seat
1C/1D on 11 HCP flat with four spades -39 on 36 / +8 on 40; fourth
seat 1S on 10 HCP with five spades -4 on 18 / +9 on 13. The losses are
part scores at the two level going down in a misfit, and boards that
were passed out (no score) now played for -100 or -200; the light
minor gives little to lead-direct with and invites the opponents'
competition we then misjudge.

BEN evidence (10k boards against BEN, s6-dblfixb31756a, early-diffs):
third seat, we pass and BEN opens at the one level with 10-11 HCP: 17
boards, -3 IMPs (contract errors: ours 17, BEN's 36); fourth seat
(our rule-of-15 pass, base:84) with 10-11 HCP: 14 boards, -35 (ours
67, BEN's 46), and with 12-13 HCP: 11 boards, -48 (ours 50, BEN's 0).
So BEN's light third-seat openings do not beat our pass, and the
fourth-seat cost is mostly the rule-of-15 pass of normal openings
(12-13 HCP), which the field does not touch: Larry Cohen's advice is
to use the rule for borderline hands, not to pass a normal opening.
Rick ruled (2026-12-04): yes, see "Fourth seat: the rule of 15 for
borderline hands only" below.

**Recommendation:** keep the default off. The light minors lose in both samples;
the light majors are neutral and rare (the light four-card major in
third seat already opens most such hands). With the field on, variant
2 is what a player gets: a style choice for Rick's card, not a gain.

## Fourth seat: the rule of 15 for borderline hands only (Rick, 2026-12-04)

The fourth-seat pass ("HCP and spades under 15") used to pass every
hand with HCP plus spades under 15, normal openings included: 12-13
HCP with one or two spades. Rick, following Larry Cohen: the rule of
15 decides borderline hands; it is no reason to pass a normal opening.
Now a hand that meets the normal floor (`general.min_hcp_open`, HCP
plus length points, as the openings count it) opens in fourth seat as
in any seat, and the pass applies only below the floor. Below it the
behaviour is unchanged: a pass, or with `general.third_fourth_light`
on, a light major by the rule of 15 (`light_open`).

BEN evidence (10k boards, s7-preemptd093193, early-diffs, the rule then
at base:84): 27 boards where we passed in fourth seat and BEN opened,
-82 IMPs, nearly all hands that meet the floor (11 HCP with a five-card
suit, 10 with a six-card one, 12-13 flat).

Measurement (100k Random_Pavlicek_21GF, one binary, `--rules-at`
f7bc07a against this commit; `errors_diff.py`; runs in
`bcc-worktrees/open4-runs/`, base.json -> c1.json): 392 boards change.
VERDICT, the contract errors of the side that made the first differing
call: +291 IMPs (+0.74 a board), halves +116 / +175, agree. Distance
from par +534, side IMPs +579; the opponents' doubling errors -371 (they
fail to double our new part scores, which says nothing about the call).
By opening: 1H +166 on 82, 2H +87 on 37, 2D +57 on 49, 1C +30 on 122,
1D -54 on 94 (the only loss, not yet examined). Corpus
tripwire (Open_In_Fourth_13..16, Open_In_Fourth_Seat, Basic_What_To_Open
and the preempt scenarios, --limit 50): agreement with BBA up in
Open_In_Fourth_13/14/Seat, errors against BBA -1185 -> -1152.

## Phase A: card fields read (2026-12-05)

The one-level openings stop at `c_min-1` (`two_level.two_clubs.min_hcp`,
22). The minimum lengths were enum fields and stayed literal; see the
next section.

**The unbalanced strong cut (Rick, 2026-12-07).** The other top, 18 HCP
or 22 declarer points (`hcp+length_points<=cut_dp-1 | hcp<=cut_hcp-1`),
is not the card's 2♣ floor: it pairs with strong-openings.bid's 2♣ on
19 HCP and 23 declarer points (and the 23 of the two playing-strength
2♣s). Both modules read one tuning pair,
`tuning.openings.strong.unbalanced_cut.hcp_min` (19) and
`.declarer_points_min` (23), so a profile that moves the cut moves both
sides of it. A refactor: values as before, no call changed (see
strong-openings.notes.md for the check).

## The minimum lengths read from the card (Rick, 2026-12-05)

`major_openings.min_length_1st_2nd` / `min_length_3rd_4th` (4..5) and
`minor_openings.one_club` / `one_diamond.min_length` (2..5) are numbers
since card schema 3.2 (`migrations/3.1-to-3.2.toml`, `[retype]`). The
openings read them: `maj_len(x)`, the seat's floor (1st/2nd or 3rd/4th),
on 1♠ and 1♥; `short_maj(x)`, fewer cards than that floor, on 1♦ and 1♣
(or a longer minor with `may5`); 1♦'s floor from `one_diamond.min_length`;
the light opening's five-card major from `min_length_3rd_4th`. 1♣'s floor
is `one_club.min_length`, and it takes whatever 1♦ cannot (next section).

Commit 1 changes no card at its defaults: the 342 scenarios (171,133
boards), the 100k random deals (`--ew-set preempts.vul_one_honour=true`)
and the 10k BEN match (against `sacdbl-8e91878-meanings`, every auction
and explanation) identical. Natural-4CM (4 and 4) now opens four-card
majors, as its card says (base.test). Measured with a twin of the pack
that today's engine loads (the fields kept as enums, the rules reading
int copies), since convention-card's `.bbsa` map still writes "5"; runs
in `bcc-worktrees/minlen-runs/`.

**Third seat** (Rick, 2026-12-05): the light four-card major (10-11 HCP,
a good suit) opens only when `min_length_3rd_4th` is 4. At the default 5
it is off, on every stock card but Natural-4CM. 342 scenarios: 310
boards change (21GF-GIB 228, 21GF-DEFAULT 54, Precision 21,
21GF-PolishTwoSuiters 7; `changed-h1-h2-by-card.txt`), errors verdict
+118.5 IMPs (halves +92.0 / +26.6). 100k random deals: 778 boards
(21GF-GIB 393, 21GF-DEFAULT 385), verdict +331.1 IMPs (+0.43 a changed
board; halves +127.2 / +204.0), distance from par +191 (+100 / +91). BEN
(21GF-GIB, 10k): 69 boards, +90 IMPs (halves +44 / +46).

**The default card at 4 in 3rd/4th, measured only** (Rick floated it;
no default changed): 100k random deals, 21GF-DEFAULT with
`min_length_3rd_4th=4` for one pair: NS -1,025.2 IMPs (2,292 boards;
halves -142.4 / -882.7), EW -464.6 (2,357; halves -409.1 / -55.5), both
halves losing each time; distance from par -718 and -337. The losses
are the normal-strength four-card majors opened instead of a minor
(1♣/1♦ -> 1♠/1♥): the responses still assume five (a raise on three
cards), so the fits are seven-card ones. BEN (21GF-GIB at 4 against 5,
10k): 449 boards, -209 IMPs (halves -128 / -81). Four-card majors in
third seat lose until the raises read the opener's length.

## Rick's follow-ups on the minimum lengths (2026-12-05)

- **Third/fourth-seat four-card majors** (`min_length_3rd_4th` 4): responder
  still reads the opening as a five-card suit; the responses are not
  changed. The card entry is there for the opponents, and there is **no
  alert or announcement** (Rick, correcting the first ruling the same day:
  it is marked on the card, and the opponents look or ask). Where the
  3rd/4th length is below the 1st/2nd one, the opening's explanation says
  so ("in third or fourth seat may be only 4"; explanations on request are
  fine); no `alerts.toml` entry and no flag on the rule.
- **4-4 in the majors** with no five-card suit opens a minor in a
  four-card-major style (`majors44`: not 1♠; the minors take it). Five-card
  major cards never open a major with it, so they are unchanged. Tests on
  Natural-4CM in base.test.
- **1♦ promising four** (`one_diamond.min_length` 4): 1♣ takes every hand
  1♦ cannot (`short_d`), so 4-4-3-2 with two clubs opens 1♣, which may be
  as short as two. The 1♣ rule under a four-card 1♦ carries `announce
  "Could be short"`, and the `alerts.toml` entry "1♣ that may be short"
  (now for `one_club.min_length` and `one_diamond.min_length`) makes it an
  announcement in the ACBL and EBU, an alert in the WBF. The ACBL also
  wants it pre-alerted face to face: a pre-alert is the players' job,
  nothing for the engine to build.
  **Derived, not enforced:** the rules let 1♣ go below
  `one_club.min_length` where 1♦ cannot open (`C>=c_len | short_d`),
  instead of check.py or the card schema refusing a card with 1♦ 4+ and
  1♣ 3+. check.py checks the pack, not cards, and the card schema has no
  rule across fields; a card with that pair is still a card people play
  (they mean "1♣ could be short"), and refusing it would only stop it
  loading. The 1♣ floor is the card's wherever 1♦ can take the hand.
- **Measured on the real branch** (2026-12-06, rbb with bridge-card
  v0.62.0, `bcc-worktrees/minlen-runs/real-*`): commit 1 (ee76171) against
  the base (98b6228) identical on the 342 scenarios and the 100k random
  deals; commit 2 (53dc6bd) as the stand-in measured it (310 and 778
  boards, verdict +118.5 and +331.1 IMPs, halves agree; BEN +90 on 69
  boards); these follow-ups (f4646a9) identical to commit 2 on the
  scenarios, the 100k and the BEN match (auctions, explanations and
  scores; 6 boards' record of what BEN's explanation added changed, a
  diagnostic). No stock card reaches them but Natural-4CM (4-4 majors),
  which no scenario plays: no stock card has a four-card 1♦ or a 3rd/4th
  length below the 1st/2nd.
- **Open, no work now** (Rick): the major rebid reads six whatever the
  opening length (kept as it is); the descriptions print the 1st/2nd
  length on the main 1♠/1♥ rules when the two are equal and the third-
  and fourth-seat note only when 3rd/4th is shorter, which is minor.
  Still not converted: the raises that count on a five-card major
  (three-card support; `S + partner.S.min >= 8` reads knowledge, the raise
  rules' `S>=3` do not), as Rick ruled responder reads five.

## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 1 cut under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.

## The runout is not an answer (2026-12-14)

The runout fallback ("runout, our best known fit", priority -60) applied
wherever our side's last bid was artificial and RHO passed, so it sat
among the answers to Stayman (1NT P 2C P: "2S runout"), Jacoby 2NT,
splinters, control bids and keycard asks. Rick, 2026-12-14: a
convention's follow-ups outrank the generic rules in its auctions. The
runout block now needs `!asked`; `passes_out_artificial` itself is
unchanged, so the catch-all passes still may not pass an ask out.
Found by rbb's `probes/tools/conv_priority_sweep.py` (leaks): of 922
swept positions where it applied, 277 lose it, none is left with only
fallbacks. No call changed on the `--limit 50` scenario set (the
conventions' answers cover the hands); it cleans what the engine
offers and how a call there could be read.

## 1D is played as 4+ by the rules that judge without a simulation (Rick, 2026-12-22)

Rick: "1D opener is 4+ about 96% of the time and should be played as 4+.
It is 3 only with 4=4=3=2. Once opener supports a major the chance of 3
rises a little but the rule should still hold." Correction the same day:
the reading stays "3+ diamonds" (`partner.D.min` 3), because it feeds the
simulation's dealer script, which already gets about 95% 4+ from the
hands the opener's other calls leave out (the negations of 1NT, 1M).
Only the rules, which do not run a full simulation, play it as 4+.

- **The opening rule is right as it stands.** On the default card
  (`one_diamond.min_length` 3) a three-card 1D is only 4=4=3=2
  (`majors44`), every other three-card hand opens 1C (base.test, with
  one case added); a card with a four-card 1D opens 4-4-3-2 as 1C.
- **How the rules see it.** `four_shown(x)` (slam-entry.bid) is partner's
  shown four or more in x, and for diamonds also an opener who named
  them (`partner.opened`, `partner.named(D)`, min 3). It replaces
  `partner.x.min` tests in the slam rules' controls (`controlled`,
  `first_round`, `no_void`) and the misfit discount. Board 232 (S
  AQT94.JT5..AK432 opposite 1D-1S-2S): the diamond void is wasted, so no
  help-suit try and no 4NT; South bids 4S (was 3H, then the ask).
- **Engine question.** The per-suit range is the hull of a disjunction:
  "D>=4, or exactly 4=4=3=2" reads min 3, so no `D.min` term can say
  "4 except 4432". A reading term such as `partner.D.likely_min` (the
  floor at the 5% cut the strength bands already use) or a `reads`
  clause would let every rule see it without a pack-side definition.
- **Not done.** Other rules that test partner's diamond length after 1D
  (total-tricks.bid `opened_minor`, the fit counts in responder-rebids)
  still read min 3; they could take `four_shown` as they are tuned.

## The balanced 10 that Precision does not open (2026-12-24)

Precision's 1D opens a 10 only with a five-card suit or a singleton (Rick
2026-12-23); the balanced 10 with a five-card suit then met neither pass rule
here (hcp plus length points reach the opening floor). A pass rule for it, on
the Precision card only. It changes no call, only the reading of the pass.

## Partner placed the game: the other hand decides (2027-01-01)

Two boards of the Constructed Competition corpus had the right pass but
no decision behind it, the catch-all `No further bid` (priority -50):
board 41 (1C P 1H P 2H P 4H X, North) and board 55 (1D 1S X P 2D P 3NT,
South). A family now sits in front of the catch-all, in `base.bid`
("Partner placed the game"), priority -30 (-32 for the odd remainder):

- `Partner placed the game in the agreed fit: pass` / `... in notrump:
  pass`: partner's last call is a natural, read game bid (3NT, 4M, 5m;
  not 4NT/5NT, not artificial, not unread), the contract is ours
  (`game_reached`), RHO passed or doubled. A double of our game changes
  nothing; there is no SOS redouble in the pack.
- `My game stands: pass`: I bid the game, partner passed, they doubled or
  bid on.
- Everything that acts stays above it by priority: the slam tries and
  keycard asks (slam-entry, rkcb-1430, over-3nt, control-bids; captaincy
  gates are theirs, a limited hand never asks), and the pull to a seen
  major fit over 3NT (`fit.bid:93-94`, which also fires after an
  overcall). No new pull rule: fit.bid covers the clear reason (a long
  major), and a suit-game rescue has no clear reason worth a rule yet.
- Placed here rather than a new module: the catch-all it refines is in
  `base.bid` and `base` is on in every card; `vs-preempts.bid` (PR #399)
  untouched.

Judgment problems for Rick (nothing changed):

- Board 41's hand reads "slam yes (H)" from the tier layer after 2H-4H,
  but North has limited (raise, 11-15) and never asks; the pass is the
  captaincy rule working, not a gap.
- Board 55: South's tier line says "slam yes (D)" for QT5.A9.AQJT654.2
  after 3NT; the pass stands (Rick: QTx helps, diamonds run with the
  king, the survey makes 3NT 77%). Whether the primitive should say
  "yes" there is the primitive's business.
- No rule rescues a doubled suit game or pulls 3NT to a minor (8+ card
  minor with no help for notrump); both listed as open, not rules.
- Positions left on the catch-all: partner's 4NT/5NT unanswered by any
  convention, unread game bids (`Back to the agreed suit`, -40, stays),
  and my own game after an opponent's bid with partner not having passed.

## Sources

- **Card fields:** convention-card `spec/fields.toml`
  (`minor_openings.may_hold_5_card_major`, `general.forcing_opening_2c`)
  and its `.bbsa` map ("1m opening allows 5M"; the system category's
  derived default for the forcing 2♣).
- **The openings:** standard practice (longest suit, higher of two
  five-card suits), as BBA's Basic-Bridge card plays them; not yet cited
  to a book.
- **Unread answer to a quantitative 4NT:** Rick, 2026-11-06
  (bridge-classroom-bug-artifacts #94); 6NT as the reading of the answer
  is standard practice (a five-level suit accepts and offers a strain),
  not yet cited.
- The unbalanced strong cut as one tuning pair shared with strong-openings.bid: Rick, 2026-12-07.
- Minimum lengths from the card: Rick, 2026-12-05 (numeric fields; third seat follows `min_length_3rd_4th`; 4-4 majors open a minor in four-card-major styles; 1♦ 4+ makes 1♣ could-be-short, announced; no alert for a third-seat four-card major); runs in `bcc-worktrees/minlen-runs/`.
- ACBL Alert Procedures (the 1♣ announcement "could be short" and its pre-alert): our reading, as in alerts.toml.
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB, Rick 2026-11-25: "The openings against GIB's tree".
- Rebalance step 3 style A/B (2026-12-03): `compare --set` on 100k random deals against `rebal-games-runs/b4dac89.json`, `errors_diff.py`; runs in `bcc-worktrees/rebal-compete-runs/`.
- Light third- and fourth-seat openings (2026-12-03): Larry Cohen,
  "Things you can do in third seat" (seminar notes,
  https://bridge-tips.co.il/wp-content/uploads/2012/10/%E2%80%93-THINGS-YOU-CAN-do-in-third-seat.pdf,
  read 2026-12-03): third seat may open a hand not worth a normal
  opening, and partner must allow for it; the 10-11 HCP floor and "two
  of the top three honours" are ours, not his. The rule of 15 (Pearson
  points, after Don Pearson): Larry Cohen, "Rule of 15 and CRIFS"
  (https://www.larryco.com/bridge-articles/rule-of-15-and-crifs, read
  2026-12-03), for borderline fourth-seat hands; our 10 HCP floor is
  ours. Measured with `compare --ns-set/--ew-set` on 100k random deals;
  runs in `bcc-worktrees/light34-runs/`.
- Fourth seat, normal openings open (2026-12-04): Rick's ruling, after
  Larry Cohen, "Rule of 15 and CRIFS"
  (https://www.larryco.com/bridge-articles/rule-of-15-and-crifs, read
  2026-12-04): the rule (and his CRIFS replacement) is for borderline
  hands, "10, 11, 12 HCP"; he does not use it to pass a normal opening.
  Where the floor sits (our `min_open` count) is ours, not his.
- 1D played as 4+, three only 4=4=3=2, in the rules (not the reading): Rick, 2026-12-22 (the 96% is his figure). Paired targeted run and `compare --limit 50` tripwire in the PR.
- 2026-12-24: the 2026-12-24 KK-vs-2/1 Rusty-Rusty match (10,000 boards, pavlicek 8000000, pack ce1d2dc4; the no-rule positions grouped by auction in rusty-bidding-bot `.rbb-cache/gap-hunt/2026-12-24/fixes/ranked.md`): 121 no-rule passes of a balanced 10 on the KK card.
- 2027-01-01, partner placed the game: Rick (close gaps only; no range, floor or priority changed); standard practice, not yet cited (the captain's placement ends the auction, the other hand passes unless it has a slam try or a long suit); corpus boards 41 and 55 (Constructed Competition, first 100).
