# minor-transfers (`minor-transfers.bid`): notes

Responses to 1NT with a long minor. One card field,
`notrump.minor_transfers`, chooses the treatment. Cases:
`minor-transfers.test` (a section per treatment).

## Guidance (Rick, 2026-09-21)

- **relay** is the default: 2S relays to 3C, and responder passes or
  corrects to 3D.
- **four_way**: 2S shows clubs and 2NT diamonds. Opener shows good support
  (Kxx or better) by bidding the step below the suit (2NT over 2S, 3C over
  2NT); bidding the suit denies it. This is how Rick plays it.
- **four_way_reversed**: the same, with the two answers swapped (the suit
  shows good support).
- **two_s_three_c** (named `bba` until 2026-12-08): BBA's own
  treatment (below).
- **two_nt_three_c** (2026-10-13): 2NT transfers to clubs, 3♣ to
  diamonds, any strength, opener always completes; 2♠ stays free for
  Minor Suit Stayman. BBA's 21GF-MSTandMSS, derived on import from its
  `1N-2N transfer to clubs` and `1N-3C transfer to diamonds` keys
  (convention-card PR #55). The rules moved here unchanged from
  minor-suit-stayman.bid, which had read the two `notrump.transfers.*`
  switches while the field had no value for the pair. Not offered over
  a 2♣ overcall (`vs_2c`): it never was; open question.
- Treatments are card choices, not separate conventions; only the calls
  that differ are written per treatment (LANGUAGE.md, "Treatments").
- Another variant Rick mentioned, not built: a 2S range ask, where 2S is
  weak with clubs or a notrump invitation, and opener bids 3C with a maximum
  and 2NT otherwise.

What we build on top:

- The transfers are for weak and invitational hands with no five-card
  major. With a five-card major, transfer to the major first; with game
  values, bid 3NT.
- After a minor transfer, responder plays the minor at the three level, or
  bids 3NT: with game values, or with invitational values opposite good
  support (the minor should run).
- With four-way transfers 2NT is not natural. Invitational hands without a
  major go through Stayman and bid 2NT next (`stayman.bid`), and the natural
  2NT (`one-nt.bid`) is off.

## Evidence from BBA

BBA's cards set the treatment through several switches: 21GF-DEFAULT
and 13 other PBS cards have `1N-2S transfer to clubs` and
`1N-3C transfer to diamonds`, which import as `two_s_three_c` (as `bba`
until convention-card's map follows the rename; the pack reads both). In the corpus BBA's
opener always completes (3C or 3D, no super-accept). Responder passes when
weak (43 and 56 deals) and bids 3NT when invitational or better (22, 23).
With a five-card major and a six-card minor BBA transfers to the major
(616 calls).

Other switch combinations (Minor Suit Stayman over 1NT, 3C Puppet
Stayman, 2S clubs alone) import as `none`: we do not know how BBA plays
them.

Corpus, when this module was added: +752 calls agree with BBA, 1 fewer.

## Gaps (not built yet)

- Slam tries and game-forcing hands with a long minor.
- The 2S range ask.
- Interference over the transfers.

## Under interference (2026-09-23)

A 2♣ overcall of our 1NT takes none of these calls away, so
`after 1N (2C) when vs_2c` repeats each treatment's opening call and
opener's answer. The only change is a **five-HCP floor**, the same one
the major transfers picked up: BBA does not enter at the two level over
their 2♣ with nothing.

Over a *double* there is no minor transfer written. On the cards that
keep transfers on over a double (Basic-Bridge, 21GF-GIB) the minor
transfers are off, so a weak hand with a long minor has nowhere to run
and passes, which is what BBA does. A card with both on would want
these rules here too.

Evidence and numbers: `nt-interference.notes.md`.

## Length points (2026-09-23)

With `points` counting length a six-card minor adds two points, so
`5.K73.QJ9542.J83` (7 HCP) is 9 — invitational, no longer weak:

- **relay / none**: the relay stays for weak hands (0–7 total points);
  invitational hands with a long minor bid the natural 2NT
  (`one-nt.bid`, see its notes). Before, this hand had no rule at all.
  9 HCP and six diamonds (11) bids 3NT.
- **four_way**: Stayman's "invitational without a major" clause (for
  2NT) now excludes a six-card minor, `C<=5, D<=5`: that hand transfers,
  as designed, and bids 3NT opposite good support.
- Test hands for the weak sequences were changed to genuinely weak ones
  (`5.J73.QJ9542.832`); the 8-HCP `5.Q73.J83.AQ9542` is now 10 and bids
  3NT directly.

The corpus has no `relay` or `four_way` card, so these are measured only
through the `none` cards, where every option was within 10 IMPs.

## Convention score: the switch (2026-10-07)

The conv-ab run reported the convention unmeasured: only 9 of our
auctions changed with it "off". The rules were not at fault; the off
switch was. `probes/conv-ab.toml` set `notrump.minor_transfers=none`
and `notrump.minor_transfers.over_2nt=false`, but `minor_transfers` is
derived on import from BBA's `1N-2S/2N/3C transfer` keys
(`notrump.minor_transfers.two_s_clubs`, `two_nt_clubs`, `two_nt_diamonds`,
`three_c_diamonds`) and already reads `none` on 21GF-MSTandMSS
(Minor_Suit_Transfer's card), whose 2NT/3♣ transfers
minor-suit-stayman.bid reads from those keys. Setting it to `none`
changed nothing there, and the exported off card kept the keys, so
BBA went on transferring too (only its 2NT key changed). The off list
now also clears the four `transfers.*` keys, which switches both
engines. (Since 2026-10-13 21GF-MSTandMSS reads `two_nt_three_c`, and
`minor_transfers=none` alone switches our side off.)

Measured (Minor_Suit_Transfer, 2N_and_1_Minor): **+0.60 IMPs per
changed board** (Rusty's gain +378, BBA's +59; 528 changed boards, 499
of ours; halves +54/+265, agree): good.

## The relay's ask kind is `mt_relay` (2026-12-17)

The 2S relay to 3C set the pending ask kind `relay`, which is also the kind of the KK Relay
asks (`sets relay=`), so `when answered relay` ("clubs, play here") was live after every KK
answer and passed 7D in a KK auction (Rick's report, Strong_Club_&_8+_Resp board 1;
kk-relay.notes.md, the slam stop). The kind is now `mt_relay`, as modified-jacoby-2nt's
asks became `mj_relay` for the same reason. Nothing else reads it; the explanation text
treats any kind containing "relay" alike.

## Card schema 2.0

- (2026-10-30) Card schema 2.0 (convention-card ADR-0002): the enum became
  `notrump.minor_transfers.play` and `.style` (no `none`; off is `play =
  false`). The modules read `mtp` with default **true**, so a card silent on
  minor-suit transfers still plays relay, as before. 0 calls changed on
  `compare --limit 50`.

## Call-grid holes (2026-12-02)

With `two_nt_three_c` and `vs_2c`, 1NT (2C) 3C still transfers to diamonds. 2NT stays natural there, as in GIB's tree. GIB: "Minor transfer, 6+ D"; Brill: MinorTransfer. Source: docs/reviews/2026-11-27-call-grid.md in rusty-bidding-bot, branch undefined-calls (the "basic" holes that GIB and a named Brill rule set both define), GIB's tree from the gibrest archive, and Brill's /explain answers cached there.
## The minor splinters after the transfer (2026-12-02, brill-conv)

Style two_nt_three_c (the Brill card): beside grid-unc's 3♥/3♠ splinters, 3♦ after 1NT-2NT-3♣ and 4♣ after 1NT-3♣-3♦ are splinters (six of the minor, 0-1 there, game values), and 4m is a slam try (14+). Opener bids 3NT with the splinter suit stopped, else four (or, over 4♣, five) of the minor (Brill: "Splinter" after 1NT-2NT-3♣ and 1NT-3♣-3♦, 4♦ "Slam try").
## Splinters after the completion (grid round, 2026-12-02)

After 1NT–3♣–3♦ (and 1NT–2NT–3♣ on the same card) three of a major is a splinter: six of the minor, at most one card in the major, game values (10+ HCP). Opener bids 3NT with that suit held, 4m with a fit, nothing wasted and 16+, else 5m.

## Slam hands through the two_s_three_c transfers (rebalance step 4, 2026-12-03)

The style (then `bba`) capped 2S / 3C at invitational, so the splinters after
the completion (game values) were out of reach and 1NT-3NT held six or
seven of a minor and 14-20 (BBA: 1NT-2S-3C-4H, 1NT-3C-3D-4NT; 32 boards
-377 against BBA). The transfer now also takes a shortness with game
values and any 14+; after the completion 4m is a slam try (14+, no
shortness), and opener answers the splinters (3NT with the suit held,
4m with a fit and nothing wasted, else 5m) and the try (a control bid
with a fit and 16-17, or 15 with an honour in the minor; 5m declines;
the 1NT opener does not ask, Rick 2026-11-28). **+75 IMPs** (halves +6
/ +69, agree), par +73, 121 boards.

## The options (Rick, 2026-12-08)

The same table is in the definition
(`conventions/bidding_conventions/minor_suit_transfers/convention.toml`,
above `[treatments.style]`). Each row was checked against this module
with `rbb bid rules` (2026-12-08, the 21GF-DEFAULT card with the style
set, `jacoby_transfers:vs_2c` on for the 2♣ rows). Every style is for a
six-card minor and no five-card major: with one, transfer to the major
first.

| option | clubs | diamonds | opener's answer | notes |
|---|---|---|---|---|
| relay (default) | 2♠, then pass 3♣ | 2♠, then 3♦ over 3♣ | 3♣, always | Weak hands only (sign-off); invitational hands with a long minor bid a natural 2NT. Over their 2♣ (`jacoby_transfers:vs_2c`): the same, 5+ HCP. |
| two_nt_three_c | 2NT | 3♣ | Completes, always | Six or more, any strength, at most three in each other suit; 2♠ stays free for Minor Suit Stayman. After the completion: 3♦ (clubs) or 4♣ (diamonds) is a minor splinter, 3♥/3♠ a major splinter (game values, 10+ HCP), 4m a slam try (14+). Over their 2♣: 3♣ still transfers (5+ HCP), 2NT is natural. BBA's 21GF-MSTandMSS; the Brill card. |
| four_way | 2♠ | 2NT | The step below the suit (2NT over 2♠, 3♣ over 2NT) shows good support, Kxx or better; the suit itself denies it | Weak or invitational; 2NT is not natural, so invitational hands without a major go through Stayman. Over their 2♣: the same, 5+ HCP. |
| four_way_reversed | 2♠ | 2NT | The suit itself shows good support, Kxx or better; the step below denies it | As four_way. |
| two_s_three_c (was `bba`) | 2♠ | 3♣ | Completes, always; no super-accept | Six or more. Weak hands pass the completion; game values without a shortness bid 3NT at once. With game values and a shortness, transfer and splinter after the completion; with 14+, transfer and bid 4m, a slam try. Over their 2♣ the transfers still apply, 5+ HCP. BBA's 21GF-DEFAULT and 13 more PBS cards. |

**two_s_three_c, part by part, and where each part comes from** (git
log and blame of this module, and the sections below):

| part | the rule | source |
|---|---|---|
| 2♠ = clubs, 3♣ = diamonds, six or more | `2S`/`3C` after `nt1`, `C>=6` / `D>=6` | BBA's corpus: the `1N-2S transfer to clubs` and `1N-3C transfer to diamonds` keys of 21GF-DEFAULT and 13 more PBS cards (module added 2026-09-21, 4586843; "Evidence from BBA") |
| Opener always completes, no super-accept | `3C` over 2♠, `3D` over 3♣, the only answers | BBA's corpus (2026-09-21): opener completes on every deal |
| Weak hands pass | `P` "Play here" after `answered transfer(m)` | BBA's corpus (2026-09-21): responder passes when weak (43 and 56 deals) |
| With a five-card major, transfer to the major first | `H<=4, S<=4` on the transfer | BBA's corpus (2026-09-21): with five of a major and six of a minor BBA transfers to the major (616 calls) |
| Game values and a shortness: transfer, then splinter after the completion | the transfer's `hcp>=10, H<=1 \| S<=1` (12-03); the 3♥/3♠ splinters after `answered transfer(m)` (written 2026-12-02 in the grid round, c687c78, from GIB's tree and Brill, for every style) | **Our extension, 2026-12-03** (rebalance step 4, 45539c8): before it the transfer was capped at invitational, so this style never reached the splinters. BBA's slam auctions on the 100k (1NT-2♠-3♣-4♥, 1NT-3♣-3♦-4NT) showed the hole; the structure is ours |
| After the completion, 4m is a slam try, 14+ | the transfer's `hcp>=14` and `4{m}` "Slam try" (no shortness: `H>=2, S>=2`); opener's control-bid accept (a fit and 16+, or 15 with an honour in the minor), 5m declines, no ask (Rick, 2026-11-28) | **Our extension, 2026-12-03** (45539c8) |
| Over a 2♣ overcall the transfers still apply, 5 HCP floor | `after 1N (2C) when vs_2c ... style is two_s_three_c`, `hcp>=t_transfer_5_hcp_min` | BBA's corpus, 2026-09-23 (691a943, "Under interference" and nt-interference.notes.md): on the `vs_2c` cards BBA keeps the transfers and does not enter at the two level with nothing. The 12-03 extension did not reach it: over 2♣ the transfer is still capped at invitational |

Open: over a 3♥/3♠ splinter on this style, opener's `4{trump}` and
`5{trump}` answers name no call (the splinter sets no trump, as the
two_nt_three_c answers' explicit 4♣/4♦/5♣/5♦ do not need), so only 3NT
with the suit held is there (`rbb bid rules -a "1NT P 3C P 3D P 3H P"
--all`: "call `4{trump}` names no call here"). Since 2026-12-03; not
fixed in the rename, which is call-identical.

## Over their double of 1NT: `bba` only (bba-gap, 2026-12-11)

`tuning notrump.minor_transfers.vs_double` (default false; `general.style=bba`
true): the card's minor transfers stay on over their double (2S/3C for
`two_s_three_c`, the card's own calls for the other styles), no HCP floor,
the transfer outranking the weak escape. BBA keeps 2S (clubs) and 3C
(diamonds) there: 9 random / 119 corpus boards, -22 / -294 IMPs on our
contract errors with us passing. By default the double ends the transfers.

## GIB gap scan, 2026-12-14

Rick, 2026-12-14: the minor-suit structure over 1NT follows GIB's tree on the GIB card only: 2S Minor Stayman, 2NT a transfer to clubs, 3C a transfer to diamonds (GIB: `1N-P` 2N "Minor transfer -- 6+ C", 2S "Minor Stayman -- 4+ C; 4+ D; 10+ total points"). That is the existing `style = two_nt_three_c` with `bidding_conventions/minor_suit_stayman` on; no new rule. The default card keeps `two_s_three_c`. The GIB card's setting is in `cards/json/21GF-GIB.json` (rusty-bidding-bot).
## After opener's control bid (release check, 2026-12-15)

The v0.26.0 release check found responder passing opener's artificial
4H after `1NT 2S 3C 4C 4H` (MST_or_MSS 7 on 21GF-DEFAULT and 21GF-GIB:
K5.KQ2.T6.AKQ952 opposite AT64.AJ.AK97.JT7, 4H in a 2-2 fit, 13 tricks
in clubs). Two holes, both in this module:

- Opener's acceptance had only the heart and spade control bids, so with
  the diamond ace opener skipped 4D and responder, with no diamond
  control, could not ask. Opener now bids 4D first when clubs are trumps
  (up the line, priority 3 above the major control bids).
- Responder had no call after a control bid when the keycard ask's
  control gate failed. v0.25.0 bid 5C by the generic runout; pack #294
  (c8a1c73, "not when partner's artificial bid asked me something") took
  that away, rightly, since a convention's follow-ups belong to it. So
  the module now has its own: five of the minor at priority -5, below
  the keycard ask and the direct slam.

With both, 21GF-DEFAULT bids 4D, 4NT and reaches 7C; 21GF-GIB 4D, 6C.
Tests in minor-transfers.test.

## Sources

- **The treatments:** `relay`, `four_way` and `four_way_reversed` as Rick
  described them (2026-09-21; `four_way` is how Rick plays it). Beyond
  that description, standard practice, not yet cited to a book or
  article.
- **`two_s_three_c`** (was `bba`): BBA's `1N-2S transfer to clubs` and `1N-3C transfer to
  diamonds` keys, as BBA plays them in the corpus ("Evidence from BBA").
  How BBA plays its other switch combinations (Minor Suit Stayman over
  1NT, 3♣ Puppet Stayman, 2♠ clubs alone) is unknown, so they import as
  `none`.
- **Rick's rulings:** the treatments and the default (2026-09-21); the 2♠
  range ask he mentioned is not built; `bba` renamed `two_s_three_c`, with
  `bba` kept as a value alias, and the options documented as a table
  (2026-12-08).
- **BBA evidence:** the corpus figures above, and the interference
  evidence in `nt-interference.notes.md`. No `probes/*.toml` spec yet.
- **Corpus measurements:** when the module was added; length points
  (2026-09-23), measured only through the `none` cards, since no corpus
  card plays `relay` or `four_way`.
- Call grid, 2026-11-27 (rusty-bidding-bot docs/reviews/2026-11-27-call-grid.md, branch `undefined-calls`): GIB's tree and Brill's named rule sets define the call; Rick, 2026-12-02: fill the basic holes before the rebalance.
- Brill's `/explain` (brillservice.aalborgdata.dk, cached in rusty-bidding-bot `.rbb-cache/brill-service/explain/`), fetched 2026-12-02 for the brill-conv branch; Rick 2026-11-28: the Brill card follows Brill (grid fill-in decisions); docs/reviews/2026-11-27-call-grid.md and 2026-11-27-brill-gaps.md in rusty-bidding-bot.
- Rebalance step 4: rebalance step 4 (2026-12-03), 100k Random_Pavlicek_21GF against pack 79194a3 (bcc-worktrees/rebal-slam-runs).

- **Rick, 2026-12-14** (ACBL announcements): the plain minor transfers are
  announced by the suit shown: "Clubs" and "Diamonds" for four_way,
  four_way_reversed (2♠/2NT), two_s_three_c (2♠/3♣) and two_nt_three_c
  (2NT/3♣). `alerts.toml` entries select the style with `only` and word the
  announcement with `acbl_text` (engine rule language 7, rusty-bidding-bot
  branch `alert-text`); the EBU and WBF still alert. The relay style (2♠
  makes partner bid 3♣, pass or correct to 3♦) has no entry and stays an
  alert: "clubs, or diamonds if partner corrects" is alerted in the ACBL's
  own examples (Farebrother, "The New ACBL Alert Procedures and You", 1 Jan
  2021, announcement 3b). The Feb 2026 PDF could not be fetched (403), so
  section numbers are still to be added.
