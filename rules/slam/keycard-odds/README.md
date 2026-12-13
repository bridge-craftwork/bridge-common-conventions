# RKCB odds tables

`keycards-{0,1,2}.dlr` are dealer3 scripts (Rick, 2026-12-12): with the asker
(South) holding exactly 0, 1 or 2 keycards (the four aces and the trump king;
spades stand for every suit), a 2-D frequency of the combined NS HCP (0-40)
by North's keycards (0-5). `keycards-N.txt` is the output, checked in. The
numbers are the pack's: `we.keycards_high` (the odds between the counts an
ambiguous keycard answer leaves) reads them, averaged over the combined HCP
the auction allows and renormalised between the answer's counts.

Regenerate (seed fixed, 4,000,000 deals each, a few seconds):

    dealer3 -f none -s 20261212 keycards-1.dlr > keycards-1.txt

The engine embeds the output (rusty-bidding-bot,
`scripts/keycard_table_from_pack.py PACK_DIR > crates/engine/src/keycard_table.rs`),
and a test there checks that the embedded table equals these files.
Reproduces Rick's table for South holding 1: P(4 | "1 or 4") 0.0% at 20
combined HCP, 0.5% at 22, 3.8% at 24, 10% at 25, 25% at 26, 52% at 27, 81% at
28, 97% at 29, 100% from 30; P(3 | "0 or 3") 34% at 20, 59% at 21, 81% at 22,
93% at 23, 98% at 24, 99.7% at 25, 100% from 26.

**On fit deals (Rick 2026-12-12, calibration of `we.keycards_assume_high`).** The tables above
are not conditioned on a trump fit, but a keycard ask is made with one, and a fit puts the trump
king and length in the same hands. `keycards-fit.txt` counts the same cells on the 10,485,760
random solved deals of Richard Pavlicek (c) 2007, rpbridge.net (noncommercial use, aggregates
only), asker North in every rotation, eight or more spades between the hands:
`build_keycards_fit.py RBB OUT`. "1 or 4" is four 10% / 52% / 97% at 25 / 27 / 29 combined HCP
unconditionally (the tables above) and 21% / 75% / 99% on fit deals. Calibration of the fit
table's P(higher) by band against held-out halves of the 10M agrees to 0.1 point.
`we.keycards_high` and `we.keycards_assume_high` both read it (the fit-conditioned table, since rbb 5223a55);
the unconditional tables above are the dealer3 derivation and the cross-check.
