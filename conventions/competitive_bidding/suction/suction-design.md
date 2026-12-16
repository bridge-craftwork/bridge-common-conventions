# Suction across contexts: design note

Status: **draft for Rick's review** (2026-12-13). Nothing here is built. The
ruling it follows is Rick's of 2026-12-13 (section 7). The implementation is
for a Sonnet agent once Rick has answered section 8.

Inspected with `rbb bid rules` (rbb 0.24.0, rule language 5, the #163
`ew-card` build) on this branch's rules (`--rules` this worktree,
`bottom-review` at 2129fb3).

## 1. What exists today

### 1.1 The module

`suction.bid` (module `suction`, `needs vs-1nt`) plays over their 1NT, direct
and balancing, `after (1N) | (1N) P (P) when def is competitive_bidding/suction`,
where `def = defence_to_1nt.strong`. `rbb bid rules -a "1NT" -d E --set
defence_to_1nt.strong=competitive_bidding/suction` lists the six calls at
priority 0, below vs-1nt's seven-card preempts (priority 1):

| Call | Shows | Ask it sets |
|------|-------|-------------|
| X   | C+H, 4-4 with 9 cards | `suc_pick(C,H)` |
| 2♣  | `suction_one(D)` or H+S 5-4 | `suc_relay(D)` |
| 2♦  | `suction_one(H)` or S+C 5-4 | `suc_relay(H)` |
| 2♥  | `suction_one(S)` or C+D 5-5 | `suc_relay(S)` |
| 2♠  | `suction_one(C)` or D+H 5-5 | `suc_relay(C)` |
| 2NT | D+S 5-5 | `suc_pick(D,S)` |

Every call also needs `hcp+length_points >= 10` and `hcp <= 17` (tuning
`competitive.suction.direct.suction.*`). `suction_one(x)` is six or more
cards, or a good five, with no second four-card suit beside it.

The answers are already keyed on asks, not on auctions:

- `suc_relay(x)`: advancer bids `cheapest(x)`. The rule allows RHO's P, X or XX.
- `suc_pick(a,b)`: advancer bids the longer suit, the higher one when equal.
- `suc_correct(x)`: the overcaller passes with the one-suiter or shows the
  pair. Each correction is a fixed call: 2♥ then vs-1nt's `nt_majors`; 2♠
  then `suc_keep(S,C)`; 2NT then `nt_minors`; 3♦ then `suc_keep(D,H)`. This
  works over RHO's P or X.
- `suc_keep(a,b)`: advancer passes or corrects.

The 2026-10-05 self A/B added the corrections over their X and XX. Those two
bugs caused the -1400 and the passed-out redouble (suction.notes.md).

### 1.2 The defence_to_1nt fields

`functions.toml [defence_to_1nt]` has the parts `strong` and `weak`. A card
fills a part through the convention entry's `for` list. For example,
21GF-DEFAULT imports `"competitive_bidding/cappelletti": {"for":
["defence_to_1nt.strong"]}`. Some facts about how these fields are used:

- **Only `strong` is read.** `vs-1nt.bid`, `overcalls.bid`, `cappelletti.bid`,
  `multi-landy.bid`, `dont.bid`, `meckwell.bid` and `suction.bid` all take
  `param def = defence_to_1nt.strong`. That defence is played against every
  1NT range. `defence_to_1nt.weak` is never read. Its own description says
  "Not read by the rules yet".
- `competitive.vs_1nt_strong_includes` (int 8-20, "a 1NT whose range includes
  this point count gets vs_1nt_strong") is declared but read nowhere.
- `competitive.vs_1nt_{strong,weak}.{dbl,2c,...}` are text fields that only
  explain the defence chosen.
- **Every stock card fills only `strong`.** The 23 `.bbsa` cards in
  rusty-bidding-bot `cards/bbsa/` import to Cappelletti, Multi-Landy or
  nothing. None leaves `weak` set, none plays Suction, and none sets
  `vs_1nt_strong_includes`.
- `announced-names.toml` "Suction" sets both parts to Suction.

### 1.3 The other contexts today

Over their strong 1♣ (EW Standard-Modern-Precision), 1♣-1♦, their 2NT and
2♣-2♦, nothing bids except the generic advances.bid fallbacks ("Extra values:
six or more, 16+", priority -6) and the pass. Mathe and CRASH, when the card
turns them on, bid over `(1C:strong_club)` only, in the direct seat.

Over their strong 2♣, `vs-preempts.bid:80` already defends naturally:
`after (2C) when rho.hcp.min >= their_strong_2c_min` (17, a shared primitive
define). Its calls are X for good clubs, 2♦/2♥/2♠ natural, and the three-level
preempts. A Suction context over 2♣ has to take over those calls.

## 2. Card fields

### 2.1 The contexts: a function with parts (recommended)

Rick asked for one Suction convention with a per-context on/off setting that
maps onto defence_to_1nt without duplicating it. Card entries already say
"this convention fills these parts" (`for`). So the cleanest per-context
switch is a second function, built like `defence_to_1nt`:

```toml
# functions.toml
[defence_to_strong_openings]
name  = "Defence to their strong or artificial openings"
parts = ["strong_1c", "1c_1d", "strong_2c", "2c_2d", "2nt"]
```

Suction's `convention.toml` gets `implements = ["defence_to_1nt",
"defence_to_strong_openings"]` and `contexts = ["vs_notrump",
"vs_openings"]`. Rick's seven contexts then become seven parts on one card
entry:

```json
"competitive_bidding/suction": { "for": [
  "defence_to_1nt.strong", "defence_to_1nt.weak",
  "defence_to_strong_openings.strong_1c", "defence_to_strong_openings.1c_1d" ] }
```

| Rick's context | Card part |
|----------------|-----------|
| nt_strong | `defence_to_1nt.strong` (existing) |
| nt_weak   | `defence_to_1nt.weak` (existing, read for the first time; see 2.2) |
| strong_1c | `defence_to_strong_openings.strong_1c` |
| 1c_1d     | `defence_to_strong_openings.1c_1d` |
| strong_2c | `defence_to_strong_openings.strong_2c` |
| 2c_2d     | `defence_to_strong_openings.2c_2d` |
| 2nt       | `defence_to_strong_openings.2nt` |

Why a function rather than five booleans:

- **Conflicts become visible.** Mathe and CRASH also defend against the
  strong 1♣. They would declare `implements = ["defence_to_strong_openings"]`,
  and a card with Mathe and Suction both filling `strong_1c` is reported as a
  conflict. That is the same check the card tools already make for two 1NT
  defences.
- **One mechanism.** The 1NT parts and the new parts are read the same way:
  `param s1c = defence_to_strong_openings.strong_1c`, then `when s1c is
  competitive_bidding/suction`.
- **The natural defence over 2♣ steps aside when the part is filled.**
  vs-preempts' `(2C)` block adds `when s2c is none`.

The alternative is five suction treatments (`competitive_bidding/suction:strong_1c
= true`, and so on) with nt_* left on defence_to_1nt. That is simpler, but it
splits the contexts across two mechanisms and leaves Mathe + Suction
undetected. See question Q1.

**Defaults.** Unset parts read `none`, so nothing changes on any stock card.
Mathe and CRASH keep working from `play` alone (their rules do not read the
part). A card that names them for `strong_1c` gets the conflict check.

### 2.2 nt_weak and nt_strong: reading the weak part

The weak part has to be read by **every** defence, not only Suction.
Otherwise a card with strong = Cappelletti and weak = Suction bids both
defences over a weak 1NT. This work comes first and is the only change
outside Suction's own files.

In `vs-1nt.bid`, which holds the shared defines:

```
param  defw = defence_to_1nt.weak default none
param  inc  = competitive.vs_1nt_strong_includes default 15     # see Q4
define their_nt_strong = (rho.opened, rho.hcp.min<=inc, rho.hcp.max>=inc)
                       | (lho.opened, lho.hcp.min<=inc, lho.hcp.max>=inc)
define nt_weak_part    = !(defw is none), !their_nt_strong
```

The definitions read their own module's card parameters (LANGUAGE.md,
"Named conditions"), so `nt_weak_part` means the same thing in every module.
The opener's range comes from **their** side: the announced range their card
gives the 1NT (`E: 15-17 hcp*` in the review). Our card says only where we
draw the line between weak and strong (`inc`), which is our agreement.

Each defence module changes from `when def is X` to:

```
param  defw = defence_to_1nt.weak default none
... when (def is X, !nt_weak_part) | (defw is X, nt_weak_part)
```

`overcalls.bid`'s `nt_def is none` and vs-1nt's `!(def is none)` change the
same way. A card with `weak` unset gives `nt_weak_part` false everywhere, so
it plays exactly as today. All stock cards are in that case.

### 2.3 The balancing rotation

The setting is a Suction treatment in `convention.toml`:

```toml
[treatments.balancing]
kind    = "enum"
label   = "Suction in the balancing seat"
options = ["direct", "rotated"]
default = "direct"
desc    = "rotated: a suit bid shows the next two suits up, or the suit above those (2♣ = ♦+♥ or ♠), so the overcaller plays his one-suiter and the opener is on lead; X and NT keep their direct meanings"
level   = 9
```

`direct` is today's behaviour: the same meanings at `(1N) P (P)`. The seats it
covers are the pass-out seats `(1N) P (P)` and `(2N) P (P)`. In both, the
opener sits on our left. With `rotated`, the overcaller names his one-suiter
himself, so he declares it and the opener leads. Q2 asks whether the
fourth-seat positions after 1♣-1♦ and 2♣-2♦ should also take the rotation,
since the opener is on our left there too.

### 2.4 The penalty double over a weak 1NT

```toml
[treatments.weak_nt_double]
kind    = "enum"
label   = "Suction double of a weak 1NT"
options = ["suction", "penalty"]
default = "suction"
desc    = "penalty: over a 1NT that is weak (competitive.vs_1nt_strong_includes), X is for penalties, 15+ HCP, and clubs and hearts have no call"
level   = 9
```

With `penalty`, the X rule is the shared one: `hcp >= nt_double_min`
(penalty-doubles.bid, a primitive set to 15), `sets ask=nt_penalty`. Advancer
then uses vs-1nt.bid's existing `nt_penalty` answers. The option applies only
where `nt_weak_part` holds and Suction fills `weak`. The default keeps
today's X (clubs and hearts) against every range. See Q3 for what the
clubs-and-hearts hand does.

### 2.5 Migrations

Nothing is renamed. `defence_to_strong_openings` and the two treatments are
additions, so no migration is required.

One migration is optional, a 3.2 to 3.3 step: an entry for
`competitive_bidding/mathe` or `competitive_bidding/crash` with `play`
true and no `for` gets `for: ["defence_to_strong_openings.strong_1c"]`, so
old cards take part in the conflict check. No stock card plays either
convention.

The rusty-bidding-bot side has one stale reference.
`probes/self-ab.toml [suction]` still sets the schema-2 path
`competitive.vs_1nt_strong.system=suction`. It should set
`defence_to_1nt.strong=competitive_bidding/suction`.

## 3. Recognising their opening: always from their side

The Mathe, CRASH and two-suited-overcalls bugs (ede5520, 81b663c) all came
from reading **our** card to decide what **their** call meant. Every context
below is recognised from the opener's side: an opening override that their
card declares, or what their calls have shown in the auction so far. **No
Suction rule reads one of our own fields about the opening's meaning.**

| Context | Pattern | Condition (all public) |
|---------|---------|------------------------|
| strong_1c | `(1C:strong_club)` | none. The override is declared by `precision-1c-opening.bid` (`opening 1C = strong_club`) on the opener's card. |
| 1c_1d | `(1C:strong_club) P (1D)` | `rho.last_artificial`. SMP's 1♦ is `Negative: 0-7, artificial`. Under Precision's `responses = natural` treatment, 1♦ is a natural positive and not artificial, so it is excluded. |
| strong_2c | `(2C)` | `rho.hcp.min >= their_strong_2c_min`. This is vs-preempts' shared primitive (17). Precision's natural 2♣ (10-15) fails it. |
| 2c_2d | `(2C) P (2D)` | `lho.hcp.min >= their_strong_2c_min, rho.last_artificial`. 2♦ waiting is marked `[art]` in strong-openings.bid:126. |
| nt_strong / nt_weak | `(1N)` (`(1N) P (P)` balancing) | `their_nt_strong` / `nt_weak_part`, from their announced range (2.2). |
| 2nt | `(2N)` (`(2N) P (P)` balancing) | none. A plain `(2N)` binds only the standard natural meaning. |

Each context goes into one `define auction` in suction.bid so that the answer
rules can name it:

```
define auction suc_vs_1c   = (1C:strong_club)
define auction suc_vs_1c1d = (1C:strong_club) P (1D)  when rho.last_artificial
define auction suc_vs_2c   = (2C)                     when rho.hcp.min >= their_strong_2c_min
define auction suc_vs_2c2d = (2C) P (2D)              when lho.hcp.min >= their_strong_2c_min, rho.last_artificial
```

**Gap found while writing this.** Precision's natural 2♣ opening declares no
override; only 1♣ does. A plain `(2C)` therefore still *binds* an SMP 2♣.
The 17-HCP floor in the `when` is what keeps strong-2♣ defences off it today.
That works, but it is a reading by strength. The proper fix is
`opening 2C = natural` in `precision-1c-opening.bid` (a meaning name such as
`precision_clubs`), after which a plain `(2C)` binds only a strong 2♣. That
change touches every `(2C)` rule, so it should be a separate small PR before
or alongside this one (Q5). Benjamin twos have the same issue: 2♦ is the game
force and 2♣ is eight or nine playing tricks.

For the BBA arm, `bba_opp.py --bba-read` must name a card with
`bidding_conventions/precision_1c` on. The Mathe notes record that the .bbsa
import does not switch it on. Otherwise `(1C:strong_club)` never binds and
Suction never fires. The measurement checks that the number of changed
boards is above zero.

## 4. Rule layout

### 4.1 The rotation, written once per strain

The meanings depend on the strain, not the level. A suit bid in strain s
shows next(s), or the two suits after it. NT shows ♠+♦ and X shows ♥+♣. The
X of 1♣-1♦ and 2♣-2♦ is a double of their artificial response. Per context,
the calls are:

| Context | X | ♥ or ♠+♣ | ♠ or ♣+♦ | ♣ or ♦+♥ | ♦ or ♥+♠ | NT ♠+♦ |
|---------|---|---------|---------|---------|---------|--------|
| strong_1c | X | 1♦ / 2♦j / 3♦jj | 1♥ / 2♥j / 3♥jj | 1♠ / 2♠j / 3♠jj | 2♣ / 3♣j | 1NT |
| 1c_1d | X (of 1♦) | 2♦ (cue) | 1♥ / 2♥j | 1♠ / 2♠j | 2♣ / 3♣j | 1NT |
| nt (2-level) | X | 2♦ | 2♥ | 2♠ | 2♣ | 2NT |
| strong_2c | X | 2♦ / 3♦j | 2♥ / 3♥j | 2♠ / 3♠j | 3♣ | 2NT |
| 2c_2d | X (of 2♦) | 3♦ | 2♥ / 3♥j | 2♠ / 3♠j | 3♣ | 2NT |
| 2nt | X | 3♦ | 3♥ | 3♠ | 3♣ | 3NT |

(j = jump, jj = double jump.) Over 1NT the three-level jumps stay vs-1nt's
seven-card preempts, as today. Rick's ruling does not list 1NT among the
contexts where level shows shape.

One rule block per context, each a short list. The shapes come from one
`define` per (strain, tier), so a block reads like this:

```
after suc_vs_1c when s1c is competitive_bidding/suction
  1D  "Suction: hearts, or spades and clubs"   alert  artificial
      shows suc_one_light(H) | suc_two_light(S, C), suc_hcp_vs_strong
      sets  ask=suc_relay(H)
  2D  "Suction: long hearts, or spades and clubs"   alert  artificial
      shows suc_one(H) | suc_two(S, C), suc_hcp_vs_strong
      sets  ask=suc_relay(H)
  ...
```

### 4.2 Level shows shape: the tiers

The rule is one principle: **the shape floor is set by the level at which our
side may have to play, which is the level of the relay or of the
correction.** HCP stays flat within a context. Over 1NT this reproduces
today's definitions: 5-4 where the pair is played at the two level, 5-5 where
it may be played at three. The one exception is 2♠'s club one-suiter (relay
3♣), which moves to the long tier. That is what Bridge Bum says ("a 6+ card
suit if forcing the bidding to the 3-level") and it fixes a recorded
deviation. No stock card plays Suction, so this moves no stock card. It is
measured with self_ab (section 6).

| Tier (where we play) | One-suiter define | Two-suiter define |
|----------------------|-------------------|-------------------|
| light (1 level) | `suc_one_light(x)`: five or more | `suc_two_light(a,b)`: 5-4, or 4-4 at favourable vulnerability (as Mathe and CRASH) |
| sound (2 level) | `suc_one(x)`: today's `suction_one` | `suc_two(a,b)`: 5-4 or longer |
| long (3 level) | `suc_one_long(x)`: six or more, a good six or seven | `suc_two_long(a,b)`: 5-5 or longer |
| freak (4 level) | `suc_one_freak(x)`: seven or more | `suc_two_freak(a,b)`: 6-5 or longer |

The lengths appear only inside these eight defines, each marked as an
agreement primitive in the style of vs-preempts' `their_strong_2c_min`. Rule
lines read the words, never numbers. `freak` uses the shape words from the
freak-patterns work where those apply.

HCP bands are named once per context family:

- `suc_hcp_vs_nt`: the existing tuning, 10+ points counting length, HCP at
  most 17.
- `suc_hcp_vs_strong`: over 1♣, 1♣-1♦, 2♣, 2♣-2♦ and 2NT. The default is
  Mathe's and CRASH's 6-14 HCP, since the strength is theirs (Q6).

### 4.3 Shared answers, keyed on the ask

The existing ask names stay. The changes are:

- **`suc_relay(x)`** is unchanged: `cheapest(x)` works at every level.
- **`suc_correct(x)`**: the fixed calls become `cheapest(...)`, so one rule
  per strain works in every context and level. The pair is shown by bidding
  the cheapest of its first suit. Advancer then keeps it or corrects
  (`suc_keep(a,b)`).
  - The two 1NT shortcuts stay where they are cheaper and already measured:
    2♥ → `nt_majors`, and the 2NT minors → `nt_minors`.
  - Over 2NT, the minors after 3♥ are shown with 3NT → `nt_minors`, the same
    shape as 2NT over 1NT.
- **`suc_pick(a,b)`**: unchanged.
- **Balancing rotation**: two new asks.
  - `suc_pair(x)`: the overcaller holds the pair next(x)+next2(x) or the suit
    next3(x). Advancer bids the cheaper of the pair he prefers.
  - `suc_fix(x)`: the overcaller passes with the pair or bids his one-suiter.
    His pass of advancer's choice ends it. With the one-suiter he declares,
    which is the point of the rotation.

### 4.4 Over their X, XX and bids: written from the start

Mathe and CRASH lost most of their points where advancer or the overcaller
had no rule after the opponents doubled or redoubled. Here every answer rule
carries `rho.last=P | rho.last=X | rho.last=XX`, as `suc_relay` already does.
Six positions get a `.test` case each:

1. **Their X of our artificial call** (`(1C) 1D (X)`): advancer still relays
   (`cheapest(H)`). Pass would leave 1♦ doubled in a suit we may not hold.
2. **Their XX of our X** (`(1C) X (XX)`, `(1N) X (XX)`): advancer picks
   (`suc_pick`). The 1NT case exists today.
3. **Their X of advancer's relay** (`... 1H (X)`): the overcaller passes with
   the one-suiter or corrects. This exists for 1NT; it is generalised with 4.3.
4. **Their X of the overcaller's correction**: advancer keeps or corrects
   (`suc_keep` with `rho.last=X`).
5. **Their bid over our call** (`(1C) 1D (1S)`): advancer passes or bids the
   relay suit naturally with three or more cards at the next level. The
   overcaller, if it comes back to him, bids his suit with the one-suiter,
   otherwise passes. This is written minimally and noted as a gap.
6. **Backstop**: `artificial_contract` (an engine term). If our last bid is
   artificial, the next of us to call never passes it out. A rule under `when
   artificial_contract` bids the cheapest suit the call could hold. This
   catches any path the list above misses.

## 5. Tests (`suction.test`)

Use the #163 `ew-card` line: NS play Suction, and EW play the card whose
opening we defend against. One block per context:

```
# Suction over their strong club: NS 21GF-DEFAULT with Suction for strong_1c, EW SMP.
card    21GF-DEFAULT defence_to_strong_openings.strong_1c=competitive_bidding/suction
ew-card Standard-Modern-Precision
dealer  E
S 5.KQJ75.4.AQ8762   | 1C        | X   | hearts and clubs
S 5.AKJ75.Q74.Q87    | 1C        | 1D  | hearts, light tier
S 5.AKJ9754.Q4.87    | 1C        | 2D  | long hearts: the jump shows shape
N 9843.875.K32.J94   | 1C 1D X   | 1H  | their double of the artificial 1♦: still relay (4.4, 1)
N 98.8754.K32.J943   | 1C X XX   | 1H  | their redouble of our X: pick hearts (4.4, 2)
```

Each context needs:

- one case per call and tier;
- advancer's relay and pick;
- the overcaller's pass and correction;
- the six interference positions of 4.4.

**Negative cases** carry the "read from their side" guarantee:

- EW Precision with `responses=natural`: `1C P 1D` does not trigger 1c_1d.
- EW SMP's natural 2♣: strong_2c does not fire.
- NS card with a *natural* 2♣ of its own, against EW's strong 2♣: strong_2c
  still fires. This is the ede5520 shape.
- 21GF-DEFAULT on both sides (no strong club): strong_1c does not fire over a
  natural 1♣.

Weak NT: EW `21GF-DEFAULT` with `notrump.one_nt.range_min=12,
range_max=14`, and NS with Cappelletti for strong and Suction for weak, both
ways. The penalty-X option and the balancing rotation get a block each.

The existing 1NT cases stay, unchanged except the 2♠ club one-suiter, which
now needs six cards.

## 6. Judging

Each context is its own A/B: the part unfilled (base) against filled
(variant), with everything else the same. The verdict uses the side that made
the first differing call (NS), with contract errors p-weighted
(`errors_diff.py`, `--p-model default`). The verdict needs both board halves
to agree. There is no BBA reference for Suction.

**Deals.** About 2,000 per context, targeted with `rbb select --from
pavlicek --rotate --where ... --pbn`. They go through self_ab's no-reference
path (#158), so each deal gets a four-pass reference and both arms are our
own. The conditions, written per context:

- **strong_1c / 1c_1d**: East 16+ (unbalanced, or balanced 17+). South 6-14
  with a five-card suit or a 5-4 two-suiter. For 1c_1d, also West 0-7.
- **strong_2c / 2c_2d**: East 22+, or 19+ unbalanced. South as above.
- **nt_strong**: East 15-17 balanced. **nt_weak**: East 12-14 balanced, with
  EW `--ew-set` to a 12-14 range.
- **2nt**: East 20-21 balanced.

**Over strong 1♣ and 2♣: whole table beside the verdict.** The opponents'
bidding over our call is part of the story, as it was for Mathe and CRASH.
Each result reports:

1. **VERDICT**: NS contract errors, p-weighted.
2. **Whole table**: both sides' contract and doubling errors, and the net
   IMPs to the defenders. This is errors_diff's context lines, plus
   `sideimps.py` as a third opinion.

Each is run against two 1♣ bidders:

- **Our Standard-Modern-Precision**: `compare --ns-set` for the part, with
  `--ew-card Standard-Modern-Precision`, both arms on the same deals.
- **BBA Precision**: `probes/tools/bba_opp.py run --rusty-card <ns on|off>
  --bba-bbsa cards/bbsa/Precision.bbsa --bba-read <Precision card with
  precision_1c on>`, then `score off on`, on rbb branch `bba-opp`. Run
  through `cpu-gate.sh -c 6`, since bba-cli is spawned once per call.

**Over 1NT and 2NT**: self_ab (`probes/self-ab.toml [suction]`, its card
path corrected as in 2.5), with a new entry each for nt_weak (EW weak-NT
card) and 2nt. Over 1NT the only intended change is the 2♠ club tier; any
other changed call is a bug.

**Tripwires**: `bid test` on the whole pack, and `compare --limit 50` on all
scenarios. With the default card, zero calls should change: no stock card
fills a new part or the weak part.

## 7. Sources

- **Bridge Bum, "Suction"** (https://www.bridgebum.com/suction.php, read
  2026-12-13). It gives the 1NT meanings and wrap-around, a good 5+ at the
  two level, 6+ when forcing to the three level, 5-5 for a two-suiter partner
  must take at three, and that advancer assumes the one-suiter and gives
  preference after X and 2NT. It also notes that the ACBL disallows Suction
  over 1NT in Basic and Basic+ and allows it in Open and Open+. The page says
  nothing about other openings or the balancing seat. Existing source of
  suction.notes.md.
- **Rick's ruling, 2026-12-13** (memory `suction-ruling.md`), which covers:
  - the same meanings over 1♣ and over 2♣/2♦ one level up;
  - the seven contexts as one convention;
  - the penalty-X option over a weak NT;
  - the balancing rotation (2♣ = ♦+♥ or ♠), so the strong opener stays on
    lead;
  - level shows shape at a flat HCP range, with the shape floors named;
  - the whole-table judging against our SMP and BBA Precision.

  It corrects his earlier example of "2NT = clubs or reds", which was wrong.
- **ACBL**: Suction over a strong artificial 1♣ is allowed (Rick, 2026-12-13).
  The chart section should be quoted in suction.notes.md when this is built.
  The ACBL convention-chart PDF refused an automated fetch (403).
- **This note's own choices**, not cited:
  - the tier principle (shape floor by the level of play);
  - the light tier's 4-4 at favourable (taken from Mathe and CRASH);
  - the 6-14 HCP band over strong openings;
  - `vs_1nt_strong_includes` defaulting to 15;
  - the backstop over `artificial_contract`.

## 8. Questions for Rick

- **Q1. Function or treatments?** Section 2.1 recommends a
  `defence_to_strong_openings` function. Each context is then a part the
  Suction entry fills, and Mathe and CRASH can be detected as conflicts. The
  alternative is five Suction booleans. The function is what I would build
  unless you prefer the booleans.
- **Q2. Balancing scope.** Section 2.3 applies the rotation to the pass-out
  seats over 1NT and 2NT. After 1♣-1♦ and 2♣-2♦ we are also in fourth seat
  with the opener on our left. Should the rotation apply there too, when the
  option is on? Same rotation, wider scope.
- **Q3. The penalty X over a weak NT.** With X for penalties, ♣+♥ has no
  call. My plan is that it passes, or doubles with 15+. Is that right, or
  should 2♣/2♥ change meaning in that case?
- **Q4. Default for `vs_1nt_strong_includes`** when the weak part is filled
  but the line is unset. I propose 15, so 15-17, 14-16 and 13-15 count as
  strong and 12-14 as weak. BBO's cards write "Strong 16+", which would make
  14-16 weak.
- **Q5. Precision's 2♣ as an opening override.** Should `opening 2C = <natural
  name>` be added in precision-1c-opening.bid, as a separate small PR, so a
  plain `(2C)` binds only a strong 2♣? Today the 17-HCP floor in the `when`
  does that job. Benjamin's 2♣ and 2♦ need the same answer if Suction over
  2♣ should apply to Benjamin's 2♦.
- **Q6. HCP over strong openings.** Is the 6-14 band (Mathe and CRASH) right
  for all five strong-opening contexts? Over 2NT and 2♣-2♦ a little lighter
  might pay, but the measurement can decide.
- **Q7. The 2♠ club one-suiter over 1NT** moves to six or more cards (the
  long tier, as Bridge Bum says). Is it fine to change the 1NT module there,
  given self_ab confirms it?

## 9. Estimate (Claude hours)

| Step | Hours |
|------|-------|
| 0. Weak-NT part for all defences (2.2): eight modules, cases, tripwire | 1.5 |
| 1. Function, two treatments, optional migration, self-ab.toml path | 1.0 |
| 2. Suction rules: context patterns, tier defines, six context blocks, generalised answers, balancing asks, interference and backstop | 3.0 |
| 3. `.test` blocks with `ew-card`, including the negative cases | 1.5 |
| 4. Measurements: five targeted selects, self A/Bs, SMP and BBA runs (mostly CPU time; reading and notes) | 2.0 |
| **Total** | **about 9** |

Step 0 can merge on its own. Steps 1 to 3 form one PR. Step 4 goes into
suction.notes.md, and any fixes it finds come before the merge.
