"""Deathworld's drawing board. A layout is a list of pieces placed by hand-written Python; it is checked against the
ground, itself and every drawing already meant to stand, given poles, and written as out/NAME.fkp for a plan to paste.
Coordinates are the toolkit's: 3x3 by its middle, 2x2 by its higher x and y cell, a splitter by its higher cell."""
import os, sys, json, math
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [p for p in (HERE, ROOT) if p not in sys.path]
from fk.api import *
CAT = Catalog.load(); OUT = os.path.join(HERE, "out")
GROUND = read_terrain(os.path.join(HERE, "ground.txt"))
HARD = frozenset(GROUND.blocking())
D = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}; OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}
RIGHT = {"N": "E", "E": "S", "S": "W", "W": "N"}
SUPPLY = {"small-electric-pole": 2.5, "medium-electric-pole": 3.5, "big-electric-pole": 2, "substation": 9}
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32, "substation": 18}
ELECTRIC = ("inserter", "assembling", "electric-mining", "lab", "chemical", "refinery", "pumpjack", "roboport", "radar", "laser", "beacon", "centrifuge", "electric-furnace", "rocket-silo")

def J(o): return json.dumps(o, separators=(",", ":"), sort_keys=True)
def req(**kw):
    """A requester chest's list: req(iron_plate=100)."""
    return J({"sections": [{"index": 1, "filters": [{"index": i + 1, "name": k.replace("_", "-"), "quality": "normal", "comparator": "=", "count": n} for i, (k, n) in enumerate(kw.items())]}]})
def filt(*items): return {"use_filters": "true", "filters": J([{"index": i + 1, "name": n, "quality": "normal", "comparator": "="} for i, n in enumerate(items)])}
def upto(item, n): return {"connect_to_logistic_network": "true", "logistic_condition": J({"first_signal": {"type": "item", "name": item}, "comparator": "<", "constant": n})}
def load(item, n, inv): return {"items": J([{"id": {"name": item}, "items": {"in_inventory": [{"inventory": inv, "stack": 0, "count": n}]}}])}
AMMO = lambda n=10, item="firearm-magazine": load(item, n, 1)        # defines.inventory.turret_ammo

_OFF = {}
def off(name, d):
    """The shift from this file's origin (always the higher middle cell of the turned box) to the toolkit's, whose origin turns with the piece."""
    if (name, d) not in _OFF:
        from fk.layout.text import loads
        l = loads(f"fkp 3 t\ne a {name} 0,0 {d or 'N'}\n"); a = min(map(tuple, l.cells(CAT, next(iter(l.entities.values()))))); w, h = CAT.size(name)
        if d in ("E", "W"): w, h = h, w
        _OFF[name, d] = (-(w // 2) - a[0], -(h // 2) - a[1])
    return _OFF[name, d]

class Lay:
    def __init__(s, name, over=()):
        """over: names of drawings this one is allowed to stand on (it replaces them)."""
        s.name, s.e, s.at, s.over, s.say = name, [], {}, set(over) | {name}, []
    def cells(s, name, x, y, d):
        w, h = CAT.size(name)
        if d in ("E", "W"): w, h = h, w
        return [(x - w // 2 + i, y - h // 2 + j) for i in range(w) for j in range(h)]
    def add(s, name, x, y, d=None, **a):
        cs = s.cells(name, x, y, d)
        for c in cs:
            if c in s.at: raise SystemExit(f"{s.name}: {name} at {x},{y}: cell {c} holds {s.e[s.at[c]][:4]}")
            if c in HARD: raise SystemExit(f"{s.name}: {name} at {x},{y}: water at {c}")
        for c in cs: s.at[c] = len(s.e)
        s.e.append((name, x, y, d, a)); return s
    def free(s, name, x, y, d=None, extra=()): return all(c not in s.at and c not in HARD and c not in extra for c in s.cells(name, x, y, d))
    def belt(s, *pts, kind="transport-belt", last=None):
        """A belt through the corners, the last cell included; last: the direction of the last cell."""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = next(k for k, v in D.items() if v == ((x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)))
            while (x0, y0) != (x1, y1): s.add(kind, x0, y0, d); x0 += D[d][0]; y0 += D[d][1]
        return s.add(kind, x1, y1, last or d)
    def under(s, x0, y0, x1, y1, kind="underground-belt"):
        d = next(k for k, v in D.items() if v == ((x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)))
        s.add(kind, x0, y0, d, ug="in"); return s.add(kind, x1, y1, d, ug="out")
    def ins(s, x, y, to, kind="inserter", **a):
        """A hand at x,y that moves things towards TO."""
        return s.add(kind, x, y, OPP[to], **a)
    def pole(s, x, y, kind="medium-electric-pole"): return s.add(kind, x, y)
    def cover(s, kind="medium-electric-pole", box=None, extra=None, near=()):
        """Poles for every electric piece no pole of this drawing (or of the drawings NEAR) supplies: greedy, most served first."""
        P = [(e[0], e[1], e[2]) for e in s.e if e[0] in SUPPLY]
        for n in near: P += [(e.name, *l.xy(e)) for l in [read_layout(f"{OUT}/{n}.fkp")] for e in l.entities.values() if e.name in SUPPLY]
        def fed(cs, p):
            r = SUPPLY[p[0]]; o = .5 if p[0] in ("small-electric-pole", "medium-electric-pole") else 0
            return any(abs(x + .5 - p[1] - o) < r + .5 and abs(y + .5 - p[2] - o) < r + .5 for x, y in cs)
        want = [s.cells(*e[:4]) for e in s.e if any(k in e[0] for k in ELECTRIC) and not e[0].startswith("burner")]
        want = [c for c in want if not any(fed(c, p) for p in P)]; bad = set(extra or ()) | others(s.over) | later()
        while want:
            tally = {}; r = int(SUPPLY[kind] + .5)
            for i, cs in enumerate(want):
                for c in {(x + a, y + b) for x, y in cs for a in range(1 - r, r) for b in range(1 - r, r)}: tally.setdefault(c, set()).add(i)
            def link(c): return min((math.dist(c, p[1:]) for p in P), default=0)
            best = max((c for c in tally if s.free(kind, *c, extra=bad)), key=lambda c: (len(tally[c]) - (3 if link(c) > REACH[kind] else 0), -link(c)), default=None)
            if best is None: s.say.append(f"no pole spot for {len(want)} pieces, e.g. {want[0][0]}"); break
            s.pole(*best, kind); P.append((kind, *best)); want = [w for i, w in enumerate(want) if i not in tally[best]]
        return s
    def link(s, kind="medium-electric-pole", near=()):
        """Poles between the groups of this drawing's poles (and NEAR's) till all are one net."""
        N = [(e.name, *l.xy(e)) for n in near for l in [read_layout(f"{OUT}/{n}.fkp")] for e in l.entities.values() if e.name in REACH]; bad = others(s.over) | later()
        for _ in range(200):
            P = [(e[0], e[1], e[2]) for e in s.e if e[0] in REACH] + N; top = list(range(len(P)))
            def root(i):
                while top[i] != i: i = top[i]
                return i
            mine = len(P) - len(N)
            for i in range(mine, len(P)): top[i] = mine
            pairs = sorted((math.dist(P[i][1:], P[j][1:]), i, j) for i in range(mine) for j in range(i + 1, len(P)))
            for d, i, j in pairs:
                if d <= min(REACH[P[i][0]], REACH[P[j][0]]): top[root(i)] = root(j)
            gap = next(((d, i, j) for d, i, j in pairs if root(i) != root(j)), None)
            if not gap: return s
            d, i, j = gap; a, b = P[i], P[j]; step = REACH[kind]
            spots = [(x, y) for x in range(a[1] - int(step), a[1] + int(step) + 1) for y in range(a[2] - int(step), a[2] + int(step) + 1) if 0 < math.dist((x, y), a[1:]) <= min(step, REACH[a[0]]) and s.free(kind, x, y, extra=bad)]
            c = min(spots, key=lambda c: math.dist(c, b[1:]), default=None)
            if c is None or math.dist(c, b[1:]) >= d: s.say.append(f"no way to join poles {a} {b}"); return s
            s.pole(*c, kind)
        return s
    def save(s):
        taken = others(s.over); hit = sorted(c for c in s.at if c in taken)
        if hit: s.say.append(f"stands on another drawing's cells: {hit[:10]} ({len(hit)})")
        with open(f"{OUT}/{s.name}.fkp", "w") as f:
            f.write(f"fkp 3 {s.name}\n")
            for i, (n, x, y, d, a) in enumerate(s.e):
                ox, oy = off(n, d); x += ox; y += oy
                f.write(f"e a{i} {n} {x},{y}" + (f" {d}" if d and d != "N" else "") + "".join(f" {k}='{v}'" if not str(v).replace("-", "").isalnum() else f" {k}={v}" for k, v in a.items()) + "\n")
        l = read_layout(f"{OUT}/{s.name}.fkp"); b = {}
        for e in l.entities.values(): b[e.name] = b.get(e.name, 0) + 1
        print(f"{s.name}: " + ", ".join(f"{k} {v}" for k, v in sorted(b.items()))); [print("   !!", t) for t in s.say]
        IDX[s.name] = sorted(s.at); return s
IDX = {}
def others(over):
    """Cells of every drawing listed in `standing` (names in out/), but for those in OVER."""
    out = set()
    for n in STANDING:
        if n not in over:
            if n not in IDX:
                l = read_layout(f"{OUT}/{n}.fkp"); IDX[n] = [tuple(c) for e in l.entities.values() for c in l.cells(CAT, e)]
            out |= set(IDX[n])
    return out
STANDING = []
_LC = {}
def _L(n):
    if n not in _LC: _LC[n] = read_layout(f'{OUT}/{n}.fkp')
    return _LC[n]
LATER = []      # drawings still to come: poles set by cover() and link() keep off their cells
def later(): return set().union(set(), *(set(IDX[n]) if n in IDX else {tuple(c) for e in _L(n).entities.values() for c in _L(n).cells(CAT, e)} for n in LATER if os.path.exists(f'{OUT}/{n}.fkp')))
