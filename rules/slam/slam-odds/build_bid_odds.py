#!/usr/bin/env python3
"""Builds bid-odds.txt: the slam table of `slam-odds.txt` counted again on the deals our rules bid
to a target auction, one row per knowledge-feature key (Rick 2026-12-13; bid-odds.md). Aggregate
counts only, from Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net
(noncommercial use; no deal is kept or written).

    cd <rusty-bidding-bot> && ./cpu-gate.sh -c 6 python3 <pack>/rules/slam/slam-odds/build_bid_odds.py \\
        --rbb RBB --rules <pack> --variant splinters-on:bidding_conventions/splinters=true \\
        --variant splinters-off:bidding_conventions/splinters=false --out <pack>/rules/slam/slam-odds/bid-odds.txt

RBB is an `rbb` with `select` (the index at ../rpdd-library/rpdd.zrd, so run it from the
rusty-bidding-bot checkout), `call --batch --set` and `slam-check --auction`.

1. `rbb select` the deals of the sources (default `pavlicek:1M@0..@9`, all four rotations, North
   the dealer) that pass the target's prefilter, a condition no deal that bids the target fails.
2. For each card variant, bid them call by call with `rbb call --batch`, dropping a deal as soon
   as its auction leaves the target: one test that enforces every denial the auction makes.
3. Each deal that bids the target is keyed by what the auction showed of the hidden hand (`rbb
   slam-check --auction`, `slam::knowledge_key`): the trump class, its trump length and HCP
   ranges, its side-suit shortness (shown, passed up from N HCP, open). Variants whose auctions
   show the same things share a row.
4. Per row: the pair cells of slam-odds.txt (trump class, keycards missing, role count 24-40,
   fit, shortness, trump queen; deals making 11+, 12+, 13 tricks with the target's declarer),
   and the hidden hand's weights (declarer and support points by trump length, HCP by
   shortness points), each with its even and odd half (by deal index).
"""
import argparse
import json
import re
import subprocess
import sys
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor

SUITS = "CDHS"  # indices 0..3, as the engine's
HCP = {"A": 4, "K": 3, "Q": 2, "J": 1}

# Targets: the calls (regular expressions, named groups bind a strain across calls), the
# prefilter, the hidden hand's seat, the declarer's seat (North deals).
TARGETS = {
    "1x-1M-4M": {
        "calls": [r"1[CDHS]", "Pass", r"1(?P<M>[HS])", "Pass", r"4(?P=M)", "Pass"],
        "where": "hcp(north)>=11 && hcp(south)>=4 && ((hearts(north)>=4 && hearts(south)>=4)"
                 " || (spades(north)>=4 && spades(south)>=4))",
        "hidden": "N",
        "me": "S",
        "declarer": "S",
    },
}
SEATS = "NESW"


def call_text(c):
    if isinstance(c, str):
        return {"Double": "X", "Redouble": "XX"}.get(c, c)
    b = c["Bid"]
    s = {"Clubs": "C", "Diamonds": "D", "Hearts": "H", "Spades": "S", "NoTrump": "NT"}[b["strain"]]
    return f"{b['level']}{s}"


class Hand:
    def __init__(self, text):  # S.H.D.C
        parts = text.split(".")
        self.suits = {"S": parts[0], "H": parts[1], "D": parts[2], "C": parts[3]}
        self.len = {s: len(v) for s, v in self.suits.items()}
        self.hcp = sum(HCP.get(ch, 0) for v in parts for ch in v)

    def has(self, s, rank):
        return rank in self.suits[s]

    def aces(self):
        return sum(self.has(s, "A") for s in SUITS)

    def sp(self, t):
        raw = sum({0: 5, 1: 3, 2: 1}.get(self.len[s], 0) for s in SUITS if s != t)
        return min(raw, self.len[t])

    def lp(self):
        return sum(max(n - 4, 0) for n in self.len.values())

    def short_cls(self, t):
        side = [self.len[s] for s in SUITS if s != t]
        return 2 if 0 in side else (1 if 1 in side else 0)


def pair_cell(n, s, t):
    """The slam-odds.txt cell of the pair (n, s) with trump t, as build_slam_odds.py keys it."""
    ln, ls = n.len[t], s.len[t]
    if ln + ls < 8:
        return None
    if ln == ls:
        cnt = n.hcp + s.hcp + max(n.sp(t), s.sp(t))
    elif ln < ls:
        cnt = n.hcp + n.sp(t) + s.hcp + s.lp()
    else:
        cnt = s.hcp + s.sp(t) + n.hcp + n.lp()
    cnt = min(cnt, 40)
    if cnt < 24:
        return None
    cn = n.short_cls(t) if ln <= ls else 0
    cs = s.short_cls(t) if ls <= ln else 0
    fit = min(ln + ls, 10) - 8
    q = int(n.has(t, "Q") or s.has(t, "Q"))
    kc = n.aces() + s.aces() + int(n.has(t, "K") or s.has(t, "K"))
    missing = 5 - kc
    kcs = ["unknown", "m0" if missing == 0 else ("m1" if missing == 1 else "m2")]
    return [("M" if t in "HS" else "m", k, cnt, fit, max(cn, cs), q) for k in kcs]


def select(a, target, src):
    """The prefiltered deals of one source. Halves by the deal's key (a hash of the deal), so
    that a deal's four rotations fall in one half and every source splits evenly."""
    deals = []
    cmd = [a.rbb, "select", "--from", src, "--rotate", "--where", TARGETS[target]["where"],
           "--json", "-"]
    if a.limit:
        cmd += ["--limit", str(a.limit)]
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    for line in out.splitlines():
        d = json.loads(line)
        hands = d["deal"][2:].split()
        deals.append({"hands": hands, "tricks": d["tricks"], "half": int(d["key"][-1], 16) % 2})
    return deals


def batch(a, sets, reqs):
    """Answers the positions in `reqs` ({hand, auction}) with `rbb call --batch`, in order."""
    cmd = [a.rbb, "call", "--batch", "-c", a.card, "--rules", a.rules]
    for s in sets:
        cmd += ["--set", s]
    chunks = [reqs[i:i + a.chunk] for i in range(0, len(reqs), a.chunk)]

    def run(chunk):
        text = "".join(json.dumps({"hand": h, "auction": au, "dealer": "N", "vul": "None",
                                   "scoring": a.scoring, "id": str(i)}) + "\n"
                       for i, (h, au) in enumerate(chunk))
        out = subprocess.run(cmd, input=text, capture_output=True, text=True)
        rows = [json.loads(l) for l in out.stdout.splitlines() if l.startswith("{")]
        if len(rows) != len(chunk):
            sys.exit(f"call --batch answered {len(rows)} of {len(chunk)}: {out.stderr[-2000:]}")
        return [call_text(r["call"]) for r in rows]

    with ThreadPoolExecutor(a.workers) as ex:
        return [c for part in ex.map(run, chunks) for c in part]


def bid_to_target(a, sets, deals, target):
    pieces = TARGETS[target]["calls"]
    alive = list(range(len(deals)))
    auctions = {i: [] for i in alive}
    for k in range(len(pieces)):
        seat = SEATS.index(SEATS[k % 4])
        reqs = [(deals[i]["hands"][seat], " ".join(auctions[i])) for i in alive]
        calls = batch(a, sets, reqs)
        rx = re.compile(r"\s".join(pieces[:k + 1]))
        nxt = []
        for i, c in zip(alive, calls):
            auctions[i].append(c)
            if rx.fullmatch(" ".join(auctions[i])):
                nxt.append(i)
        print(f"  call {k + 1}: {len(nxt)} of {len(alive)} stay", file=sys.stderr)
        alive = nxt
    return [(i, " ".join(auctions[i])) for i in alive]


def key_of(a, sets, auction, trump):
    cmd = [a.rbb, "slam-check", "--auction", auction, "--trump", trump, "--card", a.card,
           "--rules", a.rules, "--me", TARGETS[a.target]["me"], "--json"]
    for s in sets:
        cmd += ["--set", s]
    return json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)["key"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rbb", required=True)
    ap.add_argument("--rules", required=True, help="the pack checkout the rules come from")
    ap.add_argument("--card", default="21GF-GIB")
    ap.add_argument("--variant", action="append", required=True,
                    help="NAME:path=value,path=value (card changes; NAME: for the card as it is)")
    ap.add_argument("--target", default="1x-1M-4M", choices=sorted(TARGETS))
    ap.add_argument("--sources", nargs="*", default=[f"pavlicek:1M@{k}" for k in range(10)])
    ap.add_argument("--limit", type=int, help="at most this many prefiltered deals per source")
    ap.add_argument("--scoring", default="IMP")
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--chunk", type=int, default=4000)
    ap.add_argument("--out", required=True)
    ap.add_argument("--dump", help="also write the deals that bid the target, as JSON lines, for a "
                    "held-out check: scratch only, never committed (Pavlicek's deals)")
    a = ap.parse_args()

    target = TARGETS[a.target]
    hid, me, dec = (SEATS.index(target[x]) for x in ("hidden", "me", "declarer"))

    # row key -> {"cells": {cell: [[n,k11,k12,k13] even, odd]}, "hand": {..: [even, odd]}, ...}
    rows = defaultdict(lambda: {"deals": [0, 0], "zone": [0, 0], "variants": set(),
                                "cells": defaultdict(lambda: [[0] * 4, [0] * 4]),
                                "hand": defaultdict(lambda: [0, 0]),
                                "joint": defaultdict(lambda: [0, 0])})
    keys = {}
    dump = open(a.dump, "w") if a.dump else None
    for src, spec in ((src, spec) for src in a.sources for spec in a.variant):
        if spec == a.variant[0]:
            deals = select(a, a.target, src)
            print(f"{src}: {len(deals)} prefiltered deals", file=sys.stderr)
        name, _, rest = spec.partition(":")
        sets = [s for s in rest.split(",") if s]
        print(f"{src} variant {name}: {sets}", file=sys.stderr)
        for i, auction in bid_to_target(a, sets, deals, a.target):
            trump = re.fullmatch(r"\s".join(target["calls"]), auction).group("M")
            kk = (name, auction)
            if kk not in keys:
                keys[kk] = key_of(a, sets, auction, trump)
            r = rows[keys[kk]]
            r["variants"].add(name)
            d = deals[i]
            half = d["half"]
            if dump:
                dump.write(json.dumps({"variant": name, "sets": sets, "auction": auction, "trump": trump,
                                       "hands": d["hands"], "tricks": d["tricks"], "half": half}) + "\n")
            r["deals"][half] += 1
            n, s = Hand(d["hands"][hid]), Hand(d["hands"][me])
            # The hidden hand's weights, on every deal that bid the target.
            r["hand"][("dp", n.len[trump], min(n.hcp + n.lp(), 40))][half] += 1
            r["hand"][("tp", n.len[trump], min(n.hcp + n.sp(trump), 40))][half] += 1
            r["joint"][(n.len[trump], n.hcp, n.sp(trump))][half] += 1
            cells = pair_cell(n, s, trump)
            if not cells:
                continue
            r["zone"][half] += 1
            tricks = d["tricks"][SEATS[dec]][SUITS.index(trump)]
            for c in cells:
                v = r["cells"][c][half]
                v[0] += 1
                v[1] += tricks >= 11
                v[2] += tricks >= 12
                v[3] += tricks >= 13

    with open(a.out, "w") as f:
        f.write("# Bid-filtered slam rows (bid-odds.md): the cells of slam-odds.txt and the hidden hand's\n"
                "# weights, counted on the deals our rules bid to a target, one row per knowledge-feature key.\n"
                "# row|key|deals=N|zone=N|targets=..|variants=..|sources=..\n"
                "# cell|key|class kc count fit shortness queen|n 11+ 12+ 13|even half|odd half\n"
                "# hand|key|role(dp/tp) trump-length count|n|even|odd    joint|key|trump-length HCP shortness-points|n|even|odd\n"
                "# Aggregates of Richard Pavlicek's 10,485,760 random solved deals (c) 2007, rpbridge.net; "
                "noncommercial use, deals not republished.\n")
        f.write(f"# built with: card {a.card}, target {a.target}, sources {' '.join(a.sources)}"
                f"{f', limit {a.limit} per source' if a.limit else ''}\n")
        for key in sorted(rows):
            r = rows[key]
            f.write(f"row|{key}|deals={sum(r['deals'])}|zone={sum(r['zone'])}|targets={a.target}"
                    f"|variants={','.join(sorted(r['variants']))}\n")
            for c, (e, o) in sorted(r["cells"].items()):
                tot = [x + y for x, y in zip(e, o)]
                f.write(f"cell|{key}|{' '.join(map(str, c))}|{' '.join(map(str, tot))}"
                        f"|{' '.join(map(str, e))}|{' '.join(map(str, o))}\n")
            for kind in ("hand", "joint"):
                for c, (e, o) in sorted(r[kind].items()):
                    f.write(f"{kind}|{key}|{' '.join(map(str, c))}|{e + o}|{e}|{o}\n")
    for key in sorted(rows):
        r = rows[key]
        tot = [r["cells"][c] for c in r["cells"] if c[1] == "unknown"]
        for h in (0, 1):
            n = sum(t[h][0] for t in tot)
            k12 = sum(t[h][2] for t in tot)
            k13 = sum(t[h][3] for t in tot)
            print(f"{key} [{','.join(sorted(r['variants']))}] half {h}: deals {r['deals'][h]}, zone {n}, "
                  f"12+ {100 * k12 / max(n, 1):.1f}%, 13 {100 * k13 / max(n, 1):.1f}%", file=sys.stderr)


if __name__ == "__main__":
    main()
