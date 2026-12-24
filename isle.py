"""Shared by every make script of tiny-island.

World files are cumulative: a stage starts from the world the last stage left (kit reading + every part drawn so far), adds its
own entities, covers them with poles, and writes PART files (no poles) and one POLES file (every pole of the island, all wires).
Hubs are drawn here entity by entity; belts and pipes are left to the toolkit's router (`routed`)."""
import dataclasses, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [p for p in (HERE, ROOT) if p not in sys.path]
from fk.api import *
from scripts.bill import bill_of
OUT = os.path.join(HERE, "out"); CAT = Catalog.load()
GROUND = read_terrain(os.path.join(HERE, "map", "ground.txt"))
HARD = frozenset(GROUND.blocking()); TREES = frozenset(GROUND.trees); ROCKS = frozenset(c for cs in GROUND.rocks.values() for c in cs)
D = {"N": 0, "E": 4, "S": 8, "W": 12}

def rect(x0, y0, x1, y1): return {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
def js(v): return "'" + json.dumps(v, separators=(",", ":")) + "'"
def asks_attr(asks): return "request_filters=" + js({"sections": [{"index": 1, "filters": [{"index": i + 1, "name": n, "quality": "normal", "comparator": "=", "count": c} for i, (n, c) in enumerate(asks.items())]}]})
def limit_attr(item, n): return "connect_to_logistic_network=true logistic_condition=" + js({"first_signal": {"type": "item", "name": item}, "comparator": "<", "constant": n})

class Draw:
    """Entities drawn by hand, each in a named part."""
    def __init__(self, pre=""): self.parts = {}; self.pre = pre
    def put(self, part, name, x, y, d=None, attrs=""):
        p = self.parts.setdefault(part, []); key = f"{self.pre}{part}_{len(p)}"
        p.append(f"e +w/{key} {name} {x},{y}" + (f" {d}" if d else "") + (f" {attrs}" if attrs else ""))
    def text(self, *parts): return "fkp 3 draw\ncover w\n" + "\n".join(l for p in (parts or self.parts) for l in self.parts[p]) + "\n"
    def layout(self, *parts): return flat(layout_loads(self.text(*parts)))

TURN = {"E": lambda x, y: (x, y), "S": lambda x, y: (-y, x), "W": lambda x, y: (-x, -y), "N": lambda x, y: (y, -x)}
FACE = {"E": "NESW", "S": "ESWN", "W": "SWNE", "N": "WNES"}
def hub(dr, name, cx, cy, asks, chest="passive-provider-chest"):
    """One requester chest in the middle, four machines round it, two shared output chests at the south-east and north-west corners. 9 by 9."""
    dr.put(name, "requester-chest", cx, cy, attrs=asks_attr(asks))
    for s in (1, -1): dr.put(name, chest, cx + 3 * s, cy + 3 * s)
def arm(dr, part, cx, cy, side, recipe, limit, machine="assembling-machine-1", item=None, hand="inserter"):
    x, y = TURN[side](1, 0); f = {"E": "W", "S": "N", "W": "E", "N": "S"}[side]
    dr.put(part, hand, cx + x, cy + y, f)
    x, y = TURN[side](3, 0)
    if machine: dr.put(part, machine, cx + x, cy + y, attrs=f"recipe={recipe}")
    x, y, f = {"E": (3, 2, "N"), "S": (2, 3, "W"), "W": (-3, -2, "S"), "N": (-2, -3, "E")}[side]
    dr.put(part, "inserter", cx + x, cy + y, f, limit_attr(item or recipe, limit))
def hub_poles(cx, cy): return [(cx + 2, cy + 2), (cx - 2, cy - 2)]

HUBS = {1: (-7, 7), 2: (-7, 17), 3: (-7, 27), 4: (26, 4), 5: (26, 13), 6: (-34, -21), 7: (-50, -36)}
RESERVED = set().union(*(rect(x - 4, y - 4, x + 4, y + 4) for x, y in HUBS.values()))
def hubs_ground(): return RESERVED - {(x + 2 * s, y + 2 * s) for x, y in HUBS.values() for s in (1, -1)}
FRONTS = frozenset({(-21, -2), (-20, -2), (-37, 50), (-36, 50), (-35, 50)} | rect(-29, 44, -26, 45) | rect(-27, 54, -24, 55))      # where the second line's belts leave the mines and enter the rows
def is_pole(e): return e.name.endswith("electric-pole") or e.name == "substation"
def cells(lay): return {tuple(c) for e in lay.entities.values() for c in lay.cells(CAT, e)}
def bill(lay): return ", ".join(f"{l.item} {l.count:g}" for l in bill_of(lay).lines)
def flat(lay, pre=""):
    """The same entities and wires with plain keys and no nets, instances or covers, so that layouts of any origin merge."""
    import re
    key = lambda k: "+w/" + pre + re.sub(r"[^A-Za-z0-9_]", "_", k[3:] if k.startswith("+w/") else k); out = []; seen = {}
    for l in layout_dumps(lay).splitlines():
        f = l.split(" ")
        if f[0] == "e":
            assert key(f[1]) not in seen, l; seen[key(f[1])] = 1
            f[1] = key(f[1]); out.append(" ".join(v for v in f if not re.match(r"(net|lane|role)=", v)))
        elif f[0] == "w":
            f[3], f[4] = (key(v.split(".")[0]) + ("." + v.split(".", 1)[1] if "." in v else "") for v in f[3:5]); out.append(" ".join(f))
    return layout_loads("fkp 3 flat\ncover w\n" + "\n".join(out) + "\n")
def world(name): return read_layout(os.path.join(OUT, f"world_{name}.fkp"))
def kit_world():
    lay, _, _ = join_standing(layout_loads("fkp 3 kit\ncover w\n"), read_reading(os.path.join(HERE, "map", "kit.json")))
    r = read_reading(os.path.join(HERE, "map", "kit.json")).layout; have = {(e.name, tuple(lay.xy(e))) for e in lay.entities.values()}
    ks = {k: e for k, e in r.entities.items() if (e.name, tuple(r.xy(e))) not in have and e.name not in ("spidertron", "crude-oil")}
    return merge(flat(lay, 'kit_'), flat(dataclasses.replace(r, entities=ks, wires=()), 'kitb_'))
def only(lay, ks): return dataclasses.replace(lay, entities={k: e for k, e in lay.entities.items() if k in ks}, wires=tuple(w for w in lay.wires if w.a in ks and w.b in ks))
def drop(lay, area):
    """The world without what stands in these cells (what a plan has ordered out)."""
    ks = {k for k, e in lay.entities.items() if not ({tuple(c) for c in lay.cells(CAT, e)} & area)}
    return only(lay, ks)

def save(lay, file):
    write_layout(lay, os.path.join(OUT, file + ".fkp")); print(f"  {file}: {len(lay.entities)} | {bill(lay)[:400]}")

def invariant_clash(lay):
    seen, bad = {}, []
    for k, e in lay.entities.items():
        for c in lay.cells(CAT, e):
            if tuple(c) in seen: bad.append((tuple(c), k, seen[tuple(c)]))
            seen[tuple(c)] = k
    return bad
def finish(stage, before, new, parts, keep=(), pole="medium-electric-pole", wires=True):
    """before: the world; new: this stage's layout (hand poles included); parts: {file: predicate or layout keys}."""
    clash = cells(before) & cells(new)
    if clash: print("  CLASH with the world", sorted(clash)[:15])
    if wrong := [f for f in invariant_clash(new)]: print("  CLASH inside", wrong[:8])
    wet = cells(new) & HARD
    if wet: print("  IN WATER", sorted(wet)[:10])
    w = merge(before, new); stand = [k for k, e in w.entities.items() if is_pole(e)]
    c = place_poles(w, pole=pole, standing=stand, keep_off=frozenset(HARD | ROCKS | set(keep)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(w, flat(c.layout, stage + '_')); poles = {k for k, e in w.entities.items() if is_pole(e)}
    save(only(w, poles), f"{stage}_poles")
    left = set(new.entities) - poles
    for file, pick in parts.items():
        ks = {k for k in left if pick(k.split('/')[1])}; left -= ks; save(only(w, ks), file)
    if left: print("  IN NO PART", sorted(left)[:10])
    write_layout(w, os.path.join(OUT, f"world_{stage}.fkp")); trees = cells(new) & (TREES | ROCKS)
    print(f"{stage}: world {len(w.entities)}, trees/rocks under it {len(trees)}"); return w

def routed(src, pre, before, tier="transport-belt", hands=("inserter", "long-handed-inserter"), ground=True, lanes=True, keep=(), research="none", window=None, params=None, plain=(), reserve=True):
    """Compile a .fk whose nets the router lays, round everything the world holds. -> its layout"""
    force(research=research); d = elaborate(os.path.join(HERE, src), params)
    for f in d.findings:
        if not f.warning: print("   ", f.code, f.where, f.msg[:200])
    base = standing_layout(d); mine = cells(base); taken = cells(before) if before is not None else set()
    hit = mine & (taken | HARD)
    if hit: print("  OVERLAP", sorted(hit)[:15])
    x0, y0, x1, y1 = window; off = frozenset(((rect(x0 - 10, y0 - 10, x1 + 10, y1 + 10) - rect(*window)) | taken | HARD | ROCKS | set(keep) | (RESERVED if reserve else set())) - mine)
    t = asks(d); r = route(d, base, t, options=Options(keep_off=off, effort=Scoped(Effort(lanes=lanes, ground=ground, inserters=hands, tier=tier), nets=tuple((n, Effort(lanes=False, ground=ground, inserters=hands, tier=tier)) for n in plain))))
    j = judge(d, r.layout, t, routed=r); print(" ", src, j.verdict)
    for f in [f for f in j.findings if f.code not in ("short", "leak")] + [f for f in j.findings if f.code in ("short", "leak")][:6]:
        if not f.warning: print("   ", f.code, f.where, f.msg[:230])
    w = place_wires(d, r.layout, keep_off=off, pole="medium-electric-pole")
    for f in w.findings:
        if not f.warning: print("   ", f.code, f.where, f.msg[:200])
    return flat(w.layout, pre)

def stands_on(src, pad=0):
    """The cells a design's own machines take, for an earlier stage's poles to keep off."""
    force(research="none"); c = cells(standing_layout(elaborate(os.path.join(HERE, src))))
    return {(x + a, y + b) for x, y in c for a in range(-pad, pad + 1) for b in range(-pad, pad + 1)}

def armbox(h, side):
    """The cells of one arm but for its output hand: what a plan orders out before the arm changes its work."""
    cx, cy = HUBS[h]; c = [TURN[side](x, y) for x in range(1, 5) for y in (-1, 0, 1)]; xs = [cx + a for a, _ in c]; ys = [cy + b for _, b in c]
    if side in "EW": return (min(xs), min(ys), max(xs), max(ys)) if 0 else ((cx + 1 if side == "E" else cx - 4), cy - 1, (cx + 4 if side == "E" else cx - 1), cy + 1)
    return (cx - 1, (cy + 1 if side == "S" else cy - 4), cx + 1, (cy + 4 if side == "S" else cy - 1))
def asked(asks): return " ".join(f"{n}={c}" for n, c in asks.items())
class Jobs:
    """One arm of one hub that makes one thing after another: each job is a part file, and the plan lines that swap it in."""
    def __init__(self, h, side, base, machine="assembling-machine-2", chest="requester-chest"): self.h, self.side, self.base, self.machine, self.n = h, side, base, machine, 0
    def job(self, item, count, asks, limit=None, fresh=False, wait=True):
        dr = Draw(f"j{self.h}{self.side}_"); arm(dr, item, *HUBS[self.h], self.side, item, limit or count, machine=self.machine, hand="fast-inserter"); f = f"job_h{self.h}{self.side.lower()}_{item}"; save(dr.layout(), f)
        x, y = HUBS[self.h]; out = []; self.n += 1
        if self.n > 1 or fresh: out += ["  decon %d,%d,%d,%d" % armbox(self.h, self.side), "  at +40s"]
        return out + [f"  request @{x},{y} requester-chest {asked({**self.base, **asks})}", f"  paste out/{f}.fkp @0,0 ghosts"] + ([f"  when made {item} >= {count}"] if wait else [])
