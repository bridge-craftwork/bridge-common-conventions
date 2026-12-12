# Tuning

Rusty's private constants: the numbers and switches the rules read by name
(`param x = tuning.<section>.<key>`) instead of writing them as literals,
set per robot by profiles. They are **not card vocabulary**: no card field,
editor, `.bbsa` export or shared name list sees them, and they carry **no
stability promise** (docs/CONTRACT.md, section 12). The design is
rusty-bidding-bot's `docs/phase-a/tuning-layer.md`; the engine's promises
are in its `docs/CONTRACT.md`, "Tuning".

- `common.toml` declares every value: one table per section, one quoted key
  per line, `"<key>" = { value = 19, min = 15, max = 22, kind = "agreement",
  desc = "..." }`. `value` is today's literal (the value a card that picks
  no profile plays); `kind` is Phase A's class (`agreement`, `judgment`,
  `switch`). A rule reads it as `tuning.<section>.<key>`, with no `default`.
- A value may be a **table keyed by shape** (`value = { "2-2-4-5" = [...],
  any = [...] }`; in a profile `[tuning."<key>"]` with a row a line). The
  engine reads tables itself: `valuation.hand_quality.fitted.<name>` is
  the fitted count `hand_quality(<name>)` (rows: the threshold, then
  weights in hundredths; rusty-bidding-bot docs/CONTRACT.md). No `param`
  reads one.
- `<profile>.toml` holds `[profile]` (`description`), `[tuning]` (only keys
  of `common.toml`, only where the profile differs) and `[card]` (card
  field values the profile plays where a card is silent). Profiles are
  flat: none extends another.

Which profile a side plays: `--tuning P` (or `--ns-tuning`, `--ew-tuning`,
`--set tuning=P`, a `.test` card line's `tuning=P`), else the card JSON's
`metadata.tuning`, else, during the migration, `general.system = brill`
(`brill`) or an explicit `general.style = bba | gib | standard`; else none:
`common.toml` alone. A card that leaves `general.style` unset plays no
profile, as it reads `style is standard` false today.

| Profile | Who | Picked today by |
|---|---|---|
| (none) | every card that sets no style: 21GF-DEFAULT, 21GF-GIB, BEN-GIB-BBO, the PBS cards | nothing |
| `standard` | the textbook treatments (`style is standard`) | `general.style = standard` |
| `bba` | BBA (EPBot), as probed | `general.style = bba` |
| `gib` | GIB, as its bidding tree shows | `general.style = gib` |
| `brill` | Thorvald Aagaard's Brill | `general.system = brill` (Brill.json) |
| `ben` | BEN (plays our default today) | `metadata.tuning` only |
