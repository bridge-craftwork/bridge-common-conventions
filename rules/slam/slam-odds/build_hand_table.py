#!/usr/bin/env python3
"""Builds slam-odds-hand.txt: how often ONE hand holds a role count, by its length in the trump suit.
Aggregate counts only, from Richard Pavlicek's 10,485,760 random solved deals, (c) 2007,
rpbridge.net (noncommercial use; no deal is kept). North's hand in every deal (the deals are
random, so every seat is alike).

    cd <rusty-bidding-bot> && python3 <pack>/rules/slam/slam-odds/build_hand_table.py RBB OUT_FILE

Rows: class (M major, m minor), role (dp: declarer points, HCP plus a point for each card beyond
four; tp: support points, HCP plus shortness in the side suits, void 5, singleton 3, doubleton 1,
capped by the trump length), trump length 0..13, count 0..40, hands.
"""
import subprocess
import sys
from collections import defaultdict

RBB, OUT = sys.argv[1], sys.argv[2]
SUITS = ["clubs", "diamonds", "hearts", "spades"]


def counts(x, role):
    side = [s for s in SUITS if s != x]
    if role == "dp":
        c = "hcp(north)+" + "+".join(f"({s}(north)>4?{s}(north)-4:0)" for s in SUITS)
    else:
        raw = "+".join(f"({s}(north)==0?5:({s}(north)==1?3:({s}(north)==2?1:0)))" for s in side)
        c = f"hcp(north)+(({raw})>{x}(north)?{x}(north):({raw}))"
    return f"{x}(north)*100+({c})"


cells = defaultdict(int)
for x in SUITS:
    cls = "M" if x in ("spades", "hearts") else "m"
    for role in ("dp", "tp"):
        out = subprocess.run(
            [RBB, "select", "--from", "pavlicek", "--where", "1", "--rate", "1", "--by", counts(x, role)],
            capture_output=True, text=True).stdout
        for line in out.splitlines():
            p = line.split()
            if len(p) == 7 and p[0].isdigit():
                key = int(p[0])
                cells[(cls, role, key // 100, key % 100)] += int(p[1])
with open(OUT, "w") as f:
    f.write("# class, role (dp/tp), trump length, role count, hands. Aggregates of Richard Pavlicek's 10,485,760 "
            "random solved deals (c) 2007, rpbridge.net; noncommercial use, deals not republished.\n")
    for k, n in sorted(cells.items()):
        f.write(f"{k[0]} {k[1]} {k[2]} {k[3]} {n}\n")

# The joint of HCP and support points for ONE hand, by trump length: what an equal-length pair
# needs (its count is both hands' HCP plus the larger shortness; partner's HCP and his shortness
# are asked of this table). Rows: class, trump length, HCP, shortness points (capped by the
# trumps), hands. A second file, next to OUT_FILE.
joint = defaultdict(int)
for x in SUITS:
    cls = "M" if x in ("spades", "hearts") else "m"
    side = [s for s in SUITS if s != x]
    raw = "+".join(f"({s}(north)==0?5:({s}(north)==1?3:({s}(north)==2?1:0)))" for s in side)
    sp = f"(({raw})>{x}(north)?{x}(north):({raw}))"
    out = subprocess.run(
        [RBB, "select", "--from", "pavlicek", "--where", "1", "--rate", "1", "--by",
         f"{x}(north)*10000+hcp(north)*100+{sp}"],
        capture_output=True, text=True).stdout
    for line in out.splitlines():
        p = line.split()
        if len(p) == 7 and p[0].isdigit():
            key = int(p[0])
            joint[(cls, key // 10000, key // 100 % 100, key % 100)] += int(p[1])
with open(OUT.replace(".txt", "-joint.txt"), "w") as f:
    f.write("# class, trump length, HCP, shortness points, hands. Aggregates of Richard Pavlicek's 10,485,760 "
            "random solved deals (c) 2007, rpbridge.net; noncommercial use, deals not republished.\n")
    for k, n in sorted(joint.items()):
        f.write(f"{k[0]} {k[1]} {k[2]} {k[3]} {n}\n")
