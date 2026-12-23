#!/usr/bin/env python3
"""Reachable ask-answer paths of the Precision modules and the KK relay with
no convention rule to answer (2026-12-22, the KK-vs-2/1 match: the holes in
those modules fell to generic rules and to precision-1c-gf's fallback).

    python3 scripts/ask_paths.py --rbb PATH/TO/rbb [--card Standard-Modern-Precision-KK]
        [--card Standard-Modern-Precision] [--max-positions 20000] [--depth 8]
        [--out report.md] [--json gaps.json] [--check]

The walk asks the engine, not the .bid files: from the opening, every call a
rule of the watched modules (conventions/bidding_conventions/precision_1c,
precision_2d, kk_relay) can make for our side is followed, the opponents
passing throughout (`rbb bid rules --batch`, one engine per card). A
position the walk reaches is a **gap** when our side is forced to call
there (a force the engine knows: a forcing call, a game force, an ask) and
no rule of a convention module (`conventions/...`) other than the
fallback `precision-1c-gf` can make a call: the answer falls to the system
or judgement rules (`rules/...`), to the fallback, or to nothing ("no rule").

It starts as a report (the default exit status is 0): some gaps are fine
(a generic game rule after a convention's natural game force). `--check`
exits 1 when there are gaps with no rule at all. Run it from the pack
checkout; it takes a minute or two, so go through cpu-gate.
"""
import argparse
import collections
import json
import pathlib
import subprocess
import sys

WATCH = (
    "conventions/bidding_conventions/precision_1c/",
    "conventions/bidding_conventions/precision_2d/",
    "conventions/bidding_conventions/kk_relay/",
)
FALLBACK = {"precision-1c-gf"}
SEATS = "NESW"


def rel(path):
    p = path.replace("\\", "/")
    i = p.find("conventions/")
    j = p.find("rules/")
    if i >= 0 and (j < 0 or i < j):
        return p[i:]
    if j >= 0:
        return p[j:]
    return p


def watched(cand):
    return rel(cand["rule"]["file"]).startswith(WATCH)


def owning(cand):
    return rel(cand["rule"]["file"]).startswith("conventions/") and cand["rule"]["module"] not in FALLBACK


def call_text(c):
    return c.replace("NT", "N") if c.endswith("NT") else c


class Engine:
    def __init__(self, rbb, rules, card):
        self.p = subprocess.Popen(
            [rbb, "bid", "rules", "--batch", "--json", "--rules", rules],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True, bufsize=1)
        self.card = card

    def ask(self, auction):
        req = {"auction": auction, "dealer": "N", "vul": "None", "card": self.card, "id": auction}
        self.p.stdin.write(json.dumps(req) + "\n")
        self.p.stdin.flush()
        line = self.p.stdout.readline()
        if not line:
            raise SystemExit("rbb bid rules --batch stopped")
        return json.loads(line)

    def close(self):
        self.p.stdin.close()
        self.p.wait()


def walk(eng, max_positions, depth):
    """Breadth first from the opening; returns {auction: (listing, via)}."""
    seen = {}
    queue = collections.deque([("", None, 0)])
    while queue and len(seen) < max_positions:
        auction, via, d = queue.popleft()
        if auction in seen:
            continue
        ans = eng.ask(auction)
        seen[auction] = (ans, via)
        if d >= depth:
            continue
        nexts = {}
        for c in ans.get("candidates", []):
            if not watched(c):
                continue
            call = call_text(c["call"])
            if call in ("Pass", "P", "X", "XX"):
                continue
            nexts.setdefault(call, c)
        for call, c in nexts.items():
            nxt = (auction + " " if auction else "") + call + " P"
            queue.append((nxt, {"call": call, "module": c["rule"]["module"],
                                "line": c["rule"]["line"], "explanation": c["explanation"]}, d + 1))
    return seen


def gaps(seen):
    out = []
    for auction, (ans, via) in seen.items():
        if via is None or not ans.get("forced"):
            continue
        cands = ans.get("candidates", [])
        if any(owning(c) for c in cands):
            continue
        top = cands[0] if cands else None
        kind = "no rule" if not top else ("fallback" if top["rule"]["module"] in FALLBACK else "generic")
        out.append({
            "auction": auction, "kind": kind, "via": via,
            "top": None if not top else {"call": top["call"], "module": top["rule"]["module"],
                                          "file": rel(top["rule"]["file"]), "line": top["rule"]["line"],
                                          "explanation": top["explanation"]},
        })
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rbb", required=True)
    ap.add_argument("--rules", default=".")
    ap.add_argument("--card", action="append")
    ap.add_argument("--max-positions", type=int, default=20000)
    ap.add_argument("--depth", type=int, default=8)
    ap.add_argument("--out")
    ap.add_argument("--json")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    cards = a.card or ["Standard-Modern-Precision-KK", "Standard-Modern-Precision"]
    lines, allg = [], {}
    lines.append("# Ask-answer paths with no convention rule\n")
    lines.append(f"Walk from the opening through the calls of {', '.join(w.split('/')[-2] for w in WATCH)}, "
                 f"opponents passing, depth {a.depth}. A gap: our side forced to call and no convention rule "
                 f"(other than the fallback precision-1c-gf) can make a call.\n")
    bad = 0
    for card in cards:
        eng = Engine(a.rbb, a.rules, card)
        try:
            seen = walk(eng, a.max_positions, a.depth)
        finally:
            eng.close()
        g = gaps(seen)
        allg[card] = g
        kinds = collections.Counter(x["kind"] for x in g)
        bad += kinds["no rule"]
        lines.append(f"## {card}: {len(seen)} positions, {len(g)} gaps "
                     f"({kinds['no rule']} no rule, {kinds['fallback']} fallback, {kinds['generic']} generic)\n")
        by = collections.defaultdict(list)
        for x in g:
            v = x["via"]
            by[(v["module"], v["line"], v["explanation"])].append(x)
        lines.append("| asked by (module:line) | gaps | kinds | examples (auction -> top candidate) |")
        lines.append("|---|---|---|---|")
        for (m, ln, ex), xs in sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0])):
            k = collections.Counter(x["kind"] for x in xs)
            ks = ", ".join(f"{n} {kk}" for kk, n in k.most_common())
            eg = "; ".join(
                f"`{x['auction']}` -> " + (f"{x['top']['call']} {x['top']['module']}:{x['top']['line']}" if x["top"] else "no rule")
                for x in xs[:3])
            lines.append(f"| {m}:{ln} \"{ex}\" | {len(xs)} | {ks} | {eg} |")
        lines.append("")
    text = "\n".join(lines) + "\n"
    if a.out:
        pathlib.Path(a.out).write_text(text)
    else:
        sys.stdout.write(text)
    if a.json:
        pathlib.Path(a.json).write_text(json.dumps(allg, indent=1))
    if a.check and bad:
        print(f"{bad} forced positions with no rule at all", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
