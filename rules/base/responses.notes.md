# responses (`responses.bid`): notes

Responses to a one-level suit opening, uncontested. Standard American as BBA's
Basic-Bridge card plays it; the Basic_* scenarios use that card. Cases:
`responses.test` (one corpus hand per response, all agreeing with BBA).

## Guidance (Rick, 2026-09-22)

- **Treatments**, one card field each:
  - `minor_openings.one_club_responses`: `up_the_line` (default, as BBA:
    1♦ with four diamonds and a four-card major) or `walsh` (bypass
    diamonds for a four-card major unless game forcing, 12+).
  - `minor_openings.two_nt_response`: `invitational` (default, as BBA:
    1m-2NT 11-12, 1m-3NT 13-15) or `game_forcing` (1m-2NT 13-15, 1m-3NT
    16-17; with 11-12 bid a new minor, then 2NT).
- **Strong jump shift: 15+**, matching BBA for now.
- **Two-level new suit: as BBA**, 11+, or a six-card suit with 10.
- **Game values with a fit and no four-card side suit: a three-card minor
  first**, as BBA (4M only when there is no three-card minor).
- BBA's own "Walsh style" switch stays on the card as
  `minor_openings.walsh.play`, but the rules read `one_club_responses`:
  with the switch on, BBA still bids up the line.

## How the rules were set

BBA was asked for its meaning of every call: the Basic_* deals re-bid through
`bba-cli --all-meanings` (auctions identical to the corpus, 4000 of 4000).
Its meanings for responder's first call, with the hands that made them:

| Call | BBA's meaning | Hands in the corpus |
|---|---|---|
| New suit at the one level | 6+ total points, 4+ cards | 3-19 HCP, median 9 |
| 1NT | 6-11, no support (over 1♥: no 4 spades) | 6-10 HCP |
| 2M | "7 to 9 total points", 3+ | 6-12 HCP |
| 3M | "1M-3M inviting", 10-12, 3+ | 9-12 HCP |
| 4M | "preemptive", 4-8, 4+ | 4-11 HCP |
| Two-level new suit | "10+ HCP if fit or 6+; 12+ F" | 8-20 HCP, median 12 |
| Jump to 2 of a higher suit | 15+, 5+ cards | 14-22 HCP |
| Jump to 3 of a lower suit | "Inviting jump shifts", 10-12, 6+ | 10-12 HCP |
| 1♣-2♣, 1♦-2♦ | 6-10, 5+, no four-card major | |
| 1♣-3♣, 1♦-3♦ | 9-13, 5+ | |
| 2NT | 11-13, balanced (rare: BBA bids a new suit) | |
| Pass | 0-5 | |

**Raises count support points.** BBA's choice between 2M, 3M and a new suit
(the way to game) follows HCP plus shortness plus a fourth trump. At 9 HCP,
for example, it bids 2M with a flat three-card fit, but 3M with a doubleton
or four trumps. We use `tp(M)`: HCP plus void 5, singleton 3, doubleton 1,
and with only three trumps void 3, singleton 2, doubleton 1. Bands: 2M 6-9,
3M 10-12, and game (a new suit, 3NT, or 4M) 13+. With a fit and limit
values responder raises before bidding a new suit.

**Rick's raise structure over 1M (2026-09-23)**, replacing the bands above:

- 6-10 support points and 3+ trumps: raise to 2M, ahead of any new suit
  (not 1♠ then a heart preference, not 1♠ then notrump).
- 11-12 with four trumps: 3M at once.
- 11-12 with three trumps: a new suit, then a jump raise
  (1♥-1♠-1NT-3♥, 1♥-1♠-2♣-3♥). Read "then jump to 2H" in his message as
  the jump raise to 3M; **to confirm**.
- Where three trumps and 11-12 leave no new suit to bid (over 1♠: 3♠-4♥
  with 3-3 minors; or 11 support points from shortness with a suit too
  weak for the two level), 3M stays as a fallback (`priority -1`). Without
  it 445 hands passed 1♠ (−2,404 IMPs).
- A 2-level new suit counts support points: with three trumps and 11+
  support points it is allowed below 11 notrump points (`932.854.62.AKQJ2`).

Measured against the previous bands, whole corpus: calls agreeing 75.6%
unchanged, same contract 30.5%, −116 IMPs vs par (of −196,305). Basic_*
uncontested NS: roughly flat. The costs are what the ruling asks for:
10-point raises to 2♠ where BBA bids 3♠ (1,120 boards, −223), and the new
suit before a three-card limit raise (about −500 over 1♥ and 1♠). Taken
as Rick's ruling. Follow-up: after 1M-2M, opener with 23+ now blasts
4NT because the raise can hold 10 (130 boards, −140); that belongs to a
slam try, not keycard.

Which suit to bid first at the one level: the longest; with two four-card
suits the cheaper, up the line (1♦ over 1♣ with four diamonds and a
four-card major: BBA always does, 76 of 76); with two five-card suits the
higher. Over 1♥ a weak hand with three hearts raises rather than bid 1♠.
With 11+ and a longer minor, 2m comes before a four-card major.

## Total points count length (2026-09-23)

`points` now adds 1 for each card beyond four (Rick: "total points should
include length points"). Each band here was re-chosen for the measure that
fits its decision, and measured against par (net IMPs vs BBA; less negative
is better). Baseline after the engine change, before these rules moved:
corpus −182,498, Basic_* −2,153, Basic_* uncontested NS −1,030.

- **1NT response: 6-10 HCP** (was total points). A five-card minor is not a
  reason to leave 1NT: `K3.Q84.KJ852.J62` bids 1♠-1NT. With total points,
  10 HCP and a five-card suit could not bid 1NT at all.
- **1♦-1M "11+ with longer clubs: 2♣ first"** and **1♥-1♠ "11+ with a
  longer minor: 2m first"**: the threshold is HCP. With 10 HCP and 5-4 the
  major comes first (previously some such hands passed 1♦).
- **Walsh 1♣-1♦ "game forcing"**: 12+ HCP (Rick's "12+"). With total
  points 11 HCP and 5-4 (`KQ2.JT63.KQ742.8`) became game forcing and bid
  1♦ over the major. Not in the corpus (no card plays Walsh), so unmeasured.
- **Kept on total points**: the two-level new suit (11+) and the
  invitational jump shift (10-12). Moving the two-level new suit to HCP
  cost 930 IMPs over the corpus on its own; moving the jump shift to HCP
  cost 701 (11-12 HCP six-card suits are worth forcing, and 9-10 HCP ones
  inviting, which total points gets right on both sides). So four `.test`
  cases now differ from BBA, taken on par: `A8.94.532.AK8632` 1♦-2♣ (BBA
  3♣), `AK85.8.QT9862.K3` 1♥-2♦ (BBA 3♦), `T.AKT542.87.A953` 1♠-2♥ (BBA
  3♥), `.KT9763.AQ98.432` 1♠-3♥ (BBA 2♥).

| Variant | corpus | Basic_* | Basic_* NS |
|---|---|---|---|
| baseline (all bands on total points) | −182,498 | −2,153 | −1,030 |
| jump shifts on HCP | −183,199 | −2,204 | −1,081 |
| two-level new suit on HCP | −183,428 | −2,224 | −1,087 |
| 1NT and two-level on HCP, 1♦-1M guard on HCP | −181,766 | −2,138 | −1,014 |
| 1NT on HCP | −182,051 | −2,097 | −983 |
| 1NT and 1♦-1M guard on HCP | −181,903 | −2,073 | −959 |
| **+ 1♥-1♠ guard on HCP (kept)** | **−181,873** | **−2,066** | **−952** |

Question for Rick: with 10 HCP and a five-card suit both 1NT (6-10 HCP) and
a two-level new suit (11+ total) are allowed; 1NT wins over 1M, but over 1♦
`K843.Q3.J6.KJ852` bids 2♣ rather than 1♠. Should a two-level new suit
need 11 HCP when a one-level major or 1NT is available? Moving the whole
two-level band to HCP measured worse (−930), so it stays on total points
until you rule.

## Evidence

Basic_* responses (2,069 positions after `1x P`): 89.3% agree with BBA.
Before this module we passed every one. Whole corpus: calls agreeing 66.4%
→ 68.5%, same contract 11.7% → 14.9%.

## Accepted differences from BBA

- Where exactly 2M becomes 3M: BBA makes a limit raise with some 10
  support points; we raise to 2M (Rick: 6-10).
- BBA's preemptive 4M with 8-10 HCP, four trumps and a singleton (it counts
  these as game hands); we make a limit raise.
- Some 6-counts BBA passes (for example `65.K8654.KT43.86`).

## Gaps (not built yet)

- **Opener's rebid**: the largest gap in the whole corpus now (1♣-1♦,
  1♦-1♥, 1♦-1♠ each pass on thousands of boards).
- Responses by a passed hand beyond switching off jump shifts. Drury is
  its own module (`majors/drury.bid`, 2026-09-28): with it on, a passed
  hand's limit raise, natural 2♣ and game-values 2♣/2♦ are switched off
  here.
- Responses after interference.
- 2/1 game force and forcing 1NT: built 2026-09-30 (below).

## Questions

- 2026-09-23: two-level new suit on 10 HCP and a five-card suit when a
  one-level major is available (see "Total points count length").

## BBA treatment (2026-09-24)

The default is Rick's raise structure (above) and stays. `general.style =
bba` now plays a probed model of BBA's responses to 1M; it replaces the
first `bba` treatment, which was the pre-ruling structure tuned for
agreement and never probed (BBA raised to 2♥ with 10 on Basic_Major 45 and
65, which that model bid 1♠).

**Probes** (`rbb probe`, Basic-Bridge both sides, dealer S, None, MP;
responder North after `1S Pass` or `1H Pass`; honours placed as A♣, K♥,
Q♦, K♠, ... so each row adds one honour; no tens):

| Shape (♠-♥-♦-♣) over 1♠ | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|
| 3-3-3-4 (3 trumps, flat) | 2♠ | 2♠ | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ |
| 3-4-2-4 (doubleton Qx) | Pass | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ | 2♣ |
| 3-4-1-5 | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ | 3♠ | 2♣ |
| 4-3-3-3 | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ | 3♠ | 2♣ |
| 4-3-2-4 | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ | 3♠ | 2♣ |
| 4-4-1-4 | 2♠ | 2♠ | 4♠ | 4♠ | 4♠ | 4♠ | 2♣ |
| 5-3-3-2 | 2♠ | 2♠ | 2♠ | 3♠ | 3♠ | 2♦ | |
| 5-3-4-1 | 4♠ | 4♠ | 4♠ | 4♠ | 4♠ | 2♦ | |
| 5-4-4-0 (from 4) | 4♠ | 4♠ | 4♠ | 4♠ | 4♠ | 2♦ | |

Over 1♥ the same shapes give the same answers (3-4-1-5: 4♥ from 7 with
the five-card club suit). With three hearts and four spades: 2♥ up to 9-10,
3♥ on 10 with a doubleton, 1♠ from 11 (from 10 with five spades); with
four hearts BBA never bids 1♠, and with 12 it bids a three-card minor.

- **Tens count for nothing** in a raise: `432.K32.QJ2.AT32` and the same
  hand with three tens both bid 2♠; 8-counts with one to three tens all 2♠.
- **Honour placement matters** and is not modelled: a queen or jack in
  trumps upgrades (`J432.K32.Q2.A432` 10 → 4♠, `Q432.K32.Q2.A432` 11 →
  2♣, but `K432.Q32.Q2.A432` 11 → 3♠); an ace in a short side suit
  upgrades (`K972.86.A65.K874` 4♠, `K972.86.K65.A874` 3♠); an honour in
  the doubleton does not count as shortness (`432.K432.Q2.A432` 9 → 2♠,
  where the corpus hands with a small doubleton and 9 bid 3♠).
- BBA's 4♠ is labelled "preemptive, 4 to 8 total points" by
  `--all-meanings`, but it is bid on 8-10 HCP with four trumps and a
  singleton: a hand worth game that is short of the HCP to force.

**Corpus** (Basic_*, raises with 3+ trumps, 10-12 HCP): with four trumps
and 11 HCP BBA bids a new suit (5 of 5 over 1♠, 7 of 12 over 1♥), not the
limit raise the probes gave for honour-light hands; with three trumps and
11 it is half and half (7 new suit, 7 3♠).

**The model** (`responses.bid`, rules under `when style is bba`):

- 2M: three trumps and 6-10 HCP flat, or 6-8 with a doubleton or
  shorter; four trumps and 5-8 HCP (without the shortness that makes 4M).
- 3M: three trumps and 11-12 flat, or 9-11 with a doubleton or shorter;
  four trumps and 9-10 (not the 4M hands below).
- 4M: four trumps and a singleton or void with at most 10 HCP (`tp(M) +
  M >= 15`: 8 HCP with four trumps, 7 with five); or 9-10 with a doubleton
  and four controls or a five-card suit.
- A new suit, forcing: 11 HCP with four trumps, 12 with three and a
  doubleton or shorter, else 13 (the three-card minor as before). Over
  1♥ with three hearts and four spades: 1♠ from 11, from 10 with five
  spades or a doubleton, and with six spades; 3♥ below that.
- 1♠-2♥ on 10 HCP and five hearts (probes: 10 HCP five hearts bids 2♥
  over 1♠ whatever the shape; a minor needs 11, `2.KJ2.K5432.K432` 1NT).
- The default's preemptive 4M (5+ trumps, 5-9) is off under `bba`.

**Measured** (`--set general.style=bba`; before = the old `bba`
treatment, after = this one plus the rebid treatments in rebids.bid and
responder-rebids.bid):

| | calls | identical auctions | same contract | par (IMPs vs BBA) |
|---|---|---|---|---|
| corpus, before | 75.7% | 16.0% | 31.2% | −185,676 |
| corpus, after | 75.8% | 16.8% | 31.8% | −187,508 |
| Basic_*, before | 84.1% | 37.3% | 46.8% | −2,298 |
| Basic_*, after | 84.6% | 40.4% | 48.6% | −2,193 |
| Basic_* NS, before | 90.5% | 52.6% | 61.6% | −1,243 |
| Basic_* NS, after | 91.2% | 57.1% | 64.4% | −1,162 |

Responder's first call on Basic_* uncontested NS: after 1♠ 462 → 496 of
538 agree (85.9% → 92.2%), after 1♥ 334 → 356 of 396 (84.3% → 89.9%).
The divergences named for this work: 1♠-2♠/3♠ 14 → 2, 1♠-4♠/3♠ 11 → 1,
1♥-2♥/1♠ 8 → 0, 1♥-4♥/3♥ 7 → 2, 1♠-2♥/1NT 5 → 0. The default is
unchanged: every one of the 170,161 corpus boards bids the same with and
without these rules (corpus −173,271, Basic_* −1,926, Basic_* NS −838).

**Where BBA still differs under `bba`** (each a handful of boards):
three trumps and 9 with an honour doubleton (`AJT94.K62.863.J6`, Basic_Major
45: BBA 2♥, the model 3♥); the honour-placement cases above; 4♠ on
three trumps and a seven-card side suit (`A75.AT98643.73.2`); 11 HCP
three-trump hands that BBA sends through a new suit.

**Where our default differs and why**: Rick's ruling of 2026-09-23 (2M
6-10 support points, a limit raise only with four trumps) is the default.
BBA's 3♠ with a flat 9 and four trumps, and its 4♠ on 8-10 with a
singleton, are not in it.

## Strong jump shifts count HCP (2026-09-25)

The strong jump shifts said `points>=15`. Total points count half a
point a ten and a point a card beyond four, so 12 HCP with four tens and
five spades jumped (AJT74.JT4.QT.AT5 over 1H). BBA
(`probes/sjs-1H.toml`, 800 hands with 5+ spades over 1H, Basic-Bridge):

| HCP | 12 | 13 | 14 | 15+ |
|---|---|---|---|---|
| Jump to 2S | never | ~1% | ~25% | ~94% |

The rules now say `hcp>=15`. Corpus: par -167,558 -> -167,342 (+216 IMPs);
the 1H P 1S / 2S divergence alone cost 453 IMPs over 261 boards.

## The fourth trump with shortness makes a limit raise (2026-09-25)

Corpus, Basic-Bridge, 1S P: BBA's 3S against our 2S cost 276 IMPs (184
boards); our 3S against BBA's 2S won 435 (138). By responder's hand:

| Trumps | HCP | Shortness | Boards | BBA's call | Ours | IMPs to us |
|---|---|---|---|---|---|---|
| 4 | 9 | doubleton | 59 | 3S | 2S | -179 |
| 3 | 9 | doubleton | 99 | 3S | 2S | -98 |
| 3 | 8 | singleton | 106 | 2S | 3S | +316 |
| 4 | 8 | singleton | 25 | 2S | 3S | +115 |

So our shortness count is right, and a fourth trump is worth a point
when there is shortness to ruff. With four trumps, 10 support points and
a doubleton or shorter, we now make the limit raise.
- Corpus: -167,342 -> -167,152.
- Flat 10s still raise to 2M (Rick: 2M is 6-10; the corpus agrees, +4
  over 11 boards).
- The same for three trumps with a doubleton lost 636 IMPs overall: not
  adopted.

## Invitational jump shifts: BBA's 10-12 HCP loses to ours (2026-09-25)

BBA's invitational jump shift over 1S (Basic-Bridge, `probes/ijs-1S.toml`,
800 hands with a six-card minor and no spade fit) is 10-12 HCP. With
7-9 it bids 1NT; with 13+ it bids 2m. Ours counts total points (10-12,
so 8-10 HCP with six cards) and bids 2m with 11-12: 26% agreement.
- BBA's HCP range: 90% agreement but -483 IMPs against par.
- Widening ours to 10+ points and up to 12 HCP: -409.

Par decides: ours stays. Tests 24, 41, 48 and 52 are Rick's cases for it.

### The `bba` alternative (bba-gap, 2026-12-11)

`tuning responses.second_call.invitational_jump_shift.hcp_only` (default
false; `general.style=bba` true) counts the invitational jump shift in HCP:
10-12 HCP and a six- or seven-card suit, however many points the length is
worth (base/responses.bid, six lines). The gap study: 478 random / 784
corpus boards where BBA jumps and we do not (368 of the 478 fail our
points bound), -3 / -124 IMPs; neutral on random deals, so low priority.
The default is unchanged (par decides, above).

## Drury, tried (2026-09-25)

21GF-DEFAULT plays Reverse Drury and 21GF-GIB plays Drury; we play
neither. BBA's opener answers (`probes/drury-opener-*.toml`): minimum
2M/2D, 12-14 the other, and 2NT, 3NT, new suits, splinters or game
above that. A simple version was tried: 2C with three trumps and 10-12
support points; opener's minimum, 12-14 or game; responder signs off.
It lost to our passed-hand limit raise on both measures: -237 by
distance, -354 to the side (536 boards). Not adopted. A fuller version
(opener's strong answers, responder's game tries) would be needed to
beat it.

Built 2026-09-28 as `majors/drury.bid`, with opener's game answer and
responder's follow-ups and 2♣ from 10 support points: adopted
(drury.notes.md).

## Over 1H, 1S before a five-card minor with 11-12 (2026-09-25)

With four spades, a five-card minor and 11-12, BBA responds 1S; we bid
the minor at the two level. Now 1S, and 2m with four spades needs 13 or
a six-card minor (test 41 keeps 2D with six). +52 by distance, +71 to
the bidding side.

## 2/1 game force and the forcing 1NT (Rick, 2026-09-30: "definitely fix 2/1")

On cards with `major_openings.two_over_one.play` (the 21GF cards;
derived from the system type) the two-over-one is **game forcing**
(`sets forcing=game`) with opening values: 13+ total points with 12+ HCP
by default (length counts, Rick 2026-09-23), 13+ HCP under
`general.style = bba`. BBA (probe 2026-09-30, 21GF-DEFAULT, over 1S, 1H
and 1D): 2/1 from 13 HCP; 12 HCP with a five-card suit bids 1NT over a
major and the invitational 2NT over 1D. The 1NT response over a major is
6-12, forcing (`sets forcing=round`) when the card plays
`one_nt_response.forcing` (21GF-DEFAULT; not 21GF-GIB). Standard American
cards keep the 11+ one-round force.

Around it: over 1D, 11-12 with clubs bids 2NT and 10-12 with six clubs
3C (short of a game force); the "11+ with a longer minor: 2m first" gate
on the one-level majors lets 11-12 bid the major on 2/1 cards. Opener's
rebids over a forcing 1NT and responder's continuations: rebids.notes.md,
responder-rebids.notes.md.

Measured (IMPs vs BBA, par as the yardstick): random deals (20,000,
21GF) +96, corpus +115; calls agreeing with BBA 80.4% -> 80.6% random,
78.1% -> 78.3% corpus; "no rule in a live auction" 324 -> 316 random,
2,669 -> 2,605 corpus; broken forces unchanged. Measuring responder's new
11-12 minor raise in points instead of HCP scored +375 more on the corpus
but overrode impossible-2s.bid's tested choices, so it counts HCP.

Not measured yet: BBA's plain 13 HCP threshold as the default.

## A card without the limit raise: 2M takes 6-12 (2026-09-30)

On the vanilla SAYC random set (95,558 deals BBA bid with a bare SAYC
card) responder had no call after 1♠ on 355 boards and after 1♥ on 149.
The card's `.bbsa` (SAYC-bare: `System type = 1`, every toggle off)
says "1M-3M inviting = 0", "1M-3M blocking = 0", "Mixed raise = 0" and
"Bergen = 0", and the import reads that literally: no jump raise of any
kind, so the limit raise is off. BBA itself plays Bergen raises on that
card all the same (`.rbb-cache/random/README.md`). With the limit raise
off nothing else took 10-12 support points with a fit
(`983.AJT2.KT742.4` over 1♠: 2♠ stopped at 10, no 3♠, no new suit).
The same hole was open on every card without the limit raise: the
corpus cards Precision, Precision-14-16, 21GF-GIB-Bergen and
21GF-WJS-MSS (weak or mixed jump raises and Bergen, none of which the
rules play yet).

What BBA does on that card (its own auctions, `ref.py` on the vanilla
set): it never bids 1♠-3♠; with three trumps it raises to 2♠ up to
11-12 HCP (2♠ by HCP: 5:50 6:377 7:336 8:400 9:412 10:371 11:254 12:42)
and bids a new suit with 11-12 and shortness. Its four-trump limit raises
went to Bergen 3♦ and were filtered out of the set, so it says nothing
about four trumps.

The rules, when the card plays no limit raise (`!limit_raise`):

- **2M is 6-12 support points** (the default's 2M rule, widened in the
  same rule so partner reads one range; BBA style: 6-12 HCP). Three
  trumps with 11-12 and a four-card side suit still bid the new suit
  first (then 4M, responder-rebids.bid), as with the limit raise: on
  the vanilla set those boards scored +357 against BBA's 2♠ (2♣/2♦ then
  game, 326 boards). Four trumps and 10-12 raise to 2M too: no evidence
  either way (BBA's boards were filtered), and the opener's game try
  below catches the 12s.
- **Opener invites from 15** (rebids.bid): opposite a raise whose
  `partner.tp(M).max` is 11 or more, 3M is 15-18 (17-18 otherwise) and
  the pass up to 14. Measured on the vanilla set against the plain
  widened raise (−41,490; before the rebase onto 1199c40): invite
  15-18 −41,131; 16-18 with responder
  accepting from 10 −41,375; 15-18 accepting from 10 −41,357; 14-18
  −41,224. Responder keeps accepting from 9.
- Over 1♥ with four spades, a heart fit and 11-12 support points
  (`KJ43.K82.Q93.Q54`) the widened 2♥ now outranks 1♠ (by
  descriptiveness), where the 1♠ rule's `!limit_raise` clause had let
  1♠ in: +296 on 98 corpus boards on the no-limit-raise cards. Over 1♠
  the two-level new suit still comes first (`K92.A82.KQ93.854` 2♦).

**Rick, 2026-09-30:** vanilla SAYC plays the limit raise (the
comparison adds `--set major_openings.jump_raise.inv=true`); the rules
keep this fallback, because the engine must not leave a hole on any card
without the limit raise.

Measured (IMPs vs BBA, double-dummy par as the yardstick; on main
1199c40, with the 1♠-1NT-2m-2♥ rule of responder-rebids.bid, which is
all that moves on cards with the limit raise):

| set | before | after | change | no-rule boards |
|---|---|---|---|---|
| vanilla SAYC with the limit raise (Rick's card) | −36,747 | −36,678 | +69 | 371 → 362 |
| vanilla SAYC as imported (no limit raise) | −37,952 | −36,806 | **+1,146** | 876 → 362 |
| corpus (342 scenarios) | −92,854 | −91,712 | **+1,142** | 1,694 → 1,442 |
| 21GF random, 100,000 boards | −43,589 | −43,518 | +71 | 835 → 827 |

Without the limit raise the fallback comes within 128 IMPs of playing
it (−36,806 against −36,678). Calls agreeing with BBA on the imported
card 82.5% → 82.4%, mostly the invitation from 15, where BBA passes. On the corpus the widened raise moved only
the four cards above; 21GF moved only by the 2♥ rule.

Not built: weak and mixed jump raises (`major_openings.jump_raise.weak`,
`.mixed`) and Bergen. A card that plays one of them without the limit
raise gets this widened 2M for the invitational hands.

## Brill (general.system = brill, 2026-10-15)

Brill's treatment, played on the Brill card only (`cards/json/Brill.json`, `general.system = brill`: a stand-in until convention-card's `general.style` takes a `brill` value; cards/README.md "Brill"). Rusty plays the Brill dailies as South with three Brill robots, so it should read and bid what they do. Every other card is unchanged (a `.test` line on 21GF-GIB beside each Brill line; `compare --limit 50` tripwire against main: no board changed).

The limit raise 1M-3M promises four trumps ("Nat, Inv, 10-12": `hcp >= 9
and hcp< 12 and S >= 4`); a three-card limit raise bids 1NT (Brill's 1NT:
`hcp <= 12 and S < 4 and hcp>= 6`) and then 3M (responder-rebids.bid,
"Limit raise: three-card support, 10-12"). Soloway (the card turns it on)
has 16+ HCP in every type under brill (Brill "Soloway": `hcp >= 16 and
(solid('H') or semisolid('H') or H >= 7) and singlesuited and controls >=
4`, `H >= 5 and D >= 4 and hcp> 17 and controls >= 4`, `H >= 6 and balish
and hcp>= 17 and controls >= 4`).

Brill labels the 1NT response "Forcing", and its opener bids a three-card
minor over it; `major_openings.one_nt_response.forcing = true` on the Brill
card measured slightly worse in the probe (bids 66.0% -> 65.8%: our forcing
1NT rebids read differently), so the card keeps 21GF-GIB's non-forcing 1NT.
Question for Rick.

Measured with `probes/tools/brill_probe.py report --card Brill` over the top 2000 corpus auctions (calls of this group, board-weighted, our reading against Brill's): 1M-3M 0% -> 100% of 2,678 boards; 1M-1NT stays 100% of 3,409; Soloway 92% ignoring the artificial flag, as before the card turned it on (0% without the 16+ floor).

## The weak three-card raise goes through 1NT on 2/1 cards (Rick, 2026-11-06)

bridge-classroom-bug-artifacts #87: Rick bid 1♠-1NT-2♥-2♠ with
Q72.97.AT8742.J2 (7 HCP) and wants the preference read as "2S or 3S
with 5-7 support pts". On the 2/1 cards (`two_over_one.play`, where
the 1NT is 6-12, forcing, semi-forcing or not):

- The 1NT is now read as holding a three-card raise with 5-7 support
  points (6-7 HCP until Rick's 2026-11-07 ruling).
- Rusty's direct single raise with three trumps needs 8 support
  points (constructive), so a flat 6-7 bids 1NT. With four spades over
  1♥ there is no 1NT, so it still raises.
- Four trumps raise as before.
- A passed hand raises as before, since its 1NT is not forcing.
- The Brill card and `style=bba` keep their own raises.

The preference itself is in responder-rebids.bid (see its notes).

**Rick, 2026-11-07:** the band is support points: "support points.
with 9 support points a direct, constructive raise is correct." The
1NT now holds the three-card raise with `tp(M)<=7` (5-7 support
points; 6-7 in practice, the 1NT's floor is 6 HCP), and the single
raise is 8-10 support points. Hands with 8-9 support points that had
bid 1NT over 1♥ (the descriptiveness tie) now raise. The 1NT also
says `hcp<=11 | points<=12`, so a 12-count with a long suit bids its
2/1 rather than winning that tie for 1NT. Measured in
responder-rebids.notes.md ("Support points, not HCP").

**Measured:** see responder-rebids.notes.md, the #87 section.

## The 1NT response to a major is read to 13 declarer points (Rick, GIB tree, 2026-11-25)

The forcing (and non-forcing, semi-forcing) 1NT over 1♥/1♠ showed 6-12
HCP, so partner read up to 15 declarer points; GIB's tree says 12-
total points. It is read as at most 13 now: an 11-count with a
six-card suit is 13 and rebids the suit at three. 3,256 call-boards,
now none.

How it is written: a second rule for the same call, never chosen
(`when bare(C), !bare(C)`: no hand meets it, and a reader cannot judge
it, so it stays possible when the call is read), one priority above the
rule that bids. Partner reads the call by the higher rule alone
(docs/LANGUAGE.md section 8), so the description narrows and no call
changes (BIDDING-MODEL 3.6; the idiom of rkcb-1430.bid). The cost: these
calls count in compare's "calls read as a higher rule than chose them".

## Preemptive four of a major over a minor (Rick, 2026-11-28)

1C-4H/4S and 1D-4H/4S had no meaning (call grid). Rick: 4H/4S are
preemptive, to play: seven cards, at most 10 HCP (GIB "preemptive jump,
long suit, 6-10 HCP"; Brill "Responses to 1Mi-P: Preemptive"). Opener
passes. Measured on 100,000 random deals (Random_Pavlicek_21GF, base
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
rebalance. In the earlier run: 1D-4H +210, 1D-4S +256, 1C-4H +52, 1C-4S
-42 (kept, Rick 2026-11-28).

## 1♥–4♠ (grid round, 2026-12-02)

Preemptive: seven spades, at most a doubleton heart, up to 10 HCP, as 1m–4M (Rick 2026-11-28). Brill reads it as preemptive; GIB's tree as a strong natural suit. The Brill card follows Brill, and a strong spade hand bids 1♠ first.

## Phase A: card fields read (2026-12-05)

`general.min_hcp_respond` (`resp_min`, 6) is the floor of the one-level
responses, the 1M-1NT and the raises, the top of the weak jump shifts
(`resp_min-1`) and Pass. The 1m-1NT/2NT/3NT ranges read
`minor_openings.one_club|one_diamond.*_range_*` (each variant, invitational
or game forcing 2NT, under its own default) and 1M-2NT
`major_openings.two_nt_response_range_*`; every stock card that sets them
agrees with the rules. The weak jump shifts' six-card lengths are not this
field and stay.

## 3NT with a known eight-card major fit (2026-12-06)

See responder-rebids.notes.md, the section of the same name: the 3NT here now leaves a known 8-card major fit to 4M (1M-3NT denies three-card support).


## Strength bands: cuts left literal (2026-12-10)

The combined-value literals here read `strength(mine, his)` since band groups 1-4 (rbb #123/#124, Rick 2026-12-09/10). These own-hand cuts stay numbers, since a band would change calls (the refactor reproduces today's calls; moving them is a behaviour change under the adoption rule):

- 1 cut under a context several auctions reach with different partner floors: a band would move with the floor, which the fixed cut does not.
- 22 cuts that do not sit at a band value against partner's shown or nominal floor: a different valuation, for the behaviour work.

## Partner's likely floor for the game cuts: not adopted (Rick 2026-12-10)

Rick 2026-12-10 (foundation pass, item 1): the own-hand game cuts that read the card's nominal opening floor (`strength(X, hcp, min_open)`, band groups 3 and 4) were tried on partner's likely floor (the two-argument form) and on his honest floor (`strength(X, hcp, 0)`), measured on bottom-review 53732c0 with rbb 26ce817, the actor's contract errors p-weighted. A one-level opening's likely floor sits at 10-11, not 12, so both make the cuts stricter and miss games. Not adopted; the nominal floor stays.

- Here (6 sites): no board of the 100k offset 1 changed; c50 -2.0 on 1. Nothing to gain, so the family stays with the others.

## Tried and shelved: the light 1M response (Rick 2026-12-11)

Light 1M response (5 HCP with a five-card major, one under resp_min): o1 +29,
o2 -71, i1 +64, i2 -47 (halves split), on the acting side's p-weighted
contract errors, rbb 97b59ed vs bd4ec8c. Shelved by Rick 2026-12-11 (branch
gap-game, not merged).

## A passed hand's one-level new suit is not forcing (Rick 2026-12-11)

Rick ruled 2026-12-11: a passed hand's 1-level new-suit response is not
forcing; opener may pass a minimum with a fit or tolerance for the suit.
This replaces the withdrawn "(c) BBA bug" ruling (which read BBA's opener
passing such a response as a BBA bug). Every one-level new-suit response
(over 1C: 1D 1H 1S, up the line and Walsh; over 1D: 1H 1S; over 1H: 1S) is
now two rules: unpassed (`when !passed_hand`, `sets forcing=round`) and
passed (`when passed_hand`, no `sets`). Opener's pass is in rebids.bid
(after `1x (P) 1y (P)`: `y>=3`, `x<=5`, minimum suit points, partner capped
at 11 HCP); it ranks below a four-card raise and any suit of opener's own.
Tests: responses.test, rebids.test. Judged by `rbb adopt` (see the PR).

## Soloway jump shifts (Rick, 2026-12-13)

**Superseded as the default (Rick 2026-12-14):** 21GF-DEFAULT now plays weak jump shifts (weak-jump-shifts.notes.md, "Default on the 2/1 card"); this section describes the strong jump shift the Soloway-playing and SAYC cards keep.

**Ruling.** 21GF-DEFAULT plays Soloway jump shifts. The strong jump shift
(1C-2D/2H/2S, 1D-2H/2S, 1H-2S: a two-level jump into a higher-ranking
suit, game forcing) shows one of three hands: (a) a strong one-suiter
with a good suit; (b) a fit with opener; (c) a strong balanced hand. Other
15+ hands respond at the one level, or with whatever natural response fits,
and show their strength later. Until now the rule took any five-card suit
with 15+ (the stand-in the forcing-ask-denials draft, item P1, found
behind the NMF "6-14" and FSF "7-14" readings).

**Numbers, from the published definition** (Sources below; no invented
numbers):

| | rule | source |
|---|---|---|
| floor, types (a) and (b) | 17 HCP (Rick, 2026-12-13; `tuning responses.second_call.strong_jump_shift.hcp_min`); 15 is Bridge Bum's, kept as the alternative | Bridge Bum: "good 15-18" for one- and two-suiters; Root and Pavlicek 17+ |
| floor, type (c) balanced | 18 HCP (new key `...strong_jump_shift.balanced_hcp_min`), the unbid suits stopped, a good suit | ACBL "Mike's Advice" and Bridge Bum: 18-19 |
| suit, type (a) | six or more cards, two of A K Q (`quality(y)>=good`) | Bridge Bum "good long suit"; K. Walker "two of the top three honours" |
| suit, types (b), (c) | five or more cards, two of A K Q | ACBL: "a suit of its own"; Walker: "good" |
| fit, type (b) | four cards in opener's minor, three in opener's major | Bridge Bum: 5-4 over a minor, 5-3 over a major |

No upper limit on any type (floors, not widths; sources give 15-18 and
18-19 as the usual ranges, and Bridge Bum leaves 19+ hands to the
partnership). Two-level jumps only, as the ACBL article says ("jumps to the
three level show other kinds of hands"); there is no 1D-3C strong jump
shift, and the card's invitational and weak jump shifts are unchanged.

**What changed.**
- `responses.bid`: `strong_jump_shift_minor/major` define the three types;
  the five two-level jump rules read them (1C-2D, 1m-2H, 1m-2S, 1H-2S).
  The rule text is "good six-card suit, a fit, or balanced 18+".
- Opener's rebids (`soloway.bid`): the continuations GIB publishes for
  Soloway (raise with support, rebid with length, a side suit with two
  top honours, else 2NT) now answer the default card's jump too; they
  replace the minimal rebids in `rebids.bid` (new four-card suit, 6-card
  minor, 2NT, 3NT) that answered a 15+ five-card-suit jump. Responder's
  second call: rebid the suit (a), support opener (b: four cards, or three
  in a major when the suit is only five long), 3NT (c). A rebid of the
  one-suiter's suit stays ahead of three-card support.
- The splinter rule's `when` ends `x is C | x is D`; it is parenthesised
  (a `when` entry is an AND of comma parts, so the old text already read
  right; the parentheses only make it plain).
- `convention.toml`: the definition says the three types.
- 15+ hands that no longer jump: 1C-1D/1H/1S, 1D-1H/1S, 1H-1S, a natural
  one-level response, then their strength. NMF after 1C-1H-1NT-2D now
  reads `6-28 HCP, hearts 5-8`: no 14 top, as the draft predicted (the
  jump-shift denial `!(H>=5, hcp>=15)` no longer exists on the 1H call).
- `.test`: `responses.test` (the three types, the hands that no longer
  jump, opener's rebids, responder's second calls, NMF), `soloway.test`.
  Two Basic-Bridge lines that expected a jump from five-card suits now
  expect the one-level call.

**Where the sources disagree** (the most authoritative is the ACBL's own
page, which gives no general floor; Rick fixed the floor at 17, Bridge Bum's 15 being the alternative).
Root and Pavlicek, quoted by Bridge Bum, suggest 17+. Karen Walker credits
Soloway with four types (a one-suiter 17+, a 13-16 solid major, a 17-19
balanced slam try, a fit with 16+), BBA's English-convention site (sites.google.com/view/bbaenglish) four
types with a 14+ fit, and P. F. Dubois's online text four types too. GIB's own four
types are in `soloway.bid` for the cards that play GIB's version. We
follow the three types of the ACBL article. Opener's relay (the next suit
up) of Bridge Bum is another published follow-up; we keep GIB's.

**Rick's ruling on the first measurement (2026-12-13).** Keep Soloway;
fix the follow-ups, do not lower the standard (common floors, not
masking). The floor for types (a) and (b) is **17 HCP**; **15 (Bridge Bum)
is the recorded alternative** (`tuning responses.second_call.strong_jump_shift.hcp_min`,
15 in the first measurement), 16-17 being what ACBL, Walker and Root and
Pavlicek say. The balanced floor stays 18. A98762 (one top honour)
responding 1D is intended. Three-level jumps, the jump shift after
interference, GIB's follow-ups and balanced 20+ stay as they are.
Follow-ups fixed with it:
- 3NT after a two-level new suit (1x-1y-2z: a reverse, opener's two-level
  new suit) needs a stopper in the unbid suit, as #258 did for 1x-1y-1z
  (`fourth_suit_covered`, `responder-rebids.bid`, two lines). A hole it
  opened is closed in the same line: after a reverse a hand with 11-12
  points cannot use the fourth suit (13, or 10 opposite 16+), so it keeps
  3NT; without that it passed a forcing reverse. Tests in
  `responder-rebids.test`.
- Responder's strong second call: nothing was missing. The hands of the
  loss table already show their strength at the second call (checked with
  `rbb call`, tests in `responses.test`): 16 balanced bids the fourth suit
  (1D-1S-1NT-2C, 1D-1S-2D-3C), 5-5 hands the fourth suit, 20 HCP game or
  slam (1C-1D-1NT 3NT, 1C-1D-1H 6NT). What the one-level path lacks is
  the **jump shift's information**, not a rebid: the base auction names
  type and range at once, and the engine's slam machinery is tuned to it.

**Measurement** (convention, not judgment: CLAUDE.md "Pace"). The S-SJS set
of the design (docs/drafts/forcing-ask-denials.md on rbb branch
`forcing-ask-denials`), 2,000 deals by `rbb select --rotate`, `[Dealer]`
set to N, bid by bba-cli on 21GF-DEFAULT for the reference, then ours with
the base rules (`--rules-at e466c2d`, the merge base with bottom-review
after #258 and #259) against the new rules, one binary (rbb 0.25.0),
`compare --par-all`; `errors_diff.py` VERDICT, p default, the side that
made the first differing call. The base jumps with 15+ and a five-card
suit, so the set is the hands the convention takes away:

| first differing call (base -> new) | boards | actor contract errors (p default) | distance from par |
|---|---:|---:|---:|
| 1C P: 2D -> 1D | 151 | -184 | -164 |
| 1D P: 2S -> 1S | 183 | -181 | -178 |
| 1H P: 2S -> 1S | 101 | -143 | -142 |
| 1C P: 2H -> 1H | 125 | -129 | -118 |
| 1D P: 2H -> 1H | 159 | -85 | -98 |
| 1C P: 2S -> 1S | 114 | -63 | -62 |
| 1D P: 2H -> 1S | 18 | -39 | -39 |
| all other first calls (opener's rebids, responder's second calls) | 213 | +386 | +372 |
| **all changed boards** | **1,064** | **-438 (-0.41/bd)** | **-429** |

VERDICT: -437.8 IMPs (halves -150.4 / -287.4, which agree; taken as
doubled -400). By the responder's hand (the first seven rows): balanced
15-17 with five cards, 212 boards, -290; unbalanced 15-17 with a
six-card suit, 188, -240; unbalanced 18+ with five cards, 96, -118;
unbalanced 15-17 with seven, 40, -55; balanced 18+ without a suit good
enough or a stopper, 24, -45; unbalanced 15-17 with five cards, 340, -27.
With the floor at 15 and the old stopper rule (the first run on the same
base) the verdict was -279.5 (halves -158 / -122): the floor of 17 costs
about 160 IMPs on this set, the 15-16 hands with a six-card suit.
Worst boards (gain = fewer errors for the jumper): 711 (-17: 1C-1D-1H-1S-4S-6S
instead of 1C-2D-2H-...-6H; par 6NT), 1263 and 153 (-17, -14: 5-5
two-suiter 1H-1S-2D-3C-3H-3NT-4H instead of 2S-...-7H), 42 (-14: 6C reached,
base stopped in 3NT, a gain on that board in distance but the base found
it), 374 (-14: 1C-2S-3C-3S-3NT instead of 6D). Common cause: the base
describes type and range in one call and then asks for aces; the one-level
route spends its calls finding the suit.

Tripwires: `bid test` 4,439 of 4,439, `bid check` 0 errors,
`scripts/desc_lint.py` 0 labels. The whole corpus at `--limit 50`
(17,205 boards): 162 boards changed, VERDICT +49 IMPs (halves -3 / +52,
which differ: no signal). `Soloway_Jump_Shift*` (SPECIALS2, GIB's four
types): 0 boards changed.

**Follow-up: the strong one-level path (2026-12-13).** The one-level route
had the relay (fourth suit forcing, NMF) but nothing after it: responder had
only game calls, so the slam machinery had no trump suit and no floor.
`rules/slam/relay-continuations.bid` adds the slow natural call below game
(3y one-suiter, 3m and 3M fits, 4NT/6NT balanced; notes in
`rules/slam/relay-continuations.notes.md`, design `docs/strong-one-level-path.md`),
and fixes two bugs on the way (the fourth-suit answer rules raised only
responder's suit; 6NT on the count after a reverse ignored a six-card
major). Same S-SJS deals, one binary (rbb 3ef4844), p default, halves in
brackets: **C (the follow-up) vs B (#260 alone) +163.6 IMPs (+10.7 / +152.9,
agree)**; **C vs A (before #260) -200.5 (-0.19/bd; -119.9 / -80.6, agree)**
against B vs A -364.1 on the same toolchain, so the follow-up buys back 45%
of #260's loss; the new S-SOL-BAL set (balanced 15-18) +71.9 (halves differ),
S-FSF tripwire -28.8 (halves differ: neutral). The gate `we.worth_try`
(arm C2) is worse than `slam_interest` (-185.9 vs C on S-SJS, halves agree).
What stays lost against A is the balanced 15-17 hand with a five-card suit
(-242 of the -364), which no follow-up describes in one call.

**Sources** are at the end of this file.

## GIB gap scan, 2026-12-14

Rick, 2026-12-14: the passed-hand two-over-one (GIB `P-P-1D-P 2C`, "Non-game-forcing two-over-one, 5+ C, 3- D, 9-11 HCP") follows GIB on the GIB card. **Not built:** it needs a field and a rule, two clusters and 495 PBS boards in the scan; left on the gap list.
## Two minors in a two-over-one: five-five bids 2D first (2026-12-15)

A 2/1 response with both minors used to show clubs on any equal length
(`C>=D`). Now five-five or longer equal minors bid 2D (the higher-ranking
first, so a 2C rebid shows the second suit cheaply) and four-four still bids
2C; unequal lengths bid the longer, as before. The eight 2C/2D rules after
1H and 1S (`!gf21` and game-forcing). Standard practice, not yet cited. Seen
in the Precision fast lane of 2026-12-14 (27 calls where BBA bid 2D,
SCS16_Major_Open_2-Suit_Resp and SCS16_Major_with_2nd_Suit). `.test`: seven
cases.

Measurement (rbb v0.27.0 676ba05, compare of all scenarios, 500 boards each,
bottom-review via `--rules-at`): 376 boards changed; calls agreeing with BBA
+339 (81.5% both, rounded); errors_diff VERDICT -51.5 IMPs (-0.14 a changed
board; halves +14.5 / -66.0, **disagree**: noise), distance from par -51. "No
rule in a live auction" 6,286 before and after. Precision tripwire: 12 changed
boards of 6,885 on each of 21GF-DEFAULT, 21GF-GIB and Brill (all at the 2/1
response, as intended). Adopted as standard practice on a neutral DD result (Rick to
confirm).

## Standard Modern Precision over 1M (Rick 2026-12-16)

The SMP card plays the 2/1 game force and a forcing 1NT over 1M through
`gf21p` (the define after `inv_jump_raise`), not through `system_category`;
1M-4M is read wide on a Precision card and opener passes. The reasons, the
split between the book and the 2/1 cards, and the open question over 1D are
in `conventions/bidding_conventions/precision_1c/precision-1c.notes.md`,
"Responses to 1M".

## Sources

- Brill /explain, 2026-10-15 (Thorvald Aagaard's public Brill service, answers cached in `.rbb-cache/brill-service/explain/`): the rule text quoted in the `brill` section and in the `.bid` comments. Applies to the Brill card only (`general.system = brill`, cards/README.md "Brill").
- **The system:** Standard American responses as BBA's Basic-Bridge card
  plays them. The general framework is standard practice, not yet cited
  to a book or article.
- **BBA's meanings:** every Basic_* deal re-bid through
  `bba-cli --all-meanings` ("How the rules were set"), which is where the
  first bands came from.
- **Rick's rulings:** the treatments `one_club_responses` and
  `two_nt_response`, strong jump shift 15+, two-level new suit and the
  three-card minor first, as BBA (2026-09-22); the raise structure over 1M
  (2026-09-23, one detail still to confirm); total points count length
  (2026-09-23); Walsh's game force at 12+.
- **BBA probes:** `rbb probe` on Basic-Bridge for the `bba` raise model
  (2026-09-24, the tables in "BBA treatment"); `probes/sjs-1H.toml`,
  `probes/ijs-1S.toml`, `probes/drury-opener-21GF-DEFAULT.toml` and
  `probes/drury-opener-21GF-GIB.toml` (2026-09-25).
- **Corpus measurements:** strong jump shifts on HCP, the fourth trump
  with shortness, over 1♥ 1♠ before a five-card minor, and the Drury
  trial (not adopted), all 2026-09-25.
- **Where we differ:** "Accepted differences from BBA"; the invitational
  jump shift, where par beat BBA's 10-12 HCP range and ours stays
  (2026-09-25).
- **No limit raise on the card (2026-09-30):** BBA's own auctions on the
  vanilla SAYC random set (`.rbb-cache/random/README.md`) for 2M up to
  12; the thresholds measured on that set, the corpus and the 21GF
  random set (the section above). No probe: BBA's bare card answers the
  four-trump hands with Bergen, so it cannot show a plain-SAYC choice.
- **Rick, 2026-11-06** (bridge-classroom-bug-artifacts #87): the weak
  three-card raise goes through 1NT on 2/1 cards; **2026-11-07**: 5-7
  support points, the direct raise constructive ("with 9 support points
  a direct, constructive raise is correct"). Standard 2/1 practice,
  not yet cited.
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB (top 5,000 positions of 100,000 random deals), Rick 2026-11-25 (BIDDING-MODEL 3.6 and 4.3): the description rules in the section of that date above.
- Rick, 2026-11-28: 4H/4S over 1C/1D preemptive, to play. Call grid (rusty-bidding-bot branch `undefined-calls`) for the hole; GIB's tree and Brill's rule sets for the meaning.
- Call grid, 2026-11-27 (rusty-bidding-bot docs/reviews/2026-11-27-call-grid.md, branch `undefined-calls`): GIB's tree and Brill's named rule sets define the call; Rick, 2026-12-02: fill the basic holes before the rebalance.
- Rick, 2026-12-06 (through the measurement session): fix the rules that bid 3NT with a known 8-card major fit; source rusty-bidding-bot 40a8e5c, docs/reviews/2026-12-06-sim-offline-check.md; measured on 100,000 random deals and the BEN match ("3NT with a known eight-card major fit" above, responder-rebids.notes.md).
- Rick 2026-12-10: foundation pass, measured and not adopted (section above).
- **Soloway jump shifts (2026-12-13)**, web pages read that day:
  - ACBL, "Mike's Advice" column (ACBL staff), posted 2018-08-10, updated
    2020-10-23, https://www.acbl.org/?p=4058 (rebrandedacbl.acbl.org/?p=4058
    in the search results): Paul Soloway's strong jump shifts, three kinds
    of hand (a terrific suit; a big hand with a suit of its own and
    support; a big balanced hand with a good suit, about 18-19 HCP, the
    unbid suits stopped), two-level jumps only. The most authoritative
    page found; it states no general floor.
  - Bridge Bum, "Soloway Jump Shifts",
    https://www.bridgebum.com/soloway_jump_shifts.php: about 15 or more
    points; one-suiter good 15-18 with a good long suit; two-suiter 5-4
    over a minor, 5-3 over a major; balanced 18-19; Root and Pavlicek
    suggest 17+. Relay follow-ups. The alternative floor of 15 and the fit lengths
    come from here.
  - Karen Walker, "Strong Jump Shifts by Responder (Soloway Style)",
    https://kwbridge.com/js.htm: four types, two of the top three honours
    for the one-suiter, opener's raise and rebid conventions (compared,
    not followed).
  - GIB system notes, "Soloway Jump Shifts" (GIB's four types, soloway.bid
    and above): opener's continuations reused.
  - Paraphrased; no text copied. Not found: Soloway's own writing or a
    Bridge Bulletin article with a Soloway byline; the sources are
    secondary. The suit-quality bar (two of A K Q) is Walker's phrase and
    the nearest numeric reading of "good" in the others.
- **Strong one-level path (2026-12-13):** `docs/strong-one-level-path.md` (design, sources) and `rules/slam/relay-continuations.notes.md` (decisions, measurement, sources): Cohen, Bridge World Standard, ACBL fourth-suit forcing, Dubois, Walker.
- **Standard Modern Precision over 1M (2026-12-16):** Neill, Standard Modern Precision 2nd ed., p. 69 (responses to 1H and 1S, the jump to game), pp. 134-135 (2/1 auctions); read from the private copy, cited by page, no text taken.
