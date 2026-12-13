#!/usr/bin/env python3
"""Builds keycards-fit.txt: the keycard odds of the dealer3 tables (keycards-{0,1,2}.txt) on
deals where the pair HAS a trump fit, which is where a keycard ask is made. Aggregate counts
only, from Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net (noncommercial
use; the deals are not republished). The unconditional tables understate the higher count's
share on fit deals (a fit puts the trump king and length in the same hands): at 27 combined HCP
"1 or 4" is four 52% unconditionally and 75% with an eight-card fit (rkcb-1430.notes.md).

    cd <rusty-bidding-bot> && python3 <pack>/rules/slam/keycard-odds/build_keycards_fit.py RBB OUT_FILE

Rows: asker's keycards m (0-2), combined HCP, partner's keycards, deals. Spades are trump (the
suit is symmetric); the asker is North in every rotation of every deal; the fit is eight or
more spades between the two hands.
"""
import subprocess
import sys
from collections import defaultdict

RBB, OUT = sys.argv[1], sys.argv[2]
KS = lambda h: f"(aces({h})+(hascard({h},KS)?1:0))"
cells = defaultdict(int)
for k in range(10):
    for m in range(3):
        out = subprocess.run(
            [RBB, "select", "--from", f"pavlicek:1M@{k}", "--rotate", "--where",
             f"spades(north)+spades(south)>=8 && {KS('south')}=={m}", "--rate", "1", "--by",
             f"(hcp(north)+hcp(south))*10+{KS('north')}"],
            capture_output=True, text=True).stdout
        for line in out.splitlines():
            p = line.split()
            if len(p) == 7 and p[0].isdigit():
                key = int(p[0])
                cells[(m, key // 10, key % 10)] += int(p[1])
with open(OUT, "w") as f:
    f.write("# asker's keycards, combined HCP, partner's keycards, deals with an eight-card spade fit. "
            "Aggregates of Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net; "
            "noncommercial use, deals not republished.\n")
    for (m, h, k), n in sorted(cells.items()):
        f.write(f"{m} {h} {k} {n}\n")
