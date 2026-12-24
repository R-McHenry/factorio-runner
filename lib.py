"""Helpers of this run: a list of entities with a collision check, written as a .fkp a plan can paste."""
import json, os, sys
from fk.api import *
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
CAT = Catalog.load()
A1, A2, REC, CHEM = "assembling-machine-1", "assembling-machine-2", "recycler", "chemical-plant"
POLE, BIG, INS, FAST, LONG, BELT, PIPE = "medium-electric-pole", "big-electric-pole", "inserter", "fast-inserter", "long-handed-inserter", "transport-belt", "pipe"
STORE, PASS, REQ = "storage-chest", "passive-provider-chest", "requester-chest"

def flt(*names): return json.dumps([{"comparator": "=", "index": i + 1, "name": n, "quality": "normal"} for i, n in enumerate(names)], separators=(",", ":"))
def reqs(**kw): return dict(request_filters=json.dumps({"sections": [{"filters": [{"comparator": "=", "count": c, "index": i + 1, "name": n.replace("_", "-"), "quality": "normal"} for i, (n, c) in enumerate(kw.items())], "index": 1}]}, separators=(",", ":")))
OPP = dict(N="S", S="N", E="W", W="E"); STEP = dict(N=(0, -1), S=(0, 1), E=(1, 0), W=(-1, 0))

class Lay:
    def __init__(s, name): s.name, s.ents, s.used, s.n, s.wires = name, [], {}, 0, []
    def cells(s, name, x, y, d):
        w, h = CAT.size(name)
        if d in "EW" and w != h: w, h = h, w
        return [(x - w // 2 + i, y - h // 2 + j) for i in range(w) for j in range(h)]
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
    def write(s):
        q = lambda v: "'" + v + "'" if any(c in v for c in " \"\\#{[") else v
        p = os.path.join(OUT, s.name + ".fkp")
        with open(p, "w") as f:
            f.write(f"fkp 3 {s.name}\n" + "".join(f"w 0 copper {a} {b}\n" for a, b in s.wires))
            for k, n, x, y, d, at in s.ents: f.write(f"e {k} {n} {x},{y}{'' if d == 'N' else ' ' + d}" + "".join(f" {a}={q(str(v))}" for a, v in sorted(at.items())) + "\n")
        return p
