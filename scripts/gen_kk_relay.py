#!/usr/bin/env python3
"""Generate the KK Relay shape rules and their tests from the coding table.

    python3 scripts/gen_kk_relay.py            # write the generated files
    python3 scripts/gen_kk_relay.py --check    # exit 1 if they are stale (CI)

Reads conventions/bidding_conventions/kk_relay/kk-coding.toml (our own
wording of the system, McCallum and Woolsey, KK Relay, 2021; see the table's
header) and writes, next to it:

  kk-relay-shape.bid   the teller's answers and the asker's relays of the
                       shape phase (every call but the end-of-line calls)
  kk-relay-eol.bid     the end-of-line calls: the shape with its controls
                       (zoom) and the super-positive calls past 3NT
  kk-relay-shape.test  one case per leaf and per relay, own hands, seeded

The files say they are generated; edit the table, not them.
"""
import itertools
import pathlib
import random
import sys
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
DIR = HERE.parent / "conventions" / "bidding_conventions" / "kk_relay"
SUITS = "SHDC"  # rank order, high to low; also the order exact lengths are written
SUIT_SYM = {"S": "♠", "H": "♥", "D": "♦", "C": "♣"}
ROOT = "1C:strong_club"
LEVEL_STRAINS = ["C", "D", "H", "S", "N"]


# ---------------------------------------------------------------- calls
def call_key(c):
    return (int(c[0]), LEVEL_STRAINS.index(c[1]))


def cheapest_after(c):
    lv, st = call_key(c)
    st += 1
    if st == 5:
        lv, st = lv + 1, 0
    return "%d%s" % (lv, LEVEL_STRAINS[st])


def sym(c):
    return c.replace("C", "♣").replace("D", "♦").replace("H", "♥").replace("S", "♠").replace("N", "NT")


# ---------------------------------------------------------------- lengths
def lens_one(ctx, generic, short):
    L = ctx["F"]
    sides = [s for s in SUITS if s != L]
    g = [int(x) for x in generic]
    out = {L: g[0]}
    if generic in ("6223", "6232", "6322", "7222"):
        for s, n in zip(sides, g[1:]):
            out[s] = n
        return out
    idx = {"high": 0, "mid": 1, "low": 2}[short]
    rest = [i for i in range(3) if i != idx]  # remaining two side suits, high first
    if generic == "5332":
        vals = {idx: 2, rest[0]: 3, rest[1]: 3}
    elif generic == "6331":
        vals = {idx: 1, rest[0]: 3, rest[1]: 3}
    elif generic == "7231":
        vals = {idx: 1, rest[0]: 2, rest[1]: 3}
    elif generic == "7321":
        vals = {idx: 1, rest[0]: 3, rest[1]: 2}
    elif generic == "7330":
        vals = {idx: 0, rest[0]: 3, rest[1]: 3}
    else:
        raise ValueError(generic)
    for i, s in enumerate(sides):
        out[s] = vals[i]
    return out


def lens_short2(ctx, generic, short):
    F, G, rev = ctx["F"], ctx["G"], ctx["rev"]
    sides = [s for s in SUITS if s not in (F, G)]
    if generic == "5422":
        # the book's equal-short answer shows 5-4-2-2 or 7-4-1-1: two patterns
        return [lens_short2_pat(F, G, rev, sides, 5, (2, 2)), lens_short2_pat(F, G, rev, sides, 7, (1, 1))]
    g = {"5431": (5, 1, 3), "6421": (6, 1, 2), "6430": (6, 0, 3), "7420": (7, 0, 2)}[generic]
    x, a, b = g
    pair = (a, b) if short == "high" else (b, a)
    return lens_short2_pat(F, G, rev, sides, x, pair)


def lens_short2_pat(F, G, rev, sides, x, pair):
    out = {sides[0]: pair[0], sides[1]: pair[1]}
    if rev:
        out[F], out[G] = 4, x
    else:
        out[F], out[G] = x, 4
    return out


def lens_long2(ctx, generic, short):
    F, G = ctx["F"], ctx["G"]
    hi, lo = sorted((F, G), key=SUITS.index)
    sides = [s for s in SUITS if s not in (F, G)]
    if generic in ("5611", "6511"):
        out = {hi: int(generic[0]), lo: int(generic[1])}
        out[sides[0]] = out[sides[1]] = 1
        return out
    g = {"5521": (5, 5, 1, 2), "5530": (5, 5, 0, 3), "5620": (5, 6, 0, 2), "6520": (6, 5, 0, 2)}[generic]
    a, b, s, o = g
    pair = (s, o) if short == "high" else (o, s)
    out = {hi: a, lo: b, sides[0]: pair[0], sides[1]: pair[1]}
    return out


def lens_three(ctx, generic, short):
    kind = ctx["short_kind"]
    cand = ["D", "C"] if kind == "minor" else ["S", "H"]  # the possible short suits, high first
    shortsuit = cand[0] if short == "high" else cand[1]
    longs = [s for s in SUITS if s != shortsuit]
    if kind == "minor":
        pass
    else:
        pass
    if generic in ("4441", "4441h"):
        out = {s: 4 for s in longs}
        out[shortsuit] = 1
        out["_hon"] = (generic == "4441h")  # the singleton is an ace, king or queen
        return out
    g = {"4450": (4, 4, 5), "4540": (4, 5, 4), "5440": (5, 4, 4)}[generic]
    out = dict(zip(longs, g))
    out[shortsuit] = 0
    return out


def lens_balanced(spec):
    if spec["balanced"] == "4333":
        out = {s: 3 for s in SUITS}
        out[spec["four"]] = 4
        return out
    dbl = spec["dbl"]
    kind = spec["balanced"]
    out = {s: 3 for s in SUITS}
    out[dbl] = 2
    if kind == "colour":  # four-card suits of one colour: the pair is S+C or H+D
        pairs = [("S", "C"), ("H", "D")]
    elif kind == "rank":  # S+H or D+C
        pairs = [("S", "H"), ("D", "C")]
    else:  # one shape: S+D or H+C
        pairs = [("S", "D"), ("H", "C")]
    pair = [p for p in pairs if dbl not in p and set(p) | {dbl} and True]
    # the doubleton is not in the pair; exactly one pair avoids it
    pair = [p for p in pairs if dbl not in p]
    assert len(pair) == 1, (spec, pairs)
    for s in pair[0]:
        out[s] = 4
    return out


def as_list(x):
    return x if isinstance(x, list) else [x]


def pattern_lengths(ctx, leafspec):
    """List of {suit: n} dicts for one leaf (usually one; 5-4-2-2/7-4-1-1 two)."""
    if "balanced" in leafspec:
        return [lens_balanced(leafspec)]
    t = ctx["type"]
    g = leafspec["generic"]
    sh = leafspec.get("short")
    fn = {"one": lens_one, "short2": lens_short2, "long2": lens_long2, "three": lens_three}[t]
    return as_list(fn(ctx, g, sh))


def cond(l):
    c = ",".join("%s=%d" % (s, l[s]) for s in SUITS)
    if "_hon" in l:
        x = [s for s in SUITS if l[s] == 1][0]
        if l["_hon"]:
            c += ",(has(A,%s) | has(K,%s) | has(Q,%s))" % (x, x, x)
        else:
            c += ",!has(A,%s),!has(K,%s),!has(Q,%s)" % (x, x, x)
    return c


def cond_union(patterns):
    seen, uniq = set(), []
    for p in patterns:
        k = cond(p)
        if k not in seen:
            seen.add(k)
            uniq.append(p)
    if len(uniq) == 1:
        return cond(uniq[0])
    return " | ".join("(%s)" % cond(p) for p in uniq)


def compact_union(patterns):
    """Same union, but common leading lengths factored: S=5,(H=1,D=3,C=4 | ...)."""
    return cond_union(patterns)


# ---------------------------------------------------------------- walking the table
class Gen:
    def __init__(self, table):
        self.t = table
        self.shape_rules = []   # (context string, [rule text blocks])
        self.eol_rules = []
        self.tests = []         # dicts: auction calls, leaf info
        self.leaf_count = 0
        self.relay_count = 0
        self.node7411 = []      # the equal-short leaves, 5-4-2-2 or 7-4-1-1

    # -- leaves under a node (for the teller's `shows` of an interior answer)
    def leaves(self, node_id, ctx):
        node = self.t["node"][node_id]
        for ans in node["answer"]:
            c2 = dict(ctx, **ans.get("ctx", {}))
            if "leaf" in ans:
                for p in pattern_lengths(c2, ans["leaf"]):
                    yield p
            elif "pattern_node" in ans:
                pn = self.t["pattern_node"][ans["pattern_node"]]
                for gen in pn["generics"]:
                    for p in pattern_lengths(c2, {"generic": gen["generic"], "short": ans["short"]}):
                        yield p
            elif "go" in ans:
                yield from self.leaves(ans["go"], c2)
            elif "merge" in ans:
                yield from self.leaves(ans["merge"], c2)

    # -- expansion
    def expand(self, node_id, prefix, ctx, extra_when=None, extra_shows=None, last=None):
        """prefix: our calls so far ending with the asker's relay (or empty for the
        first response); the teller answers from node_id now."""
        node = self.t["node"][node_id]
        for ans in node["answer"]:
            c2 = dict(ctx, **ans.get("ctx", {}))
            call = ans["call"]
            if last is not None:
                assert call_key(call) > call_key(last), (node_id, call, last)
            if "merge" in ans:
                self.expand(ans["merge"], prefix, c2, extra_when, extra_shows, last)
                continue
            if "go" in ans:
                pats = list(self.leaves(ans["go"], c2))
                self.teller(prefix, call, ans["means"], cond_union(pats), extra_shows, False, c2, None)
                assert ans["relay"] == cheapest_after(call), (node_id, call, ans["relay"])
                p2 = prefix + [call]
                self.relay(p2, ans["relay"])
                self.expand(ans["go"], p2 + [ans["relay"]], c2, extra_when, extra_shows, ans["relay"])
                continue
            if "leaf" in ans:
                spec = ans["leaf"]
                pats = pattern_lengths(c2, spec)
                eol = spec.get("eol")
                self.leaf(prefix, call, ans["means"], pats, c2, eol, extra_shows, spec, None)
                continue
            if "pattern_node" in ans:
                pn = self.t["pattern_node"][ans["pattern_node"]]
                for gen in pn["generics"]:
                    pats = pattern_lengths(c2, {"generic": gen["generic"], "short": ans["short"]})
                    gc = gen["call"]
                    assert last is None or call_key(gc) > call_key(last), (node_id, gc, last)
                    means = "%s shortness, %s" % (ans["short"] if ans["short"] != "mid" else "middle", gen["generic"])
                    spec = {"generic": gen["generic"], "short": ans["short"]}
                    is_eol = (gc == pn["eol"])
                    # the node's step just below its end of the line, when the end is 4C,
                    # is the 3NT call whose super-positive version goes beyond 4C
                    self.leaf(prefix, gc, means, pats, c2, pn["eol"] if is_eol else None, extra_shows, spec,
                              pn["eol"])
                break

    def relay(self, prefix, relay_call):
        self.relay_count += 1
        self.shape_rules.append(("relay", prefix, relay_call))
        self.tests.append(("relay", list(prefix), relay_call))

    def teller(self, prefix, call, means, shows, extra_shows, leaf, ctx, eol):
        self.shape_rules.append(("go", prefix, call, means, shows, extra_shows))

    def leaf(self, prefix, call, means, pats, ctx, eol, extra_shows, spec, node_eol):
        self.leaf_count += 1
        if spec.get("generic") == "5422":
            self.node7411.append(dict(prefix=prefix, call=call, pats=pats))
        unions = cond_union(pats)
        entry = dict(prefix=prefix, call=call, means=means, pats=pats, shows=unions, eol=eol,
                     node_eol=node_eol, ctx=dict(ctx), extra=extra_shows, spec=spec)
        if eol or (node_eol == "4C" and call == "3N"):
            self.eol_rules.append(entry)
        else:
            self.shape_rules.append(("leaf", entry))
        self.tests.append(("leaf", entry))


def load():
    return tomllib.loads((DIR / "kk-coding.toml").read_text())


def build(table):
    g = Gen(table)
    for F in "SHCD":
        f = table["first"][F]
        assert f["relay"] == cheapest_after(f["call"])
        g.relay([f["call"]], f["relay"])
        g.expand(f["node"], [f["call"], f["relay"]], {"F": F, "type": None}, last=f["relay"])
    # balanced: 9-11 (and 15+ with four controls) bid 2D and are relayed 2H;
    # 12-14 (and 15+ with fewer controls) answer the same node at once
    b = table["first"]["B"]
    g.relay([b["call"]], b["relay"])
    g.expand("balanced", [b["call"], b["relay"]], {"F": "B", "type": "balanced"}, last=b["relay"])
    g.expand("balanced", [], {"F": "B", "type": "balanced"}, extra_shows="bal_direct", last=None)
    return g


# ---------------------------------------------------------------- .bid output
def after(prefix):
    """A context: the opponents' calls are any call (`(*)`) and `kk_quiet` (kk-relay-asker.bid)
    lets the relay go on through a double, and through their 1D overcall of the 1C opening,
    while a bid of theirs ends it."""
    parts = [ROOT, "(*)"]
    for c in prefix:
        parts += [c, "(*)"]
    return "after " + " ".join(parts) + " when kk_quiet"


HEADER = """# Syntax: docs/LANGUAGE.md. Check with `rbb bid check`.
#
# GENERATED by scripts/gen_kk_relay.py from kk-coding.toml: edit the table,
# not this file (CI regenerates it and fails on a difference).
#
# {what}
# KK Relay, McCallum and Woolsey (Bridge Winners Press, 2021); chapter and
# page in kk-coding.toml and kk-relay.notes.md. Descriptions are our own words.

module {name} "KK Relay: {title}"
  kind   convention
  convention  bidding_conventions/kk_relay
  skill  bidding_conventions/kk_relay
  needs  precision-1c-opening
{params}
"""


def sym_means(m):
    return m


def render(g):
    shape = [HEADER.format(
        what="The shape phase: the asker relays with the cheapest call, the teller answers\n# by type, shortness and exact pattern. End-of-line calls are in kk-relay-eol.bid.",
        name="kk-relay-shape", title="shape phase", params="")]
    ctx_blocks = {}

    def add(prefix, text):
        ctx_blocks.setdefault(tuple(prefix), []).append(text)

    for item in g.shape_rules:
        kind = item[0]
        if kind == "relay":
            _, prefix, rc = item
            # Above the control ask (6): a passed hand's range may leave one shape before the tree is done,
            # and the step is still the shape's, whose answer the teller gives.
            # The first relay makes the asker the captain; the asker's rules read a running relay by it.
            add(prefix, '  %s  "KK Relay: relay, asks for the next step of the shape"  alert\n      artificial\n      sets captain=me\n      priority 7\n' % rc)
        elif kind == "go":
            _, prefix, call, means, shows, extra = item
            add(prefix, teller_text(call, means, shows, extra, artificial=True))
        else:
            e = item[1]
            add(e["prefix"], teller_text(e["call"], e["means"], e["shows"], e["extra"], artificial=True,
                                         exact=True, call_is_3n=(e["call"] == "3N")))
    for k in ctx_blocks_order(ctx_blocks):
        shape.append(after(list(k)) + "\n" + "".join(ctx_blocks[k]) + "\n")
    # end of line
    eol = [HEADER.format(
        what="The end of the line: the exact pattern with its controls (the zoom) and, with\n# `super_positive`, the calls past 3NT. Balanced 15+ always goes past a\n# passable 3NT with its control count.",
        name="kk-relay-eol", title="end of the line",
        params="  param  sp = bidding_conventions/kk_relay:super_positive default false\n")]
    eb = {}
    for e in g.eol_rules:
        eb.setdefault(tuple(e["prefix"]), []).extend(eol_texts(e))
    for k in ctx_blocks_order(eb):
        eol.append(after(list(k)) + "\n" + "".join(eb[k]) + "\n")
    return "".join(shape), "".join(eol)


def ctx_blocks_order(d):
    return sorted(d, key=lambda k: (len(k), [call_key(c) for c in k]))


# The KK control count: ace 2, king 1, a king alone in its suit not counted
# (p. 189); the engine's `relay.controls`, not its `controls`.
CTL = "relay.controls"
BAL_DIRECT = "(hcp=12..14 | (hcp>=15, %s<=3))" % CTL
BAL_NINE = "(hcp=9..11 | (hcp>=15, %s>=4))" % CTL


def teller_text(call, means, shows, extra, artificial=True, exact=False, call_is_3n=False, when=None):
    desc = "KK Relay: %s" % means
    lines = ['  %s  "%s"  alert\n' % (call, desc)]
    sh = shows if "|" not in shows else shows
    if extra == "bal_direct":
        sh = "%s, %s" % (BAL_DIRECT, "(%s)" % shows if "|" in shows and not shows.startswith("(") else shows)
    lines.append("      shows %s\n" % sh)
    if when:
        lines.append("      when  %s\n" % when)
    if artificial and not call_is_3n:
        lines.append("      artificial\n")
    lines.append("      priority 6\n")
    return "".join(lines)


def ladder(node_eol, call, eol_leaf):
    """Controls ladder for the super-positive: [(call, condition on controls)]."""
    if eol_leaf and node_eol in ("3S",):
        return [("4C", CTL + "=4"), ("4D", CTL + "=5"), ("4H", CTL + "=6"), ("4S", CTL + ">=7")]
    if eol_leaf and node_eol == "3N":
        return [("4C", CTL + "=4"), ("4D", CTL + "=5"), ("4H", CTL + "=6"), ("4S", CTL + ">=7")]
    # the 3NT call of a node whose end is 4C
    return [("4D", CTL + "=4"), ("4H", CTL + "=5"), ("4S", CTL + ">=6")]


def eol_texts(e):
    """The rules of one end-of-line leaf: the shape call, its zoom, the super-positive calls."""
    call, means, pats = e["call"], e["means"], e["pats"]
    balanced = "balanced" in e["spec"]
    out = []
    sh = e["shows"]
    shp = "(%s)" % sh if "|" in sh and not sh.startswith("(") else sh
    if e["extra"] == "bal_direct":
        shp = "%s, %s" % (BAL_DIRECT, shp)
    elif balanced:
        shp = "%s, %s" % (BAL_NINE, shp)
    node_eol = e["node_eol"]
    is_eol_leaf = e["eol"] is not None
    sp_bal = SUPER_BAL
    sp_unbal = "sp, (%s)" % SUPER_UNBAL
    spc = sp_bal if balanced else sp_unbal
    nospc = ("!(%s)" % sp_bal) if balanced else "!(%s)" % sp_unbal
    direct = e["extra"] == "bal_direct"
    if direct:
        nospc = "hcp>=9"  # a direct 12-14 answer is never past 3NT: no super-positive branch
    base = "KK Relay: %s" % means

    def rule(c, desc, conds, artificial=True, extra_when=None):
        s = '  %s  "%s"  alert\n      shows %s\n' % (c, desc, conds)
        if extra_when:
            s += "      when  %s\n" % extra_when
        if artificial:
            s += "      artificial\n"
        s += "      priority 6\n"
        return s

    if is_eol_leaf and e["eol"] == "4C":
        out.append(rule("4C", base + ", the end of the line", shp, artificial=True))
        return out
    if is_eol_leaf and e["eol"] == "3S":
        out.append(rule("3S", base + ", 0-2 controls", shp + ", %s<=2" % CTL))
        out.append(rule("3N", base + ", 3 or more controls", shp + ", %s>=3, " % CTL + nospc, artificial=False))
        lad = ladder("3S", call, True)
    elif is_eol_leaf and e["eol"] == "3N":
        out.append(rule("3N", base + ", not a super-positive", shp + ", " + nospc, artificial=False))
        lad = ladder("3N", call, True)
    else:  # the 3NT call of a node that ends at 4C
        out.append(rule("3N", base + ", not a super-positive", shp + ", " + nospc, artificial=False))
        lad = ladder("4C", call, False)
    for c, cc in ([] if direct else lad):
        out.append(rule(c, "%s, %s with %s controls" % (base, "super-positive" if not balanced else "15 or more HCP",
                                                       cc.replace(CTL + "=", "").replace(CTL + ">=", "").replace(">=", "") + ("+" if ">=" in cc else "")),
                        shp + ", " + spc + ", " + cc))
    return out


RANKS = "AKQJT98765432"
POINTS = {"A": 4, "K": 3, "Q": 2, "J": 1}


def make_hand(lens, rng, hcp=(9, 12), controls=(0, 13), tries=400000):
    """A hand of exactly these suit lengths with the HCP and control ranges, seeded."""
    for _ in range(tries):
        suits = []
        for s in SUITS:
            suits.append(sorted(rng.sample(RANKS, lens[s]), key=RANKS.index))
        if "_hon" in lens:
            single = [su for su in suits if len(su) == 1][0][0]
            if (single in "AKQ") != lens["_hon"]:
                continue
        h = sum(POINTS.get(r, 0) for su in suits for r in su)
        # KK controls: a king alone in its suit does not count (relay.controls)
        c = sum({"A": 2, "K": 1}.get(r, 0) for su in suits if len(su) != 1 or su[0] != "K" for r in su)
        if hcp[0] <= h <= hcp[1] and controls[0] <= c <= controls[1]:
            return ".".join("".join(su) or "-" for su in suits), h, c
    raise RuntimeError("no hand for %s %s %s" % (lens, hcp, controls))


OPENER = "AKQ63.AK4.KQ2.A7"
TEST_CARD = ("card    21GF-DEFAULT bidding_conventions/precision_1c=true bidding_conventions/kk_relay=true "
             "general.forcing_opening_1c=true general.forcing_opening_2c=false "
             "notrump.one_nt.range_min=14 notrump.one_nt.range_max=16")


def auction_text(prefix):
    return "1C P" + "".join(" %s P" % c for c in prefix)


def test_cases(g):
    """(card section, line) lists: default card, and the super-positive card."""
    rng = random.Random(20261216)
    base, sp = [], []
    for t in g.tests:
        if t[0] == "relay":
            _, prefix, rc = t
            base.append("N %s | %s | %s | the asker relays with the cheapest call" % (OPENER, auction_text(prefix), rc))
            continue
        e = t[1]
        pats = e["pats"]
        pat = pats[0]
        balanced = "balanced" in e["spec"]
        direct = e["extra"] == "bal_direct"
        hr = (12, 14) if direct else (9, 11) if balanced else (9, 12)
        au = auction_text(e["prefix"])
        what = e["means"]
        node_eol = e["node_eol"]
        if e["eol"] is None and not (node_eol == "4C" and e["call"] == "3N"):
            h, hc, c = make_hand(pat, rng, hr)
            base.append("S %s | %s | %s | %s" % (h, au, e["call"], what))
            continue
        # end-of-line leaves: the shape with its controls
        lad = None
        if e["eol"] == "4C":
            h, hc, c = make_hand(pat, rng, hr)
            base.append("S %s | %s | 4C | %s, the end of the line" % (h, au, what))
            continue
        if e["eol"] == "3S":
            h, hc, c = make_hand(pat, rng, hr, (0, 2))
            base.append("S %s | %s | 3S | %s, up to two controls" % (h, au, what))
            h, hc, c = make_hand(pat, rng, hr, (3, 3))
            base.append("S %s | %s | 3N | %s, three controls" % (h, au, what))
            ladder_calls = [("4C", 4), ("4D", 5), ("4H", 6)]
        elif e["eol"] == "3N":
            h, hc, c = make_hand(pat, rng, hr, (0, 3) if not balanced else (0, 13))
            base.append("S %s | %s | 3N | %s, not super-positive" % (h, au, what))
            ladder_calls = [("4C", 4), ("4D", 5), ("4H", 6)]
        else:  # 3N of a node ending at 4C
            h, hc, c = make_hand(pat, rng, hr, (0, 3))
            base.append("S %s | %s | 3N | %s, not super-positive" % (h, au, what))
            ladder_calls = [("4D", 4), ("4H", 5), ("4S", 6)]
        if balanced and direct:
            pass
        elif balanced:
            hrs = (15, 18)
            for call, n in ladder_calls[:3]:
                h, hc, c = make_hand(pat, rng, hrs, (n, n))
                (base if True else sp).append("S %s | %s | %s | %s, 15 or more HCP with %d controls" % (h, au, call, what, n))
        else:
            for call, n in ladder_calls[:3]:
                hrs = (13, 17) if n == 4 else (9, 17)
                h, hc, c = make_hand(pat, rng, hrs, (n, n))
                sp.append("S %s | %s | %s | %s, super-positive with %d controls" % (h, au, call, what, n))
            # four controls under 13 HCP is not super-positive
            h, hc, c = make_hand(pat, rng, (9, 12), (4, 4))
            sp.append("S %s | %s | %s | %s, four controls under 13 HCP is not super-positive" % (
                h, au, "3N", what))
    return base, sp


def test_text(g):
    base, sp = test_cases(g)
    head = ("# GENERATED by scripts/gen_kk_relay.py from kk-coding.toml: edit the table, not this file.\n"
            "# Own hands, dealt for the purpose (seeded). One case a leaf of the shape tree and one a\n"
            "# relay; the end-of-line leaves with their controls. Pages in kk-coding.toml.\n")
    sp_card = TEST_CARD + " bidding_conventions/kk_relay:super_positive=true"
    return (head + TEST_CARD + "\ndealer  N\nvul     None\n\n# seat hand | auction | expect | why\n" + "\n".join(base) +
            "\n\n# The super-positive calls past 3NT (treatment on).\n" + sp_card + "\ndealer  N\n" + "\n".join(sp) + "\n")


# ---------------------------------------------------------------- the answers after the shape
BIDS = ["%d%s" % (lv, st) for lv in range(1, 8) for st in LEVEL_STRAINS]  # 1C 1D ... 7N
MAX_STEPS = 17  # a denial ask low in the auction has 7C as its 17th step (design 10.5.3)


def ask_call(call):
    """The control ask after a teller's call: the next step, 3NT skipped (p. 189)."""
    c = cheapest_after(call)
    return cheapest_after(c) if c == "3N" else c


def step_call(call, n):
    return BIDS[BIDS.index(call) + n]


def relay_call(last, lens):
    """The asker's relay after `last`: the cheapest call above it that is not a sign-off. 3NT
    places the contract, and so does a game bid or higher in a suit the teller has shown six or
    more of (Ch. 14, pp. 225-229; Ch. 17, p. 379); the rules say `step(1 skip 3N long6)`."""
    i = BIDS.index(last) + 1
    while True:
        b = BIDS[i]
        level, strain = int(b[0]), b[1]
        game = 4 if strain in "HS" else 5
        if b == "3N" or (strain in "CDHS" and lens[strain] >= 6 and level >= game):
            i += 1
            continue
        return b


# Who bids on over the asker's sign-off before the count: the hands `eol_texts` calls past 3NT.
# The exact lengths are public, so the balanced ones are told by shape
# (`kk_bal`, kk-relay-responses.bid).
SUPER_BAL = "hcp>=15, %s>=4" % CTL
SUPER_UNBAL = "%s>=5 | (%s=4, hcp>=13)" % (CTL, CTL)
SUPER_FROM, SUPER_TOP = 4, 9


def override_text():
    """The teller over a sign-off before the count: 3NT and the 4D puppet (pp. 200-205)."""
    out = ["\n# The asker signed off before asking the controls (pp. 189, 200-205). 3NT is passed and the 4D\n"
           "# puppet completed with 4H, unless the hand is too strong to have been signed off on: then the\n"
           "# count at once, four controls on the first step. The count is settled by it, and the asker\n"
           "# goes on from there. No other sign-off is overridden.\n"
           "define kk_super = (kk_bal, %s) | (!kk_bal, (%s))\n" % (SUPER_BAL, SUPER_UNBAL)]
    for kind, first, low in (("kk_stop", 1, ('P', "passes 3NT, not a maximum", False)),
                             ("kk_puppet", 2, ('4H', "completes the puppet, not a maximum", True))):
        out.append("\nwhen kk_quiet, asked %s, relay.ready\n" % kind)
        c, what, art = low
        out.append('  %s  "KK Relay: %s"%s\n      shows !kk_super\n%s      priority 10\n' % (
            c, what, "  alert" if art else "", "      artificial\n" if art else ""))
        for n in range(SUPER_FROM, SUPER_TOP + 1):
            last = n == SUPER_TOP
            out.append('  step(%d)  "KK Relay: too strong for the sign-off, {known(relay.controls)} controls"  alert\n'
                       "      shows kk_super, %s%s%d\n      artificial\n      priority 10\n" % (
                           first + n - SUPER_FROM, CTL, ">=" if last else "=", n))
    return "".join(out)


def answers_text(g):
    out = [HEADER.format(
        what=("The teller's answers to a relay ask once the shape is exact: the control ask and the "
              "denial cue-bid asks. One rule a step; the step is the engine's `relay.answer` (the walk of "
              "Ch. 13-14, pp. 189-192, 225-255, read from kk-relay.scheme.toml), and partner reads it by keeping the "
              "honour holdings that give that step. The 7-4-1-1 node is written out below it (p. 191)."),
        name="kk-relay-answers", title="answers to the control and denial asks", params="")]
    out.append(
        "# What a step shows depends on the ask it answers (Ch. 13-14, pp. 189-192, 225-255). The control\n"
        "# ask: step 1 is 0-2 controls, step n is n+1 controls (ace 2, king 1, a bare king not counted),\n"
        "# counted from the floor 0; a public floor of 3 or more (a zoom) would shift them, and no\n"
        "# auction of this pack reaches a control ask with one. The denial asks: each asks the next\n"
        "# holdings of the teller's scan in turn (ace or king of a suit, queens, jacks, the bare king);\n"
        "# step n is yes to the first n-1 asked and no to the next (or nothing more to say).\n")
    out.append("when asked relay, relay.ready, !partner.relay.denial\n")
    for n in range(1, MAX_STEPS + 1):
        # The text says the controls the call made known (`known()`, rule language 11).
        out.append('  step(%d)  "KK Relay: {known(relay.controls)} controls"  alert\n'
                   "      shows relay.answer = %d\n      artificial\n      priority 8\n" % (n, n))
    out.append("\nwhen asked relay, relay.ready, partner.relay.denial\n")
    for n in range(1, MAX_STEPS + 1):
        # The text says the honours the call made known (`known(honours)`).
        out.append('  step(%d)  "KK Relay: denial answer, {known(honours)}"  alert\n'
                   "      shows relay.answer = %d\n      artificial\n      priority 8\n" % (n, n))
    out.append(override_text())
    out.append("\n# The equal-short short two-suiter shows 5-4-2-2 or 7-4-1-1: the 4C step of the control\n"
               "# answers is the 7-4-1-1 hand's and the counts above it skip it (Ch. 13, p. 191). Once\n"
               "# 4C is bid the pattern is exact: the asker then asks the controls with the next step, 4D, and\n"
               "# the generic rules above take over.\n")
    for e in g.node7411:
        five, seven = e["pats"][0], e["pats"][1]
        c, ask = e["call"], ask_call(e["call"])
        pre = e["prefix"] + [c]
        out.append("\n%s\n  %s  \"KK Relay: control ask\"  alert\n      artificial\n      sets relay=controls, captain=me\n"
                   "      priority 6\n" % (after(pre), ask))
        out.append("\n%s\n" % after(pre + [ask]))
        out.append('  4C  "KK Relay: 7-4-1-1, the reserved step"  alert\n      shows %s\n      artificial\n'
                   "      priority 8\n" % cond(seven))
        for n in range(1, 9):
            ctl = "relay.controls<=2" if n == 1 else "relay.controls=%d" % (n + 1)
            out.append('  step(%d skip 4C)  "KK Relay: 5-4-2-2, %s"  alert\n      shows %s, %s\n'
                       "      artificial\n      priority 8\n" % (
                           n, "0-2 controls" if n == 1 else "%d controls" % (n + 1), cond(five), ctl))
        # 4C made the pattern exact (7-4-1-1) and asked nothing about controls: the asker asks
        # them with the next step, 4D, and the generic answers above take over (p. 191).
        ask2 = ask_call("4C")
        out.append("\n%s\n  %s  \"KK Relay: control ask after the 7-4-1-1 answer\"  alert\n      artificial\n"
                   "      sets relay=controls, captain=me\n      priority 6\n" % (after(pre + [ask, "4C"]), ask2))
    return "".join(out)


# The walk of the design (docs/kk-relay-design.md 10.2), written again here from the text
# so that `bid test` compares two codings.
def py_total(hand, lens):
    t = 0
    for s in SUITS:
        for r in hand[s]:
            if r == "A":
                t += 2
            elif r == "K" and lens[s] != 1:
                t += 1
    return t


def py_items(lens):
    order = sorted(SUITS, key=lambda s: (-lens[s], SUITS.index(s)))
    long = [s for s in order if lens[s] >= 2]
    items = [("ak", s) for s in long[:-1]] + [("q", s) for s in long] + [("j", s) for s in long]
    single = [s for s in SUITS if lens[s] == 1]
    if single:
        items.append(("sk", single))
    return items


def py_dcb(hand, lens, m, bucket):
    """The answers to the first m denial asks, one entry an ask."""
    items = py_items(lens)
    total = py_total(hand, lens)
    first_q = next((i for i, it in enumerate(items) if it[0] == "q"), len(items))
    pos, acc, answers = 0, 0, []

    def settle():
        nonlocal pos
        if pos < len(items) and items[pos][0] == "ak" and acc == total:
            pos = first_q

    settle()
    for ask in range(1, m + 1):
        steps = 0
        if bucket and ask == 1:
            if total <= 1:
                answers.append(1)
                continue
            steps = 1
        started = pos
        while True:
            if pos >= len(items):
                answers.append(steps + 1)
                break
            kind, x = items[pos]
            if kind == "sk" and pos > started and items[pos - 1][0] != "sk":
                answers.append(steps + 1)  # the singleton-king scan is its own ask (p. 254)
                break
            if kind == "ak":
                a, k = "A" in hand[x], "K" in hand[x]
                yes = a != k
                acc += 3 if (a and k) else 2 if a else 1 if k else 0
            elif kind == "q":
                yes = "Q" in hand[x]
            elif kind == "j":
                yes = "J" in hand[x]
            else:
                yes = any("K" in hand[t] for t in x)
            pos += 1
            settle()
            if yes:
                steps += 1
            else:
                answers.append(steps + 1)
                break
    return answers, pos < len(items)


def parse_hand(h):
    return {s: ("" if su == "-" else su) for s, su in zip(SUITS, h.split("."))}


def answer_tests(g, per=1):
    """Cases for the control and denial answers: a seeded sample of exact leaves, each hand taken
    through the control ask and every denial ask to the end of its walk."""
    rng = random.Random(20261217)
    lines = []
    leaves = [t[1] for t in g.shape_rules if t[0] == "leaf" and len(t[1]["pats"]) == 1
              and "_hon" not in t[1]["pats"][0] and "balanced" not in t[1]["spec"]]
    rng.shuffle(leaves)
    for e in leaves[:36]:
        pat = e["pats"][0]
        h, hc, c = make_hand(pat, rng, (9, 24))
        hand = parse_hand(h)
        lens = {s: pat[s] for s in SUITS}
        total = py_total(hand, lens)
        pre = e["prefix"] + [e["call"]]
        ask = ask_call(e["call"])
        lines.append("N %s | %s | %s | the control ask after %s" % (OPENER, auction_text(pre), ask, e["means"]))
        pre = pre + [ask]
        step = max(total, 2) - 1
        ans = step_call(ask, step)
        if BIDS.index(ans) > BIDS.index("7C"):
            continue
        # The alert text says the controls the answer made known: the exact count from step 2,
        # the lump "0-2" for step 1.
        said = "0-2 controls" if step == 1 else "%d controls" % (step + 1)
        lines.append('S %s | %s | %s ~ "%s" | %d controls: step %d' % (h, auction_text(pre), ans, said, total, step))
        pre = pre + [ans]
        bucket = total <= 2
        m = 0
        while True:
            m += 1
            dask = relay_call(pre[-1], lens)
            if BIDS.index(dask) > BIDS.index("6S"):
                break
            answers, more_left = py_dcb(hand, lens, m, bucket)
            lines.append("N %s | %s | %s | denial ask %d" % (OPENER, auction_text(pre), dask, m))
            a = answers[-1]
            call = step_call(dask, a)
            if BIDS.index(call) > BIDS.index("7C"):
                break
            lines.append("S %s | %s | %s | denial answer %d: step %d" % (h, auction_text(pre + [dask]), call, m, a))
            pre = pre + [dask, call]
            if not more_left:
                break
    # the equal-short node: the reserved 4C step for 7-4-1-1, the counts skipping it (p. 191)
    for e in g.node7411[:8]:
        five, seven = e["pats"][0], e["pats"][1]
        ask = ask_call(e["call"])
        pre = e["prefix"] + [e["call"]]
        lines.append("N %s | %s | %s | the control ask over the equal-short answer" % (OPENER, auction_text(pre), ask))
        h, hc, c = make_hand(seven, rng, (9, 24))
        lines.append("S %s | %s | 4C | seven-four-one-one: the reserved step" % (h, auction_text(pre + [ask])))
        for lo, hi in ((0, 2), (3, 6)):
            h, hc, c = make_hand(five, rng, (9, 24), (lo, hi))
            ctl = py_total(parse_hand(h), {x: five[x] for x in SUITS})
            n = max(ctl, 2) - 1
            calls = [b for b in BIDS[BIDS.index(ask) + 1:] if b != "4C"]
            lines.append("S %s | %s | %s | five-four-two-two with %d controls" % (
                h, auction_text(pre + [ask]), calls[n - 1], ctl))
    return lines


def answers_test_text(g):
    head = ("# GENERATED by scripts/gen_kk_relay.py from kk-coding.toml: edit the table, not this file.\n"
            "# The teller's control and denial answers (Ch. 13-14, pp. 189-192, 225-255). Own hands,\n"
            "# dealt for the purpose (seeded); the expected calls come from the generator's own walk,\n"
            "# written from the design note (docs/kk-relay-design.md 10.2) and not from the engine's.\n")
    head += ("# The queen shortcut (4NT over a four-level control answer) is off here: these cases ask the\n"
             "# denial steps in order; the shortcut's own cases are in kk-relay-asker.test. The slam stop\n"
             "# is off too: the asker's hand is fixed and not dealt with the teller's, so his view of the\n"
             "# keycards is not a real one; its own cases are in kk-relay-asker.test.\n")
    return (head + TEST_CARD + " bidding_conventions/kk_relay:queen_shortcut=false bidding_conventions/kk_relay:slam_stop=false"
            + "\ndealer  N\nvul     None\n\n# seat hand | auction | expect | why\n"
            + "\n".join(answer_tests(g)) + "\n")


if __name__ == "__main__":
    t = load()
    g = build(t)
    shape, eol = render(g)
    outs = {"kk-relay-shape.bid": shape, "kk-relay-eol.bid": eol, "kk-relay-shape.test": test_text(g),
            "kk-relay-answers.bid": answers_text(g), "kk-relay-answers.test": answers_test_text(g)}
    if "--check" in sys.argv:
        bad = [n for n, s in outs.items() if not (DIR / n).exists() or (DIR / n).read_text() != s]
        if bad:
            print("stale generated files:", ", ".join(bad))
            sys.exit(1)
        print("generated files are current")
        sys.exit(0)
    for n, s in outs.items():
        (DIR / n).write_text(s)
    print("leaves %d, relays %d" % (g.leaf_count, g.relay_count))
