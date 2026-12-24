"""world.py: the drawing board of run 20. One World holds every cell taken by every layer; a layer is
written as one .fkp. Poles are wired here (a pasted pole gets exactly the wires its file lists), and a
layer carries the standing poles it hooks on to."""
import json, os, math, shlex
from collections import defaultdict
H = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(H, "layouts"); os.makedirs(OUT, exist_ok=True)
os.environ.setdefault("FK_PACK", "base-game")
CAT = {e["name"]: e for e in json.load(open(H + "/pack/catalog.json"))["entities"]}
D = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
OPP = {"N": "S", "S": "N", "E": "W", "W": "E"}
POLE = {"small-electric-pole": (2, 7.5), "medium-electric-pole": (3, 9), "big-electric-pole": (1, 30), "substation": (8, 18)}
UG = {"transport-belt": ("underground-belt", "splitter", 5), "fast-transport-belt": ("fast-underground-belt", "fast-splitter", 7)}
def size(n, d="N"):
    e = CAT[n]; w, h = e["tile_width"], e["tile_height"]
    return (h, w) if d in ("E", "W") else (w, h)
def foot(n, x, y, d="N"):
    """cells of n at origin cell x,y: odd sizes centre on it, even ones have it as their higher cell (turned by d)"""
    e = CAT[n]; w, h = e["tile_width"], e["tile_height"]
    xs = range(-(w // 2), w - w // 2); ys = range(-(h // 2), h - h // 2)
    out = []
    for a in xs:
        for b in ys:
            q = {"N": (a, b), "E": (-b, a), "S": (-a, -b), "W": (b, -a)}[d or "N"]
            out.append((x + q[0], y + q[1]))
    return out
def electric(n):
    s = (CAT[n].get("energy") or {}).get("source"); return s == "electric" and n not in POLE
class World:
    def __init__(self):
        self.occ = {}; self.poles = {}; self.layers = {}; self.soft = set(); self.done = {'kit'}
    def layer(self, name): l = Layer(self, name); self.layers[name] = l; return l
    def free(self, c): return c not in self.occ
W = World()
class Layer:
    def __init__(self, w, name): self.w, self.name, self.e, self.n, self.wires, self.pin = w, name, {}, 0, [], {}
    def put(self, n, x, y, d="N", key=None, force=False, **a):
        for c in foot(n, x, y, d):
            if c in self.w.occ and self.w.occ[c][0] in ("transport-belt",) and n in ("splitter",) and self.w.occ[c][3] == d and c == foot(n, x, y, d)[-1 if False else 0] and False: continue
            if c in self.w.occ and not force: raise SystemExit(f"{self.name}: {n} at {x},{y} {d}: {c} is {self.w.occ[c]}")
        self.n += 1; key = key or f"{self.name}/{self.n}"
        for c in foot(n, x, y, d): self.w.occ[c] = (n, x, y, d, self.name)
        self.e[key] = (n, x, y, d, a)
        if n in POLE: self.w.poles[(x, y)] = (n, key, self.name)
        return key
    # -- belts ---------------------------------------------------------------------------------
    def path(self, pts, belt="transport-belt", last=None, skip_first=False, hop=True):
        """belts along the corners pts, hopping underground over what is in the way; last: the last cell's direction"""
        cells = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            if dx and dy: raise SystemExit(f"{self.name}: a slanted path {x0,y0} {x1,y1}")
            x, y = x0, y0
            while (x, y) != (x1, y1): cells.append((x, y)); x += dx; y += dy
        cells.append(tuple(pts[-1]))
        if len(cells) == 1: dirs = [last]
        else:
            inv = {v: k for k, v in D.items()}
            dirs = [inv[(b[0] - a[0], b[1] - a[1])] for a, b in zip(cells, cells[1:])]; dirs.append(last or dirs[-1])
        ug, _, reach = UG[belt]; i = 1 if skip_first else 0; n = len(cells)
        while i < n:
            c = cells[i]
            if not self.w.free(c): raise SystemExit(f"{self.name}: belt at {c} meets {self.w.occ[c]}")
            j = i + 1
            if j < n and not self.w.free(cells[j]):
                if not hop: raise SystemExit(f"{self.name}: belt at {cells[j]} meets {self.w.occ[cells[j]]}")
                while j < n and not (self.w.free(cells[j]) and (j == n - 1 or self.w.free(cells[j + 1]))) and j - i <= reach: j += 1
                if j >= n or j - i > reach or len(set(dirs[i:j])) > 1 or dirs[i] != dirs[j - 1]:
                    raise SystemExit(f"{self.name}: no hop from {c} to {cells[min(j,n-1)]} over {self.w.occ.get(cells[i+1])}")
                if i and dirs[i - 1] != dirs[i]: raise SystemExit(f"{self.name}: a hop straight after the corner at {c} loses a lane")
                self.put(ug, *c, dirs[i], ug="in"); self.put(ug, *cells[j], dirs[i], ug="out")
                if dirs[j] != dirs[i]: raise SystemExit(f"{self.name}: a corner right after the hop at {cells[j]}")
                i = j + 1; continue
            self.put(belt, *c, dirs[i]); i += 1
    # -- poles ---------------------------------------------------------------------------------
    def uncovered(self):
        out = []
        for k, (n, x, y, d, a) in self.e.items():
            if electric(n) and not any(self._sup(p, v[0], n, x, y, d) for p, v in self.w.poles.items() if abs(p[0] - x) < 14 and abs(p[1] - y) < 14): out.append(k)
        return out
    @staticmethod
    def _sup(p, kind, n, x, y, d):
        r = POLE[kind][0]
        if kind == "substation": return any(p[0] - 9 <= c[0] <= p[0] + 8 and p[1] - 9 <= c[1] <= p[1] + 8 for c in foot(n, x, y, d))
        return any(abs(c[0] - p[0]) <= r and abs(c[1] - p[1]) <= r for c in foot(n, x, y, d))
    def cover(self, kind="medium-electric-pole", keep=()):
        """greedy poles for what no pole reaches, then a chain so that all hang together"""
        r = POLE[kind][0]; keep = set(keep); want = {}
        for k in self.uncovered():
            n, x, y, d, a = self.e[k]; s = set()
            for cx, cy in foot(n, x, y, d):
                for i in range(-r, r + 1):
                    for j in range(-r, r + 1): s.add((cx + i, cy + j))
            want[k] = {c for c in s if self.w.free(c) and c not in keep and c not in HARD and c not in self.w.soft}
            if not want[k]: print(f"  {self.name}: NO SPOT for a pole near {n} {x},{y}"); 
        score = defaultdict(set)
        for k, s in want.items():
            for c in s: score[c].add(k)
        while any(score.values()):
            near = list(self.w.poles)
            def val(c):
                m = min((math.dist(c, p) for p in near if abs(p[0] - c[0]) < 40), default=99)
                return (len(score[c]), -abs(m - POLE[kind][1] + .5) if m <= POLE[kind][1] else -m)
            b = max(score, key=val); got = set(score[b]); self.put(kind, *b)
            for c in list(score):
                score[c] -= got
                if not score[c]: del score[c]
        self.link(kind)
    def link(self, kind="medium-electric-pole"):
        """wire every pole of this layer into one net with what stands, laying poles across gaps"""
        P = self.w.poles; mine = [p for p, v in P.items() if v[2] == self.name]; top = {}
        others = [p for p, v in P.items() if v[2] != self.name]
        def root(p):
            while top.setdefault(p, p) != p: p = top[p]
            return p
        for a, b in zip(others, others[1:]): top[root(a)] = root(b)
        def reach(a, b): return min(POLE[P[a][0]][1], POLE[P[b][0]][1])
        def join(a, b): self.wires.append((a, b)); top[root(a)] = root(b)
        E = sorted((math.dist(a, b), a, b) for i, a in enumerate(mine) for b in mine[i + 1:] + others if abs(a[0] - b[0]) < 31 and abs(a[1] - b[1]) < 31)
        for dd, a, b in E:
            if dd <= reach(a, b) + 1e-9 and root(a) != root(b): join(a, b)
        guard = 0
        while mine and len({root(p) for p in mine + others}) > 1 and guard < 200:
            guard += 1; allp = mine + others; main = root(others[0]) if others else root(mine[0]); best = None
            for a in allp:
                if root(a) == main: continue
                for b in allp:
                    if root(b) == main:
                        d = math.dist(a, b)
                        if best is None or d < best[0]: best = (d, a, b)
            d, a, b = best; R = POLE[kind][1]
            if d <= reach(a, b) + 1e-9: join(a, b); continue
            # one step from b towards a
            c = None
            for x in range(int(b[0] - R) - 1, int(b[0] + R) + 2):
                for y in range(int(b[1] - R) - 1, int(b[1] + R) + 2):
                    if not self.w.free((x, y)) or (x, y) in HARD or (x, y) in self.w.soft or math.dist((x, y), b) > min(R, POLE[P[b][0]][1]): continue
                    v = math.dist((x, y), a)
                    if c is None or v < c[0]: c = (v, (x, y))
            if c is None or c[0] >= d: print(f"  {self.name}: cannot chain {b} to {a}"); break
            self.put(kind, *c[1]); mine.append(c[1]); join(c[1], b)
            if math.dist(c[1], a) <= reach(c[1], a): join(c[1], a)
        # a few loops: any two of mine or a standing one well within reach keep a second wire
        seen = {k for k in self.w.layers}
        if others and mine and guard >= 200: print(f"  {self.name}: poles not joined")
    def write(self, name=None):
        self.link()
        P = self.w.poles; ents = dict(self.e); hooks = []
        for a, b in list(self.wires):               # a standing pole is never in the file (a pasted pole keeps only the wires its file lists): hook.lua strings those
            if P[a][1] not in ents or P[b][1] not in ents: hooks.append((a, b)); self.wires.remove((a, b))
        hooks = list(dict.fromkeys(hooks))
        have = {q for h in hooks for q in h}; extra = 0      # some more ways in, so that one lost pole does not cut the layer off
        for p in [p for p, v in P.items() if v[2] == self.name]:
            for q, v in P.items():
                if v[2] != self.name and extra < 3 and p not in have and q not in have and math.dist(p, q) <= min(POLE[P[p][0]][1], POLE[v[0]][1]) and v[2] in self.w.done: hooks.append((p, q)); have |= {p, q}; extra += 1
        self.w.done.add(self.name)
        open(os.path.join(OUT, (name or self.name) + ".hook"), "w").write(" ".join(f"{a[0]},{a[1]}:{b[0]},{b[1]}" for a, b in hooks))
        ks = {k: f"b/{i+1}" for i, k in enumerate(ents)}
        L = [f"fkp 3 {name or self.name}", "inst b literal origin 0,0 rot 0"]
        def key(p): return ks[P[p][1]]
        end = lambda q: ks[q.split(".")[0]] + ("." + q.split(".")[1] if "." in q else "")
        nat = lambda s: int(s.split("/")[1])
        ws = sorted({tuple(sorted((key(a), key(b)), key=nat)) for a, b in self.wires}, key=lambda t: (nat(t[0]), nat(t[1])))
        L += [f"w 0 copper {a} {b}" for a, b in ws]
        L += [f"w {i+1} {col} {end(a)} {end(b)}" for i, (a, b, col) in enumerate(self.__dict__.get("sig", []))]
        for k, (n, x, y, d, a) in ents.items():
            s = f"e {ks[k]} {n} {x},{y}" + ("" if d == "N" else f" {d}")
            for q in sorted(a):
                v = a[q]; v = v if isinstance(v, str) else json.dumps(v, separators=(",", ":"))
                s += f" {q}=" + (shlex.quote(v) if any(ch in v for ch in " \"'\\#{}[]") else v)
            L.append(s)
        p = os.path.join(OUT, (name or self.name) + ".fkp"); open(p, "w").write("\n".join(L) + "\n")
        ex = [f"{a}-{b}" for a, b in hooks for q in (a, b) if P[q][2] != self.name and P[q][2] not in self.w.done]
        if ex: print(f"  {self.name} HOOKS ON WHAT IS NOT WRITTEN YET:", *ex)
        un = self.uncovered()
        if un: print(f"  {self.name}: {len(un)} without power, e.g.", [self.e[k][:3] for k in un[:4]])
        cnt = defaultdict(int)
        for n, *_ in self.e.values(): cnt[n] += 1
        print(f"{self.name}: " + ", ".join(f"{n} {c}" for n, c in sorted(cnt.items(), key=lambda t: -t[1])))
        return cnt
def tap(l, lane, x, up=None, belt="transport-belt", side=None, prio=False):
    """a splitter on the east-running bus lane at column x; its spare output leaves on the free row beside the lane, at x+1. -> (x+1, free row).
    What stands of the lane at x is swapped: call before the lane is drawn there, or it is taken over"""
    side = side if side is not None else SPARE[lane]; y = lane + side; an = max(lane, y)
    o = W.occ.get((x, lane))
    if o:                                   # the lane stands: its belt there is swapped for the splitter in place
        if o[0] != belt or o[3] != "E": raise SystemExit(f"{l.name}: tap at {x},{lane}: {o}")
        del W.occ[(x, lane)]
    a = {"output_priority": "left" if side < 0 else "right"} if prio else {}
    l.put(UG[belt][1], x, an, "E", **a); return x + 1, y
def south(t, y):
    """from a tap on a lane's north side round to the south: the column is one further east, and goes down to y"""
    x, r = t; return [(x, r), (x, r - 1), (x + 1, r - 1), (x + 1, y)]
# the bus: lane rows, and the free row a tap leaves by
CU1, CU2, FE1, FE2, GC, ST, PL, RC = 25, 26, 29, 30, 33, 34, 37, 38
SPARE = {25: -1, 26: 1, 29: -1, 30: 1, 33: -1, 34: 1, 37: -1, 38: 1}
# -- helpers for attributes -------------------------------------------------------------------------
def want(**items):
    return {"request_filters": {"sections": [{"index": 1, "filters": [{"index": i + 1, "name": k.replace("_", "-"), "quality": "normal", "comparator": "=", "count": v} for i, (k, v) in enumerate(items.items())]}]}}
def below(item, n):
    """a hand that works while the robots' stock of item is under n"""
    return {"connect_to_logistic_network": True, "logistic_condition": {"first_signal": {"type": "item", "name": item}, "comparator": "<", "constant": n}}
def filt(*items): return {"use_filters": True, "filters": [{"index": i + 1, "name": k, "quality": "normal", "comparator": "="} for i, k in enumerate(items)]}
# -- the ground -------------------------------------------------------------------------------------
import sys
sys.path.insert(0, os.path.dirname(H))
from fk.api import read_terrain
GROUND = read_terrain(H + "/ground.txt")
HARD = set(GROUND.blocking()) | set(GROUND.cliffs)
ORE = GROUND.resources
WELLS = [(6, -10), (11, -10), (16, -10)]
def kit():
    k = W.layer("kit")
    k.put("roboport", 8, 8)
    for x, y in ((8, 15), (12, 15), (16, 15), (8, 19), (12, 19), (16, 19)): k.put("solar-panel", x, y)
    for x, y in ((21, 15), (21, 19)): k.put("accumulator", x, y)
    for x, y in ((8, 11), (10, 14), (14, 14), (10, 18), (14, 18), (21, 13), (21, 17)): k.put("medium-electric-pole", x, y)
    for x, y in ((2, 8), (3, 8), (4, 8), (2, 9), (3, 9), (4, 9)): k.put("storage-chest", x, y)
    for wx, wy in WELLS:
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): W.soft.add((wx + a, wy + b))
    return k

_INV = "N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW".split()
def take(raw, name=None, only=None):
    """what the router made (layouts/RAW.fkp) as a layer of the board, its attributes and signal wires with it"""
    from fk.api import read_layout
    lay = read_layout(os.path.join(OUT, raw + ".fkp")); l = W.layer(name or raw.replace("_raw", "")); l.sig = []
    for k, e in lay.entities.items():
        if only and not only(k, e): continue
        x, y = lay.xy(e); d = _INV[lay.dir(e) or 0]
        a = {q: v for q, v in dict(e.attrs).items() if q not in ("net", "own", "host", "power", "patch", "seed")}
        l.put(e.name, x, y, d, key=k, **a)
    l.sig = [(w.a, w.b, w.colour) for w in lay.wires if w.colour != "copper" and w.a.split(".")[0] in l.e and w.b.split(".")[0] in l.e]
    return l
