# soloway (`soloway.bid`): notes

Soloway jump shifts (`general.soloway.play`): responder's jump to
two of a higher suit over 1♣, 1♦ or 1♥ is game forcing and shows one of
GIB's four hand types. The jumps are in `responses.bid` (`soloway_js`);
the continuations here. Cases: `soloway.test`. Scenarios:
Soloway_Jump_Shift and Soloway_Jump_Shift_Type-1..4 (21GF-SPECIALS2).

## Structure

- Types (4+ controls each): (1) six cards with four of the top five, 17+
  total points, no side four-card suit; (2) a solid suit (AKQJ), 17+;
  (3) five cards with three of the top five, 18+ HCP, 5-3-3-2 or 6-3-2-2;
  (4) five cards with three of the top five, four-card support for
  opener, 17+ support points. Suit tests as in the scenario's own script.
- Opener: raises with four, or three with an honour (priority); rebids
  his suit with five or more; shows a side suit with two of the top three
  honours; else 2NT.
- Responder: raises opener's suit (type 4), rebids his suit (types 1-2),
  or bids 3NT (type 3). From there the agreed suit leads to slam/.
- On a card with Soloway, strong jump shifts are off; weak ones win if
  both are set (no PBS card does).

## Corpus (Soloway_Jump_Shift*, 2026-10-05)

Same final contract as BBA on 38 of the first 250 boards (50 a
scenario) before (strong jump shifts), 76 after. With the jumps but
without the continuations calls agreed 73.1% (all 2,500 boards), with
them 78.3% (NS 48.1% to 58.4%). Remaining divergences at the jump, all
**BBA style**, not changed (GIB's definition is the spec):

- BBA never jumps 1♣-2♦ with 17 HCP (all 2♦ jumps have 18+), where GIB's
  "17+ total points" does.
- BBA does not jump with a balanced hand and a five-card major (type 3):
  1♦-1♥, then NMF/Roudi.
- BBA does not jump with a side four-card suit even with a solid suit
  (type 2), nor with a five-six two-suiter.
- With four clubs over 1♣ BBA raises (inverted 2♣) instead of type 4.
- Opener: BBA rebids a five-card minor (we do too; GIB says six) and
  raises three cards only with an honour (we follow BBA).

## Gaps

- After opener's 3♣ rebid and responder's 4♣, opener's keycard 4NT and a
  5♦ answer leave no sign-off below 5♦; we pass 5♦ (about 30 boards in
  these scenarios; a slam/ issue, rkcb-1430.bid).
- Soloway extended (`soloway_extended`) not built.

## Type 4 with a splinter (grid round, 2026-12-02)

After 1m–2M (Soloway)–2NT, a new suit below three of responder's major shows four of opener's minor and at most one card there, not a singleton king, queen or jack (an honour singleton shows type 4 plainly, soloway.test). Opener bids 3NT with the suit held, else agrees his minor.

## Follow-ups (audit of 2026-12-14, branch `soloway-followups`)

An audit of the continuations against the cited sources found the jump
itself right and the follow-ups wrong: generic 2/1 rules answered the
Soloway auctions beside soloway.bid and partner read the calls by the
generic meanings. Cases: `soloway.test`, "Soloway follow-ups".

Rick's principle (2026-12-14): where a convention defines specific
follow-up meanings, its rules outrank the generic standard and system rules
in that auction. Item 1 below implements it (the reference case). Rick's
rulings on 1M-2S-2NT: 4NT stays keycard, no solid-suit 4C/4D splinters,
3S keeps our "long good suit" meaning, 5NT/6NT/7NT where they fall out.

1. **Generic blocks gated off strong jumps.** `rebids.bid` (1M-2x opener
   block, and the minor's "18-21 with six or more, to play" 3NT, item 8)
   and every `after 1y (P) 2x ...` block of `responder-rebids.bid` that
   excluded only the weak jump (`!(wjs_on, two_level_jump(x, y))`) now
   exclude any jump shift (`!partner.jumped`, `!two_level_jump(x, y)`):
   the weak ones are in weak-jump-shifts.bid, the strong in soloway.bid.
   Consequences gone: 3NT read as 18-19 balanced, "game, 11+" read for the
   balanced type's 3NT, "minimum, no game" Pass after 2NT, the generic 3M
   slam try and 4M. The coordinator's GIB map (2026-12-14) lists the same.
2. **Opener's 3M is six or more, five cards bid 2NT** (GIB; minors keep
   BBA's five-card rebid, item 9 unchanged there). With 3M for five, the
   2NT was unreachable and the engine read it by exclusion as "exactly
   three poor spades, 10-11 HCP", so responder's balanced AKJ95 asked for
   keycards in spades. 3M(6+) has priority -1 so that agreeing the suit
   with slam interest (slam-entry.bid) still comes first (rebids.test:278).
   Deviation from BBA (rebids a five-card major); GIB-faithful.
3. **The balanced type's 3NT** (both groups): `balanced, hcp=18..19, the
   unbid suits stopped` (`sol_stopped`), so opener reads 18-19 and counts
   (4NT quantitative with 32-33, 6NT with 34, over-3nt.bid). 20+ balanced
   is left as is (item 7, Rick's ruling): it fails this rule and bids the
   base 3NT.
4. **After opener shows a side suit** (1D-2H-2S): the one-suiter rebids
   its suit and the balanced type bids 3NT, by soloway.bid (the generic
   blocks were outranking them). The one-suiter's rebid has priority 2,
   ahead of the keycard ask counted from opener's six-card rebid.
5. **Type (a) with no side four-card suit: reverted.** Reverted by Rick's
   ruling, 2026-12-14: 6-4 and 6-5 one-suiters still jump (measured −113
   unbiased, −180 on S-SJS, halves agree). GIB type 1 and Walker want it (`second_longest<=3` on the
   six-card branch, so AKJ5.AKQ952.42.3 would bid 1H), but it cost -113.0
   IMPs on the unbiased set (96 boards, halves agree) and -180.0 on S-SJS
   (104 boards, halves agree). 6-4 and 6-5 hands jump, as before; the tests
   assert that.
6. **Responder's jump to 4M**, solid suit (AKQJ, six cards) and 18 HCP at
   most, after opener's 2NT or 3m: GIB "jumping to game with a minimum and
   solid suit"; ACBL Mike's Advice "a solid suit without any useful side
   control"; Walker 14-16 (type 2). The 18 is our floor 17 plus one.
   Not written: GIB's 4C/4D solid-suit splinters, 4NT quantitative
   20-21, 5NT, 6NT/7NT ranges (4NT stays the keycard ask until Rick rules).
7. **The fit type's splinter after a major opening** (1H-2S-2NT-3C/3D,
   GIB "4+ heart support, splinter"): was limited to minor openings.
   Opener agrees the major (no 3NT with a stopper: the fit plays in the
   major).

Left as is: item 7 of the audit, balanced 20+ (Rick's ruling); item 9, the
five-card minor rebid follows BBA; item 10, the minor's jump to 6D skipping
the cue bids.

### Measurement (2026-12-14, rbb of rel025, `compare --par-all`, p default)

VERDICT = the actor's contract errors, IMPs, positive = fewer; "/bd" is
per changed board (errors_diff); halves = even/odd boards. Sets S-SJS
(2,000), S-SJS2 (1,681), S-SJS3 (1,690). A = this branch with Soloway off
(PR 283's tuning: `soloway_types=false`, `plain_hcp_min=15`), C = this branch.

| set | changed | A -> C | halves |
|---|---|---|---|
| S-SJS | 980 | -437.1 (-0.45/bd) | -273.1 / -164.1 agree |
| S-SJS2 | 863 | -319.0 (-0.37/bd) | -105.8 / -213.1 agree |
| S-SJS3 | 850 | -691.8 (-0.81/bd) | -276.7 / -415.1 agree |
| pooled | 2,693 | -1,447.9: -0.54 per changed board, -0.27 per population board (5,371) | |

The first differing calls are the jump shifts themselves (2S -> 1S, 2H ->
1H over 1C/1D), not the follow-ups. The follow-ups against the unmodified
bottom-review (C0 -> C): -268.6 on 231 changed boards (-1.16/bd; S-SJS
-142.0, S-SJS2 -51.8 with halves differing, S-SJS3 -74.8), of which item 4
(no side four-card suit, so 6-4 hands bid one of the suit) is -180.0 on 104
boards (-1.73/bd, all halves agree); the five-card major 2NT (item 2) is
0.0 contract errors. Without item 4 the pooled follow-ups are about -89.
Item 4 was ordered by the audit (GIB type 1, Walker); the measurement
says jumping with the 6-4 was better here. Reverted (see item 5); these tables are for the branch with item 4.
Note: A here differs from the earlier A (e466c2d), so -0.27 is not
comparable with the earlier -0.123.

### Unbiased set (2026-12-14, after merging bottom-review 56a7abc)

S-SOLU (1,333 deals, responder 17-24 with a 6-card suit with 7+ HCP in it
or a 5-card suit with 6+ HCP in it) and S-SOLN (667, the same at 15-16),
Pavlicek `1M@11`, dealer N, opener 12-19, East-West unrestricted
(`sol-unb/sets.sh`). Arms by `--rules-at`: C0 = bottom-review, C = this
branch, C4 = C without item 4, A = C with PR 283's tuning (Soloway off).
Population 2,000; "/changed" is errors_diff's per changed board.

| arm | changed | VERDICT | /changed | per pop | halves (U / N) |
|---|---|---|---|---|---|
| C0 -> C | 200 | -101.0 | -0.51 | -0.051 | agree (U); N 1 board |
| C0 -> C4 | 146 | +12.0 | +0.08 | +0.006 | differ (U) |
| C4 -> C | 96 | -113.0 | -1.18 | -0.057 | agree |
| A -> C | 914 | -275.0 (U -131.9, N -143.1) | -0.30 | -0.138 | agree |
| A -> C0 | 968 | -174.1 (U -31.0, N -143.1) | -0.18 | -0.087 | U differ, N agree |

Reading: the follow-ups other than item 4 are neutral here (+12); item 4
(a 6-card suit with a side four-card suit no longer jumps) costs -113 on 96
boards, the same sign as on S-SJS. Soloway at 17+ costs little against the
plain jump (A -> C0 on S-SOLU -31.0); the 15-16 near-misses carry the
loss (S-SOLN -143.1), the hands the 17 floor sends to the one level. Top
first-differing calls, A -> C: 1C P 2D -> 1D (-98), 1D P 2H -> 1H (-70 and
-96), 1H P 2S -> 1S (-57), 1C P 2H -> 1H (-58), 1C P 2H -> 1S (-51); C4 ->
C: 1C P 2D -> 1D (-63), 2H -> 1H (-40), 2S -> 1S (-21), 1D P 2H -> 1H
(-19), 1H P 2S -> 1S gains +41.

### Why A moved (reconciliation)

The earlier -0.123 per population board was bottom-review against
e466c2d (before #260). A clean #283 arm on the same base (1466384, PR 283
applied) against 1466384 on S-SJS, S-SJS2, S-SJS3 is -388.4 on 2,676
changed boards: -0.145 per changed board, -0.072 per population board.
The jump itself is the same in both A's (5+ suit, 15+, as e466c2d), but
#283 keeps #260's 3NT stopper fix, #266, #272 and soloway.bid's rebids,
so the arms differ. My first A (-0.22 against C0, -0.27 against C) was this
branch with Soloway off, and this branch's follow-ups (the generic rebids
gated off every jump shift) also improve the plain 15+ jump: that A is
better than #283's, which inflates the gap. The FSF agent's -230.5 was
fsf-sol-measure 4bb3248 -> its HEAD: both arms had `soloway_types=false`
(the merged #283), so it measures their FSF changes, not Soloway on
against off.

## Sources

- **GIB system notes, "Soloway Jump Shifts"**
  (https://www.bridgebase.com/doc/gib_system_notes.php#Soloway_Jump_Shift):
  the four types and both players' rebids. convention-card
  `spec/conventions/bidding_conventions/soloway.toml` cites the same page.
- Rick's ruling, 2026-12-14: item 4 (type (a) with no side four-card suit, `second_longest<=3`) stays reverted. Reverted by Rick's ruling, 2026-12-14: 6-4 and 6-5 one-suiters still jump (measured −113 unbiased, −180 on S-SJS, halves agree).
- **BBA evidence:** the Soloway_Jump_Shift* corpus (2,500 boards): the
  BBA-style differences above; opener's raise needs an honour with three.
- Call grid, 2026-11-27 (rusty-bidding-bot docs/reviews/2026-11-27-call-grid.md, branch `undefined-calls`): GIB's tree and Brill's named rule sets define the call; Rick, 2026-12-02: fill the basic holes before the rebalance.
- **Soloway follow-ups (2026-12-14):** ACBL Mike's Advice (https://www.acbl.org/?p=4058: 1C-2S-2NT-4S a solid suit with no useful side control); Bridge Bum (https://www.bridgebum.com/soloway_jump_shifts.php); Walker (https://kwbridge.com/js.htm: type 2 jumps to 4M, 14-16, "good controls"; type 1 with no four-card side suit); GIB system notes ("jumping to game with a minimum and solid suit"; fit type bids its short suit); the coordinator's GIB map of responder's calls after 1H-2S-2NT. Deviations: five-card major opener bids 2NT (GIB, not BBA); the solid-suit jump is limited by HCP 18, a number of ours; 3NT read 18-19 where GIB says semi-balanced 18-19 and 4NT quantitative 20-21 is not built.

- Rick, 2026-12-14: Soloway is an available setting, not the 21GF-DEFAULT default (weak jump shifts are, weak-jump-shifts.notes.md). These continuations apply where the card plays Soloway (the `soloway` setting, the gib/bba/brill profiles, the SAYC and Acol cards).
