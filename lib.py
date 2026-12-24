"""What every make script of one-patch shares: a drawing (`Lay`) kept as cells, written as the toolkit's .fkp, with the toolkit's pole cover.
Positions are given by a piece's top-left cell; the file wants the toolkit's origin cell, which `put` works out."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [p for p in (HERE, ROOT) if p not in sys.path]
from fk.api import *
import json
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
CAT = Catalog.load()
D = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
BACK = {"N": "S", "S": "N", "E": "W", "W": "E"}
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 30, "substation": 18}

def size(name, d="N"):
    if name.endswith("splitter"): return (2, 1) if d in "NS" else (1, 2)
    w, h = CAT.size(name)
    return (h, w) if d in ("E", "W") and w != h else (w, h)

class Clash(Exception): pass

class Lay:
    def __init__(self, name): self.name, self.e, self.at, self.w, self.n = name, {}, {}, [], 0
    def put(self, name, x, y, d="N", **kw):
        """`name` with its top-left cell at x,y"""
        w, h = size(name, d)
        w0, h0 = (2, 1) if name.endswith("splitter") else CAT.size(name)         # the origin cell turns with the piece
        i, j = w0 // 2, h0 // 2
        i, j = {"N": (i, j), "E": (h0 - 1 - j, i), "S": (w0 - 1 - i, h0 - 1 - j), "W": (j, w0 - 1 - i)}[d]
        ax, ay = x + i, y + j
        cs = [(x + i, y + j) for i in range(w) for j in range(h)]
        for c in cs:
            if c in self.at: raise Clash(f"{self.name}: {name} at {x},{y} on {c}: {self.e[self.at[c]][:4]}")
        self.n += 1; k = f"m/e{self.n}"
        self.e[k] = (name, ax, ay, d, kw, cs)
        for c in cs: self.at[c] = k
        return k
    def drop(self, *cells):
        for c in cells:
            k = self.at.get(c)
            if k:
                for q in self.e[k][5]: del self.at[q]
                del self.e[k]
    def belt(self, *pts, kind="transport-belt", last=None):
        """belts through the corner points, the last cell included (its direction the last leg's, or `last`)"""
        d = last
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            s = ((x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)); assert 0 in s and s != (0, 0), (self.name, x0, y0, x1, y1)
            d = next(k for k, v in D.items() if v == s)
            while (x0, y0) != (x1, y1): self.put(kind, x0, y0, d); x0 += s[0]; y0 += s[1]
        self.put(kind, *pts[-1], last or d)
    def ug(self, a, b, kind="underground-belt"):
        """an underground pair from cell a to cell b"""
        s = ((b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])); d = next(k for k, v in D.items() if v == s)
        far = {"underground-belt": 5, "fast-underground-belt": 7}[kind]
        assert abs(b[0] - a[0]) + abs(b[1] - a[1]) <= far, (self.name, a, b)
        self.put(kind, *a, d, ug="in"); self.put(kind, *b, d, ug="out")
    def ins(self, x, y, frm, kind="inserter", **kw):
        """a hand at x,y that picks from the side `frm`"""
        return self.put(kind, x, y, frm, **kw)
    def pipe_ug(self, a, b):
        s = ((b[0] > a[0]) - (b[0] < a[0]), (b[1] > a[1]) - (b[1] < a[1])); d = next(k for k, v in D.items() if v == s)
        assert abs(b[0] - a[0]) + abs(b[1] - a[1]) <= 10, (a, b)
        self.put("pipe-to-ground", *a, BACK[d]); self.put("pipe-to-ground", *b, d)
    def pipe(self, *pts):
        x0, y0 = pts[0]
        for x1, y1 in pts[1:]:
            s = ((x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0))
            while (x0, y0) != (x1, y1):
                if (x0, y0) not in self.at: self.put("pipe", x0, y0)
                x0 += s[0]; y0 += s[1]
        if (x0, y0) not in self.at: self.put("pipe", x0, y0)
    def ask(self, x, y, items, kind="requester-chest", bar=None):
        f = [{"index": i + 1, "name": n, "quality": "normal", "comparator": "=", "count": c} for i, (n, c) in enumerate(items.items())]
        return self.put(kind, x, y, request_filters={"sections": [{"index": 1, "filters": f}]})
    def wire(self, a, b, colour="red"): self.w.append((colour, a, b))
    def part(self, name, pick):
        """a drawing of the pieces for which pick(name, x, y) holds (x, y: the origin cell), with the wires among them"""
        P = Lay(name); P.n = self.n
        for k, e in self.e.items():
            if pick(e[0], e[1], e[2]):
                P.e[k] = e
                for c in e[5]: P.at[c] = k
        P.w = [w for w in self.w if w[1] in P.e and w[2] in P.e]
        return P
    def wire_poles(self, stand=()):
        """copper wires that make one net of the drawing's poles and the standing ones `stand` ([(kind, x, y)]), shortest first"""
        assert stand != [], self.name + ": no pole to join"
        for n, x, y in stand:
            if (x, y) not in self.at: self.put(n, x - size(n)[0] // 2, y - size(n)[1] // 2)
        P = {k: (e[1], e[2], REACH[e[0]]) for k, e in self.e.items() if e[0] in REACH}; top = {k: k for k in P}
        def root(k):
            while top[k] != k: k = top[k]
            return k
        ks = list(P); E = []
        for i, a in enumerate(ks):
            for b in ks[i + 1:]:
                d = ((P[a][0] - P[b][0]) ** 2 + (P[a][1] - P[b][1]) ** 2) ** .5
                if d <= min(P[a][2], P[b][2]): E.append((d, a, b))
        for d, a, b in sorted(E):
            if root(a) != root(b): top[root(a)] = root(b); self.w.append(("copper", a, b))
        isl = {}
        for k in ks: isl.setdefault(root(k), []).append(P[k][:2])
        if len(isl) > 1: print("   ISLANDS of poles in", self.name, [(len(v), v[0]) for v in isl.values()])
        return self
    def text(self):
        xs, ys = [c[0] for c in self.at] or [0], [c[1] for c in self.at] or [0]
        out = [f"fkp 3 {self.name}", f"inst m literal origin {min(xs)},{min(ys)} rot 0 box 0,0,{max(xs) - min(xs)},{max(ys) - min(ys)}"]
        for k, (n, x, y, d, kw, _) in self.e.items():
            a = "".join(f" {q}={v if isinstance(v, str) and ' ' not in v else chr(39) + json.dumps(v, separators=(',', ':')) + chr(39)}" if not isinstance(v, (int, bool)) else f" {q}={json.dumps(v)}" for q, v in kw.items())
            out.append(f"e {k} {n} {x},{y}" + ("" if d == "N" else f" {d}") + a)
        for c, a, b in self.w: out.append(f"w 0 {c} {a} {b}")
        return "\n".join(out) + "\n"
    def save(self, pole=None, stand=(), off=(), file=None, targets=None):
        """Writes out/NAME.fkp. `pole`: the toolkit's cover places poles of this kind (or list) so that all is powered and joined to the poles of `stand`
        ([(name, x, y)], they are written too, so that the wires to them are made)."""
        path = os.path.join(OUT, (file or self.name) + ".fkp")
        open(path, "w").write(self.text())
        lay = read_layout(path)
        if pole:
            st = Lay("st"); keys = []
            for n, x, y in stand:
                if (x, y) in self.at: continue
                self.put(n, x - size(n)[0] // 2, y - size(n)[1] // 2); keys.append(f"m/e{self.n}")
            open(path, "w").write(self.text()); lay = read_layout(path)
            own = [k for k, e in self.e.items() if e[0] in REACH]
            c = place_poles(lay, pole=pole, standing=own, keep_off=frozenset(off))
            for f in c.findings:
                if not f.warning: print("   ", self.name, f.code, f.where, f.msg[:200])
            lay = merge(lay, c.layout)
            write_layout(lay, path)
        self.lay = lay
        from collections import Counter
        n = Counter(e.name for e in lay.entities.values())
        print(f"{self.name}: {sum(n.values())} | " + ", ".join(f"{k} {v}" for k, v in n.most_common()))
        return lay

def join(a, b):
    """copper wire between two poles of a drawing"""
    return ("copper", a, b)

def chain(lay, keys):
    for a, b in zip(keys, keys[1:]): lay.w.append(("copper", a, b))

def cells_of(*names, gone=()):
    """the cells other drawings take (out/NAME.fkp); `gone`: names of pieces that do not count"""
    out = set()
    for n in names:
        l = read_layout(os.path.join(OUT, n + ".fkp"))
        for e in l.entities.values():
            if e.name not in gone: out |= {tuple(c) for c in l.cells(CAT, e)}
    return out

def poles_of(*names):
    """[(kind, x, y)] of the poles in other drawings"""
    out = set()
    for n in names:
        l = read_layout(os.path.join(OUT, n + ".fkp"))
        out |= {(e.name, *l.xy(e)) for e in l.entities.values() if e.name in REACH}
    return sorted(out)

def show(L, x0=None, y0=None, x1=None, y1=None):
    """the drawing as text"""
    G = {"transport-belt": {"N": "^", "S": "v", "E": ">", "W": "<"}, "underground-belt": "u", "splitter": "Y", "inserter": "i", "fast-inserter": "f", "long-handed-inserter": "l", "requester-chest": "R",
         "passive-provider-chest": "P", "storage-chest": "P", "pipe": "=", "pipe-to-ground": "g", "straight-rail": "#"}
    xs = [c[0] for c in L.at]; ys = [c[1] for c in L.at]; ents = L.lay.entities.values() if hasattr(L, "lay") else []
    pol = {tuple(L.lay.xy(e)) for e in ents if e.name in REACH and "big" not in e.name}
    for y in range(y0 if y0 is not None else min(ys), (y1 if y1 is not None else max(ys)) + 1):
        r = ""
        for x in range(x0 if x0 is not None else min(xs), (x1 if x1 is not None else max(xs)) + 1):
            k = L.at.get((x, y))
            if not k: r += "p" if (x, y) in pol else "."; continue
            n, _, _, d, kw, _ = L.e[k]; g = G.get(n, "p" if n in REACH else n[0].upper()); r += g[d] if isinstance(g, dict) else g
        print(f"{y:5} {r}")

def dark(L, stand=()):
    """says which electric pieces of a drawing no pole of it (or of `stand`) covers"""
    R = {"small-electric-pole": 2, "medium-electric-pole": 3, "substation": 9, "big-electric-pole": 2}
    P = [(e[1], e[2], R[e[0]]) for e in L.e.values() if e[0] in REACH] + [(x, y, R[n]) for n, x, y in stand]
    bad = [(e[0], e[1], e[2]) for e in L.e.values() if CAT.is_electric(e[0]) and not any(abs(c[0] - x) <= r and abs(c[1] - y) <= r for c in e[5] for x, y, r in P)]
    if bad: print("   DARK in", L.name, bad[:12])
    return bad
