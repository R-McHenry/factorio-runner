"""Helpers of this run: a list of entities with a collision check, written as a .fkp a plan can paste."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fk.api import *
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
CAT = Catalog.load()
A1, A2, REC, CHEM = "assembling-machine-1", "assembling-machine-2", "recycler", "chemical-plant"
POLE, BIG, INS, FAST, LONG, BELT, PIPE = "medium-electric-pole", "big-electric-pole", "inserter", "fast-inserter", "long-handed-inserter", "transport-belt", "pipe"
STORE, PASS, REQ = "storage-chest", "passive-provider-chest", "requester-chest"

def flt(*names): return json.dumps([{"comparator": "=", "index": i + 1, "name": n, "quality": "normal"} for i, n in enumerate(names)], separators=(",", ":"))
def reqs(**kw):
    return dict(request_filters=json.dumps({"sections": [{"filters": [{"comparator": "=", "count": c, "index": i + 1, "name": n.replace("_", "-"), "quality": "normal"} for i, (n, c) in enumerate(kw.items())], "index": 1}]}, separators=(",", ":")))
def only(item):
    """a storage chest's filter: robots put nothing else there"""
    return reqs(**{item.replace('-', '_'): 0}) if item else {}
def when(sig, n, cmp="<"):
    """settings of a hand that works only while the wire reads so"""
    v = {"type": "virtual", "name": sig} if sig.startswith("signal-") else {"name": sig}
    return dict(circuit_enabled="true", circuit_condition=json.dumps({"first_signal": v, "comparator": cmp, "constant": n}, separators=(",", ":")))
SUM = json.dumps({"first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": 1, "operation": "*", "output_signal": {"type": "virtual", "name": "signal-T"}}, separators=(",", ":"))
def limit(item, n):
    """settings of a hand that works only while the robots' network holds fewer than n of the item"""
    return dict(connect_to_logistic_network="true", logistic_condition=json.dumps({"first_signal": {"name": item}, "constant": n, "comparator": "<"}, separators=(",", ":")))
OPP = dict(N="S", S="N", E="W", W="E"); STEP = dict(N=(0, -1), S=(0, 1), E=(1, 0), W=(-1, 0))

REG = os.path.join(OUT, "poles.json")
KITPOLES = [(-57, -118), (-63, -115), (-63, -109), (-63, -101), (-63, -93), (-55, -90), (-47, -90)]
POLES = json.load(open(REG)) if os.path.exists(REG) else {f"P_{x}_{y}": [x, y, POLE] for x, y in KITPOLES}

class Lay:
    def __init__(s, name): s.name, s.ents, s.used, s.n, s.wires, s.red = name, [], {}, 0, [], []
    def cells(s, name, x, y, d):
        """the toolkit's convention: the piece turned about its origin cell"""
        w, h = CAT.size(name); c = [(-(w // 2) + i, -(h // 2) + j) for i in range(w) for j in range(h)]
        r = {"N": lambda a, b: (a, b), "E": lambda a, b: (-b, a), "S": lambda a, b: (-a, -b), "W": lambda a, b: (b, -a)}[d]
        return [(x + r(*q)[0], y + r(*q)[1]) for q in c]
    def tl(s, name, x0, y0, d="N", **at):
        """a piece by the top left cell of the ground it takes"""
        cs = s.cells(name, 0, 0, d); return s.add(name, x0 - min(c[0] for c in cs), y0 - min(c[1] for c in cs), d, **at)
    def add(s, name, x, y, d="N", key=None, **at):
        cs = s.cells(name, x, y, d)
        for c in cs:
            if c in s.used: print(f"!! {s.name}: {name} at {x},{y} on {s.used[c]} at {c}")
            s.used[c] = name
        s.n += 1; key = key or f"k{s.n}"
        s.ents.append((key, name, x, y, d, at)); return key
    def belt(s, *pts, kind=BELT):
        """a belt through corner points; every cell faces the way it flows; the last cell keeps the last way"""
        for i in range(len(pts) - 1):
            (x, y), (X, Y) = pts[i], pts[i + 1]
            d = "E" if X > x else "W" if X < x else "S" if Y > y else "N"; dx, dy = STEP[d]
            while (x, y) != (X, Y): s.add(kind, x, y, d); x += dx; y += dy
        s.add(kind, X, Y, d)
    def pipe(s, *pts):
        seen = set()
        for i in range(len(pts) - 1):
            (x, y), (X, Y) = pts[i], pts[i + 1]; dx = (X > x) - (X < x); dy = (Y > y) - (Y < y)
            while True:
                if (x, y) not in seen: seen.add((x, y)); s.add(PIPE, x, y)
                if (x, y) == (X, Y): break
                x += dx; y += dy
    def ins(s, x, y, frm, kind=INS, only=None, **at):
        """an inserter at x,y that picks from the side FRM and drops on the other; only=items filters it"""
        if only: at.update(use_filters="true", filters=flt(*([only] if isinstance(only, str) else only)))
        return s.add(kind, x, y, frm, **at)
    def pole(s, *pts, kind=POLE):
        for x, y in pts: s.add(kind, x, y, key=f"P_{x}_{y}"); POLES[f"P_{x}_{y}"] = [x, y, kind]
    def write(s):
        """every paste holds every pole and the whole net's wires: a pasted pole gets exactly the wires its file lists"""
        json.dump(POLES, open(REG, "w"))
        here = {k for k, *_ in s.ents}; P = dict(POLES); up = {k: k for k in P}
        for k, (x, y, kind) in P.items():
            if k not in here and s.ents and not s.name.startswith("_"):
                if (x, y) in s.used and CAT.size(kind) == (1, 1): print(f"!! {s.name}: {s.used[(x, y)]} on standing pole {x},{y}")
                s.ents.append((k, kind, x, y, "N", {}))
        def root(k):
            while up[k] != k: k = up[k]
            return k
        R = {POLE: 9, BIG: 32, "small-electric-pole": 7.5, "substation": 18}
        pairs = sorted((((P[a][0] - P[b][0]) ** 2 + (P[a][1] - P[b][1]) ** 2) ** .5, a, b) for a in P for b in P if a < b)
        for dist, a, b in pairs:
            if dist <= min(R[P[a][2]], R[P[b][2]]) - 0.01 and root(a) != root(b): up[root(a)] = root(b); s.wires.append((a, b))
        parts = {root(k) for k in P}
        if len(parts) > 1: print(f"!! {s.name}: poles in {len(parts)} parts", [k for k in parts])
        q = lambda v: "'" + v + "'" if any(c in v for c in " \"\\#{[") else v
        p = os.path.join(OUT, s.name + ".fkp")
        with open(p, "w") as f:
            f.write(f"fkp 3 {s.name}\n" + ("net gate\n" if s.red else "") + "".join(f"w gate red {a} {b}\n" for a, b in s.red) + "".join(f"w 0 copper {a} {b}\n" for a, b in s.wires))
            for k, n, x, y, d, at in s.ents: f.write(f"e {k} {n} {x},{y}{'' if d == 'N' else ' ' + d}" + "".join(f" {a}={q(str(v))}" for a, v in sorted(at.items())) + "\n")
        return p
