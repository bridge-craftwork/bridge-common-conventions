# superaccept-doubleton (`superaccept-doubleton.bid`): notes

BBA's "Extended acceptance after NT" (card field
`notrump.jacoby_transfers.super_accept_doubleton`). Opener super-accepts with
four trumps, a maximum and a doubleton. Cases: in `jacoby-transfers.test`
(responder's side).

## Guidance

- Over 2D: **2S with 4+ hearts, 16+ and a doubleton spade; otherwise 2NT**
  (a doubleton elsewhere). **With the queen in the spade doubleton (Qx, KQ,
  AQ), 2NT** as BBA plays it (Rick, 2026-09-21).
- Over 2H: 2NT with 4+ spades, 16+ and a doubleton.
- Both are artificial: never a place to play.

## Evidence from BBA

Jacoby_Super-Accept (500 boards): 81.7% of calls agree, 30.8% identical
auctions, 33.8% the same contract. When this module was added (fa9e091)
those were 73.0% and 0% identical.

Over `1NT P 2D P`, opener with four hearts and two spades (21GF-DEFAULT
corpus):

| Spade doubleton | BBA 2S | BBA 2NT |
|---|---|---|
| xx | 15 | 0 |
| Jx, Kx, Ax, KJ, AJ, AK | 71 | 0 |
| **Qx, KQ, AQ** | 0 | **22** |

## Gaps (not built yet)

- **Cuebids after the super-accept.** After 2NT, BBA's responder bids 3C:
  "Cue bid, a ♣ stopper" by EPBot's own meanings, not a relay. Opener cuebids
  in turn (3D, "a ♦ stopper"), or returns to 3M, "denies stoppers" in the
  suits skipped; then 4NT or game (263 corpus deals). We bid game or sign
  off instead.
- Opener's rebids after responder's 3m over the super-accept.

## Fixed (2026-09-21)

- Responder could pass the artificial 2NT: after the super-accept, the
  sign-off measured notrump points, and a five-card suit with invitational
  values had no rule. With a known fit, the sign-off now uses suit points,
  and invitational values bid game. Corpus: artificial contracts 87 → 18.

## Questions

- Cuebidding after a super-accept: build it (with controls, not
  stoppers?), or keep bidding game directly?

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

A maximum 4-3-3-3 bids 2NT, since the jump to three of the major is the
minimum. Brill "Superaccept, no doubleton": `max and ExplicitShape ==
'3=4=3=3'`; over 2H "Superaccept, max": `max and ExplicitShape == '4=3=3=3'`;
"Superaccept, doubleton": `max and S <= 2 and hearts > 3` (we keep 2NT with
Qx of spades, as for BBA). Not seen in the cache: what Brill bids with a
maximum, four trumps and a minor doubleton (we bid 2NT).

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): see jacoby-transfers.notes.md.

## The Brill card names the doubleton (2026-12-02, brill-conv)

Brill's "Superaccept, doubleton" names the doubleton at the cheapest level: over 2♦ 2♠, 3♣ or 3♦; over 2♥ 3♣, 3♦ or 3♥ (`max and C <= 2 and hearts > 3` at 3♣), after a 1NT overcall too (partner's 3♣ super-accept in the Brill problem boards was passed). 2NT stays the 3=4=3=3 / 4=3=3=3 maximum and 3M the minimum with four. The generic 2♠/2NT doubleton forms are off on the Brill card.

## Rick's doubleton scheme (writeup 2026-12-14), the default

The setting is `bidding_conventions/jacoby_transfers:super_accept_style`
(`doubleton`, the default, or `extended`, BBA's scheme as before). It acts only when
the card bids doubletons (`super_accept_doubleton`, "Extended acceptance after NT" in
the .bbsa; off on 21GF-GIB, which keeps GIB's tree: the jump to 3M) and not on the
Brill card (`jump_minimum`, which keeps its own scheme). The `bba` tuning
profile sets `extended`. No .bbsa key: BBA has no such choice, so the map is untouched.

**Opener** (all show 4+ trumps and a maximum, the existing floor: 17+ or a good 16):

| 1NT-2D (hearts) | 1NT-2H (spades) |
|---|---|
| 2S spade doubleton | (2S is the plain completion) |
| 2NT 4-3-3-3 | 2NT 4-3-3-3 |
| 3C club doubleton | 3C club doubleton |
| 3D not bid | 3D diamond doubleton |
| 3H diamond doubleton (the jump) | 3H not bid |
| (2H plain completion) | 3S heart doubleton (the jump) |

With two doubletons the cheaper call. A 4-4-4-1 maximum has neither a
doubleton nor 4-3-3-3 and completes. BBA's queen-in-a-doubleton exception does not apply.

**Responder** after any super-accept below the jump (2S, 2NT, 3C over
2D; 2NT, 3C, 3D over 2H):

- the retransfer, 3D over hearts and 3H over spades, with every hand that
  wants to play the major or bid game: opener bids 3M, then responder passes
  (sign-off, about 0-6 HCP, 0-7 total points: `strength is signoff`) or bids 4M
  (game: `strength >= invite`, which after a maximum opener is 8+ total, 7+ HCP with
  a fifth card). Opener is declarer both ways.
- no direct 4M: the direct 4M rules, the 2NT invitations ("invitational, 8
  total, exactly 5") and the 4M slam try are off after a super-accept, because
  responder would become declarer, and with the maximum shown there is nothing left to
  invite with. No named threshold was added: the bands are the existing
  `strength` primitives (`signoff`, `invite`), which already measure against the
  opener shown.
- a direct 3M is a slam try with the fit agreed (`ask=slam_try`, shows 5+ trumps and
  `strength(suit_points, points, top) >= slam_invite`); opener cue-bids as after
  the 4M slam try, or bids 4M. Never 4NT keycard until the suit is agreed;
  4NT after 3M/4M is the existing keycard machinery.
- 3D over 2D-2S/2NT/3C was "second suit, game forcing, 4+ diamonds"; it is the
  retransfer now. A game-forcing 5-4 hand bids the retransfer and then 4H, or the 3H slam
  try: with 4+ trumps found, the second suit adds nothing. Clubs stay natural
  where they are not opener's call.
- after the jump (3H over 2D, 3S over 2H) opener has named the major: responder
  passes (sign-off) or bids 4M with `strength >= invite`.

**Meanings and flags.** The doubleton bids are `alert`, `artificial` as BBA's
module; the retransfer is `alert`, `artificial`, `forcing=round`, `ask=retransfer`
(opener's completion is its answer). The old 4M after a super-accept was
read through the slam-try rule (`ask=slam_try`, which the engine counts as
an invitation), so a plain game bid carried an `inv` chip: the game reading
lost the tie on descriptiveness (jacoby-transfers.bid `4M ... opposite a
super-accept`, "not how partner reads it"). Pack side, the 4M rules are gone after a
super-accept so the chip cannot appear; the chip itself is the engine's
(`rbb` review.rs `is_invitation` counts `slam_try`): a slam try is an
invitation to slam, so the flag stays correct where the slam try is meant. Not changed.

**Bug (2026-12-14).** base.bid's "never pass out our own artificial bid"
fallback (`passes_out_artificial`: our side's last bid artificial, RHO
passed) fired for opener after `1NT P 2D P`, because the transfer is the
artificial last bid of our side. It offered 3C/3D (and 2S, 2H) at priority -60, "runout, our best known fit" with NAT meaning, and
partner read opener's calls that no rule made (3C/3D when not a super-accept) by it.
Fix at source: the context adds `!asked`: a question partner asked and I
have not answered is not a contract nobody chose. Doubled and contested cases keep
the runout (1NT P 2D X P P: 2H; tests in jacoby-transfers.test).

**Is it a published scheme?** Not that I can cite. It resembles BBA's
"Extended acceptance after NT" (a super-accept naming the doubleton) (and the Brill card's
doubleton bids, below); the jump naming the transfer suit's own doubleton,
2NT as 4-3-3-3 and the retransfer sign-off I cannot match to a published
source I know. Retransfers after a super-accept may exist in print; I have no citation. Cited as Rick's writeup 2026-12-14, no outside source.

**Questions for Rick.**
1. 2NT after 1NT-2D-2S (a super-accept) is unassigned now: choice of games with 5M332
   (3NT or 4M by opener) or a slam relay? Not built.
2. The direct 3M slam try: opener answers with cue bids written for a 4M jump
   (4S, 5C, 5D, 5H) or 4M. Cheaper cue bids at 3S/4C/4D are not used. Wanted?
3. 4-4-4-1 maximum completes. Better to super-accept by naming the singleton?
4. With two doubletons, the cheaper call: confirmed by Rick, 2026-12-14.
5. Should the retransfer also work after a plain completion when responder
   has changed his mind? (Not built.)

## Rulings, 2026-12-14 (Rick, second round), and the 4-4-4-1 note

- 2NT after the super-accept 1NT-2D-2S is responder's slam interest: opener
  cue bids, cheapest first (3C, 3D, 3S; 3H with no control), responder stays
  captain (control-bids.bid takes over) and opener makes no slam decision.
  Over the other super-accepts 2NT is not available (opener's own call over
  2H), so slam hands there go on with the existing machinery (4NT keycard in
  the agreed suit). A direct 3M is unassigned; nothing needs it.
- A 4-4-4-1 maximum completes the transfer: Rick says it is rare and needs a
  singleton A, K or Q (a 1NT opener with a singleton king or queen is not a
  maximum shape).
- With two doubletons the cheaper call: confirmed by Rick, 2026-12-14.
- The earlier draft's direct-3M slam try, the opener answer rules for it and
  the 4M-no-slam edit were removed.

## Measurement (2026-12-14, rbb 0.25.0, rules = this branch)

Scratch files are in the session scratchpad (`ab/`); commands: `rbb compare
Jacoby_Super-Accept Jacoby_Transfer 1N_5M_and_6m 1N --pbs ... --rules <pack>
--par --ns-set bidding_conventions/jacoby_transfers:super_accept_style=extended|doubleton`
(2000 corpus boards, NS plays the variant alone), scored with
`probes/tools/errors_diff.py base variant` (p default).

- **Self A/B, extended -> doubleton, the 1NT side (2000 boards, 349
  changed): VERDICT +56.6 IMPs of the actor's contract errors p-weighted
  (+0.16/board), halves +32.5 / +24.2, agree.** Taken as doubled (p = 1):
  +43 (halves +27 / +16). Distance from par +46, side IMPs +70; doubling
  errors of the other side -34 (not the verdict). By first differing call:
  1NT-2D-2NT -> 3C (club doubleton) +29, 2NT -> 3H (diamond doubleton) +12,
  1NT-2H-2NT -> 3C +12, 2NT -> 3D +6; 1NT-2H-2NT -> 3S (heart doubleton)
  -30 (36 boards) is the one group that loses and is worth a look.
  Caveat: an early run (jump 3M reached by a slam hand, responder bid 4M
  directly) lost -42; I fixed that rule (4M after the jump excludes slam
  strength, `strength<slam_invite`) and re-measured on the same boards, so
  the +56.6 is in-sample for that one fix. Read it as "no loss", not as a
  tuned estimate.
- **Setting off tripwire (style = extended against origin/bottom-review,
  runout fix only): 0 boards changed**, on the four transfer scenarios (2000
  boards) and on all scenarios `--limit 50` (17205 boards). The bug moved
  readings, not calls, on this corpus. (An earlier variant of the fix,
  `!asked` for any question, changed one board outside transfers,
  Slam_After_Major_Fit 24, 1NT-2S-3C-4C-4H where responder passed opener's
  cue bid instead of 5C; the shipped fix names transfers only.)
- **Default-on (doubleton) against origin/bottom-review, all scenarios
  `--limit 50`: 59 of 17205 boards changed** (27 Jacoby_Super-Accept, the
  rest transfer scenarios); all are first differences at the super-accept:
  2NT -> 3C 21, 2NT -> 3S/3D/3H 23, 3M -> 2NT 5, and a few responder
  calls. Scored: -29.0 IMPs p-weighted (halves -40 / +11, differ), a
  59-board sample dominated by the loss group above; the 2000-board A/B is
  the verdict, this is the tripwire.

## Follow-up, 2026-12-14: the losing 3S group

The first A/B lost on 1NT-2H-2NT -> 3S (heart doubleton), -30 on 36 boards.
Cause, a bug: after the jump (3S over 2H, 3H over 2D) my "4M, opener named
the major" rule (jacoby-transfers.bid) was priority 1, level with the
keycard ask, and won on descriptiveness, so a 13-HCP five-spade responder
bid 4S where the base auction (2NT, 4NT) reached 6S (Jacoby_Super-Accept 239,
34, Jacoby_Transfer 168). Responder read 3S correctly; he stopped in game
and missed slam. Fixed by dropping that rule to priority 0, so the slam
rules (priority 1) decide first. Re-measured the same 2000 boards,
extended -> doubleton, the 1NT side: **360 changed, VERDICT +140.8 IMPs
(+0.39/bd), halves +68.6 / +72.2, agree** (p = 1: +119, halves +64 / +55);
the 2H-2NT -> 3S group is +7 now. The earlier figure (+56.6) is superseded.
Same caveat: the fix was made after seeing these boards. Tests: the 4NT after
3S and 4H after 3H cases in jacoby-transfers.test.
Two doubletons: the cheaper call is confirmed (Rick, 2026-12-14).

## Sources

- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- **The convention:** BBA's "Extended acceptance after NT" `.bbsa` key,
  as BBA plays it; learned from BBA's auctions, not from a published
  description. Not yet cited to a book or article.
- **Rick's rulings:** with the queen in the spade doubleton, 2NT as BBA
  plays it (2026-09-21).
- **BBA evidence:** the Jacoby_Super-Accept corpus, and the 21GF-DEFAULT
  corpus table of opener's call by spade doubleton ("Evidence from BBA").
  BBA's cue-bid meanings after the super-accept come from EPBot's own
  alerts. No `probes/*.toml` spec yet.
- **Corpus measurements:** agreement when the module was added (fa9e091)
  and the 2026-09-21 fix (artificial contracts 87 to 18).
- **Where we differ:** no cue bids after the super-accept; we bid game or
  sign off (Gaps).
- Brill's `/explain` (brillservice.aalborgdata.dk, cached in rusty-bidding-bot `.rbb-cache/brill-service/explain/`), fetched 2026-12-02 for the brill-conv branch; Rick 2026-11-28: the Brill card follows Brill (grid fill-in decisions); docs/reviews/2026-11-27-call-grid.md and 2026-11-27-brill-gaps.md in rusty-bidding-bot.
- **Rick's writeup 2026-12-14** (the doubleton scheme, retransfer sign-off, strength rulings): his own words, no outside source; where it differs from BBA's Extended acceptance: 2NT is 4-3-3-3 only, the jump names a doubleton, no spade-queen exception.
