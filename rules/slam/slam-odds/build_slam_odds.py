#!/usr/bin/env python3
"""Builds slam-odds.txt (train) and slam-odds-holdout.txt: aggregate counts of 12 and 13
double-dummy tricks in a suit contract, by combined role count, fit length and shortness,
from Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net
(noncommercial use; do not republish the deals). Only counts per cell are written; no deal
is kept. Sources `pavlicek:1M@k` (every tenth deal from index k): @0..@8 train, @9 held out.

    cd <rusty-bidding-bot> && python3 <pack>/rules/slam/slam-odds/build_slam_odds.py RBB OUT_DIR

RBB is an `rbb` with `select` (the index at ../rpdd-library/rpdd.zrd).

Cell key: the role count is the combined points of the two hands (24..40, clipped; the slam zone only, Rick 2026-12-12), the hand
with the fewer trumps (either, when equal) counting support points (HCP plus shortness in the
side suits, void 5, singleton 3, doubleton 1, capped by its trumps) and the longer hand
declarer points (HCP plus one for every card beyond four in a suit). fit = 8, 9 or 10+ (with equal trump length the count is both hands' HCP plus the larger shortness);
shortness = the best of void / singleton / none in the short-trump hand; q = the trump queen
in either hand; keycards missing from the pair (the four aces and the trump king): none, one,
two or more, or unknown (every deal). Suits are pooled as majors (spades, hearts) and minors
(diamonds, clubs); ties of each deal's four rotations all count (NS role in every rotation).
"""
import subprocess
import sys
from collections import defaultdict

RBB, OUT = sys.argv[1], sys.argv[2]
WORKERS = int(sys.argv[3]) if len(sys.argv) > 3 else 1
SUITS = ["clubs", "diamonds", "hearts", "spades"]
KING = {"clubs": "KC", "diamonds": "KD", "hearts": "KH", "spades": "KS"}
QUEEN = {"clubs": "QC", "diamonds": "QD", "hearts": "QH", "spades": "QS"}


def expr(x):
    side = [s for s in SUITS if s != x]

    def sp(h):
        raw = "+".join(f"({s}({h})==0?5:({s}({h})==1?3:({s}({h})==2?1:0)))" for s in side)
        return f"(({raw})>{x}({h})?{x}({h}):({raw}))"

    def lp(h):
        return "(" + "+".join(f"({s}({h})>4?{s}({h})-4:0)" for s in SUITS) + ")"

    def val(h, o):
        return f"(hcp({h})+({x}({h})<={x}({o})?{sp(h)}:{lp(h)}))"

    # Equal trump length: either hand may ruff, but the ruffing is done once: the pair counts
    # both hands' HCP and the shortness of ONE hand, the one with more (support points capped
    # by the trumps). Counting both overstated the HCP-light, shortness-heavy pairs (the held-out
    # log loss on 4-4 fits: both 0.1481, the larger 0.1458, HCP alone 0.1658).
    shn, shs = sp("north"), sp("south")
    both = f"(hcp(north)+hcp(south))"
    one = f"(({shn})>({shs})?({shn}):({shs}))"
    lp_n, lp_s = lp("north"), lp("south")
    unequal = f"({x}(north)<{x}(south)?({shn}+{lp_s}):({shs}+{lp_n}))"
    count = f"({both}+({x}(north)=={x}(south)?{one}:{unequal}))"
    clipped = f"({count}>40?40:{count})"

    def cls(h, o):
        v = " || ".join(f"{s}({h})==0" for s in side)
        sg = " || ".join(f"{s}({h})==1" for s in side)
        return f"({x}({h})<={x}({o})?(({v})?2:(({sg})?1:0)):0)"

    cn, cs = cls("north", "south"), cls("south", "north")
    short = f"({cn}>{cs}?{cn}:{cs})"
    fit = f"({x}(north)+{x}(south)>=10?2:{x}(north)+{x}(south)-8)"
    q = f"(hascard(north,{QUEEN[x]})||hascard(south,{QUEEN[x]})?1:0)"
    key = f"((({clipped}-24)*3+{fit})*3+{short})*2+{q}"
    where_base = f"{x}(north)+{x}(south)>=8 && {count}>=24"
    kc = f"(aces(north)+aces(south)+((hascard(north,{KING[x]})||hascard(south,{KING[x]}))?1:0))"
    return key, where_base, kc


def run(source, x, kcsel, thr):
    key, where, kc = expr(x)
    if kcsel == "m0":
        where += f" && {kc}==5"
    elif kcsel == "m1":
        where += f" && {kc}==4"
    elif kcsel == "m2":
        where += f" && {kc}<=3"
    out = subprocess.run(
        [RBB, "select", "--from", source, "--rotate", "--where", where, "--rate",
         f"tricks(north,{x})>={thr}", "--by", key],
        capture_output=True, text=True).stdout
    rows = {}
    for line in out.splitlines():
        p = line.split()
        if len(p) == 7 and p[0].isdigit():
            rows[int(p[0])] = (int(p[1]), int(p[2]))
    return rows


def build(sources, name):
    cells = defaultdict(lambda: [0, 0, 0, 0])
    from concurrent.futures import ThreadPoolExecutor

    jobs = []
    with ThreadPoolExecutor(WORKERS) as ex:
        for src in sources:
            for x in SUITS:
                cls_ = "M" if x in ("spades", "hearts") else "m"
                for kcsel in ("unknown", "m0", "m1", "m2"):
                    for thr in (11, 12, 13):
                        jobs.append((cls_, kcsel, thr, ex.submit(run, src, x, kcsel, thr)))
    for cls_, kcsel, thr, fut in jobs:
        for key, (n, k) in fut.result().items():
            c = cells[(cls_, kcsel, key)]
            if thr == 11:
                c[0] += n
            c[1 + (thr - 11)] += k
    with open(f"{OUT}/{name}", "w") as f:
        f.write("# trump class (M major, m minor), keycards missing from the pair, role count, fit (0:8 1:9 2:10+), "
                "shortness (0 none 1 singleton 2 void), queen (0/1), deals, deals with 11+, 12+ and 13 tricks.\n")
        f.write("# Aggregates of Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net; "
                "noncommercial use, deals not republished.\n")
        for (cls_, kcsel, key), (n, k11, k12, k13) in sorted(cells.items()):
            q = key % 2
            r = key // 2
            short = r % 3
            r //= 3
            fit = r % 3
            cnt = r // 3 + 24
            f.write(f"{cls_} {kcsel} {cnt} {fit} {short} {q} {n} {k11} {k12} {k13}\n")


build([f"pavlicek:1M@{k}" for k in range(9)], "slam-odds.txt")
build(["pavlicek:1M@9"], "slam-odds-holdout.txt")
