#!/usr/bin/env python3
"""Check the stock convention cards in cards/ with an engine.

    python3 scripts/check_cards.py --rbb PATH/TO/rbb [--rules .]

The cards are published in the snapshot (`stock_cards`, scripts/build_snapshot.py)
and read by the engine ahead of its own copies, so a bad card reaches every
host that loads the snapshot. For each card:

- every `cards/json/X.json` has a `cards/bbsa/X.bbsa`, and every card has
  a .bbsa (that is what lists it);
- every .bbsa parses (`rbb card import-bbsa`), reading its keys with the
  pack's own vocabulary and BBA map;
- every JSON card loads and names only fields the pack defines
  (`rbb card check --rules`: an unknown or invalid field fails);
- a JSON card whose .bbsa is made from it (`rbb card export-bbsa`, as
  cards/README.md says) agrees with it: the export is the file, byte for
  byte. The BBA copies in COPIES are the exception: their .bbsa is BBA's own
  file, and the JSON says more.

Exit status 0 when every card passes. Standard library only.
"""
import argparse
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent.parent

# Cards whose .bbsa is a copy of BBA's file (Practice-Bidding-Scenarios or
# the Brill / BEN presets), not an export of the JSON beside it.
COPIES = {"21GF-GIB", "BEN-GIB-BBO", "Brill", "Brill-GIB-BBO"}


def run(rbb, *args):
    return subprocess.run([str(rbb), *map(str, args)], capture_output=True, text=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--rbb", type=pathlib.Path, required=True)
    ap.add_argument("--rules", type=pathlib.Path, default=HERE)
    ap.add_argument("--root", type=pathlib.Path, default=HERE)
    args = ap.parse_args()
    bbsa = {f.stem: f for f in sorted((args.root / "cards" / "bbsa").glob("*.bbsa"))}
    jsons = {f.stem: f for f in sorted((args.root / "cards" / "json").glob("*.json"))}
    problems = []
    for name in jsons.keys() - bbsa.keys():
        problems.append(f"cards/json/{name}.json: no cards/bbsa/{name}.bbsa")
    for name, f in bbsa.items():
        r = run(args.rbb, "card", "import-bbsa", f, "--rules", args.rules)
        if r.returncode:
            problems.append(f"{f.relative_to(args.root)}: {(r.stderr or r.stdout).strip()}")
    for name, f in jsons.items():
        r = run(args.rbb, "card", "check", f, "--rules", args.rules)
        if r.returncode:
            problems.append(f"{f.relative_to(args.root)}: {(r.stdout + r.stderr).strip()}")
            continue
        if name in COPIES or name not in bbsa:
            continue
        with tempfile.TemporaryDirectory() as d:
            out = pathlib.Path(d) / "x.bbsa"
            r = run(args.rbb, "card", "export-bbsa", f, "-o", out, "--rules", args.rules)
            if r.returncode:
                problems.append(f"{f.relative_to(args.root)}: export-bbsa: {r.stderr.strip()}")
            elif out.read_bytes() != bbsa[name].read_bytes():
                problems.append(f"cards/bbsa/{name}.bbsa is not the export of cards/json/{name}.json "
                                f"(rbb card export-bbsa; or add {name} to COPIES if it is BBA's own file)")
    for p in problems:
        print("error:", p)
    print(f"{len(bbsa)} .bbsa cards, {len(jsons)} JSON cards: "
          + ("ok" if not problems else f"{len(problems)} problem(s)"))
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
