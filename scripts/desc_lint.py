#!/usr/bin/env python3
"""Lint rule descriptions: the prefix before the first ": " is a convention name.

    python3 scripts/desc_lint.py [PACK_DIR]          # report; exit 1 on a problem
    python3 scripts/desc_lint.py [PACK_DIR] --fix    # reword failing descriptions

The engine reads a description's prefix before its first ": " as the
convention name in a robot's explanation (rbb docs/drafts/explanation-
standard-plan.md, D6). A label there ("Game: 3NT", "To play: ...") comes out
as a fake convention name, so the prefix must be a name from a convention
definition (`name` or `names` in conventions/*/*/convention.toml) or one of
EXTRA_NAMES below. A generic label is written as plain text instead:
"Game: 3NT" becomes "game, 3NT". A description that fails has every ": " in
it turned into ", " (a text without a name carries no colon); one that starts
with a known name and a qualifier ("Suction, rotated: ...") becomes
"Suction: rotated, ...".

Descriptions are the first quoted string of a rule line (a call, then the
string). Only descriptions are touched, never a condition.
"""
import pathlib
import re
import sys
import tomllib

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from check import announced_key  # noqa: E402

# Names the definitions do not list, but that are conventions or treatments
# a player knows by that name.
EXTRA_NAMES = [
    "Takeout", "Responsive", "Power double", "Western cue", "Truscott 2NT",
    "Benjamin 2♣", "Reverse Baze", "Soloway jump shift", "Unusual 4NT",
    "Unusual 1NT", "2-under Texas", "Cooperative double (DSI)",
    "Michaels-style cuebid", "Polish",
]

# Files whose descriptions are being reworked on other branches; they are
# reported, not failed, until that work lands. Empty this list afterwards.
DEFERRED = {
    "rules/base/responses.bid",
    "rules/base/responder-rebids.bid",
    "rules/base/fourth-suit-forcing.bid",
}

# Names that would be misread as a lead word when followed by a qualifier.
NO_QUALIFIER = {"balancing", "reverse", "multi", "forcing pass"}

CALL = r"(?:[1-7]\S*|P|X|XX|cheapest\(\S+\)|jump\(\S+\)|step\(\d\))"
RULE = re.compile(r'^(\s+' + CALL + r'\s+")((?:[^"\\]|\\.)*)(".*)$')


def load_names(root):
    names = {announced_key(n) for n in EXTRA_NAMES}
    for f in sorted((root / "conventions").glob("*/*/convention.toml")):
        d = tomllib.loads(f.read_text())
        for n in [d.get("name")] + list(d.get("names", [])):
            if n:
                names.add(announced_key(n))
    return names


def descriptions(root):
    """(path, line number, whole line, match) for each rule line's description."""
    for f in sorted(root.rglob("*.bid")):
        if ".git" in f.parts:
            continue
        for i, line in enumerate(f.read_text().splitlines(), 1):
            m = RULE.match(line)
            if m:
                yield f.relative_to(root).as_posix(), i, line, m


def lead_name(prefix, names):
    """The longest known name that starts prefix and ends at a word boundary."""
    words = prefix.split(" ")
    for n in range(len(words), 0, -1):
        head = " ".join(words[:n]).rstrip(",")
        if announced_key(head) in names and head.lower() not in NO_QUALIFIER:
            return head, prefix[len(head):]
    return None, prefix


def reword(text, names):
    """The description with a label prefix turned into plain text."""
    if ": " not in text:
        return text
    prefix, rest = text.split(": ", 1)
    if announced_key(prefix) in names:
        return text
    head, tail = lead_name(prefix, names)
    if head and tail[:1] in (",", " ", "("):
        qual = tail.strip(" ,")
        if qual.startswith("(") and qual.endswith(")"):
            qual = qual[1:-1]
        tail_text = f"{qual}, {rest}" if qual else rest
        return f"{head}: " + tail_text.replace(": ", ", ")
    first = prefix[:1].lower() + prefix[1:] if not (
        prefix[:1] in "{" or prefix[1:2].isupper() or prefix[:1].isdigit()) else prefix
    return (first + ", " + rest).replace(": ", ", ")


def main(argv):
    fix = "--fix" in argv
    args = [a for a in argv if not a.startswith("--")]
    root = pathlib.Path(args[0] if args else ".").resolve()
    names = load_names(root)
    bad = deferred = 0
    edits = {}
    for path, i, line, m in descriptions(root):
        text = m.group(2)
        if ": " not in text or announced_key(text.split(": ", 1)[0]) in names:
            continue
        if path in DEFERRED:
            deferred += 1
            continue
        bad += 1
        new = reword(text, names)
        if fix:
            edits.setdefault(path, {})[i] = m.group(1) + new + m.group(3)
        else:
            print(f"{path}:{i}: error: description prefix {text.split(': ', 1)[0]!r} is not a convention name"
                  f" (write it as plain text: {new!r})")
    if fix:
        for path, lines in edits.items():
            p = root / path
            src = p.read_text().split("\n")
            for i, new in lines.items():
                src[i - 1] = new
            p.write_text("\n".join(src))
        print(f"reworded {bad} descriptions in {len(edits)} files")
        return 0
    if deferred:
        print(f"note: {deferred} descriptions in deferred files not checked ({', '.join(sorted(DEFERRED))})")
    print(f"{bad} descriptions with a label prefix")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
