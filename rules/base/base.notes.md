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
- GIB's bidding tree (BBO's `gibrest`, archived in rusty-bidding-bot `.rbb-cache/gib-tree/xml/`), agreed-path comparison on 21GF-GIB, Rick 2026-11-25: "The openings against GIB's tree".
- Rebalance step 3 style A/B (2026-12-03): `compare --set` on 100k random deals against `rebal-games-runs/b4dac89.json`, `errors_diff.py`; runs in `bcc-worktrees/rebal-compete-runs/`.
