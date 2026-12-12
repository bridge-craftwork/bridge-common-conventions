#!/usr/bin/env python3
"""The Precision tripwire: the 2/1 cards bid identically on `precision` and on
its base (bottom-review), one binary, the same deals.

    python3 scripts/precision_tripwire.py --rbb PATH/TO/rbb [--base origin/bottom-review]
        [--per-scenario 20] [--cards 21GF-DEFAULT 21GF-GIB Brill] [--gate "PATH/cpu-gate.sh -c 4"]

Deals: the first --per-scenario boards of every Practice-Bidding-Scenarios
`bba/*.pbn` (de-duplicated by deal and board number), written once to
.rbb-cache/precision-tripwire/deals.pbn. Each card plays both sides.
Each run is `rbb bid-pbn --json` with `--rules <this checkout>`: the base run
adds `--rules-at <base>`. Exit status 0 when no call changed (0 changed
calls), 1 otherwise; the changes are listed (card, board, the two auctions).
Run it from the pack checkout. Heavy: go through cpu-gate (--gate).
"""
import argparse, json, pathlib, re, shlex, subprocess, sys


def deals(pbs, per, out):
    if out.exists():
        return
    out.parent.mkdir(parents=True, exist_ok=True)
    seen, chunks = set(), []
    for f in sorted((pbs / "bba").glob("*.pbn")):
        text = f.read_text(errors="replace")
        boards = re.split(r"(?m)^(?=\[Event )", text)
        n = 0
        for b in boards:
            m = re.search(r'\[Deal "([^"]+)"\]', b)
            if not m or m.group(1) in seen:
                continue
            seen.add(m.group(1))
            # keep only the deal's own tags: dealer, vul, deal, scoring
            keep = [l for l in b.splitlines() if re.match(r'\[(Event|Board|Dealer|Vulnerable|Deal|Scoring)\b', l)]
            chunks.append("\n".join(keep))
            n += 1
            if n >= per:
                break
    out.write_text("\n\n".join(chunks) + "\n")


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"failed: {' '.join(cmd)}\n{r.stderr[-2000:]}")
    return r.stdout


def auctions(out):
    res = {}
    for line in out.splitlines():
        if not line.startswith("{"):
            continue
        j = json.loads(line)
        a = j.get("auction")
        if isinstance(a, list):
            a = " ".join(c["call"] if isinstance(c, dict) else str(c) for c in a)
        res[(j.get("board"), j.get("deal"))] = a
    return res


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rbb", required=True)
    ap.add_argument("--base", default="origin/bottom-review")
    ap.add_argument("--pbs", default="../../Practice-Bidding-Scenarios")
    ap.add_argument("--per-scenario", type=int, default=20)
    ap.add_argument("--cards", nargs="+", default=["21GF-DEFAULT", "21GF-GIB", "Brill"])
    ap.add_argument("--gate", default="")
    ap.add_argument("--deals", help="a PBN file of deals to bid instead of the PBS scenarios (e.g. 100k random deals: `rbb deal run random.dlr --seed 1 -o FILE`, a script with `produce 100000` and no condition)")
    a = ap.parse_args()
    pack = pathlib.Path.cwd()
    pbn = pack / ".rbb-cache" / "precision-tripwire" / "deals.pbn"
    if a.deals:
        pbn = pathlib.Path(a.deals).resolve()
    else:
        deals(pathlib.Path(a.pbs), a.per_scenario, pbn)
    gate = shlex.split(a.gate)
    changed = 0
    for card in a.cards:
        base = [*gate, a.rbb, "bid-pbn", "-i", str(pbn), "-o", "-", "--ns-card", card, "--json", "--rules", str(pack)]
        old = auctions(run(base + ["--rules-at", a.base]))
        new = auctions(run(base))
        diff = [(k, old.get(k), new.get(k)) for k in sorted(set(old) | set(new), key=str) if old.get(k) != new.get(k)]
        print(f"{card}: {len(new)} boards, {len(diff)} changed")
        for k, o, n in diff[:20]:
            print(f"  board {k[0]}: {o}  ->  {n}")
        changed += len(diff)
    print("TRIPWIRE:", "clean (0 changed calls)" if not changed else f"{changed} boards changed")
    sys.exit(1 if changed else 0)


main()
