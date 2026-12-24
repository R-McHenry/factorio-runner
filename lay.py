"""Drawing by hand: every piece at its cell, checked against the ground and against what earlier stages stand on.
A piece's cell is the game's position rounded down (a 3x3: its middle, a 2x2: its lower right cell). An inserter faces the side it takes from."""
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
from fk.api import read_terrain, Catalog, read_layout
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
CAT = Catalog.load(); G = read_terrain(os.path.join(HERE, "ground.txt"))
WET = set(G.blocking()); CLIFF = {(x + a, y + b) for x, y in G.cliffs for a in (0, 1) for b in (0, 1)}
WORLD = {}          # cell -> (stage, piece)
POLES = []          # (x, y, kind)
CONS = []           # things that want power: (cells, name)
POWERED = {"assembling-machine-1", "assembling-machine-2", "assembling-machine-3", "inserter", "long-handed-inserter", "fast-inserter", "bulk-inserter", "lab", "roboport", "agricultural-tower", "electric-mining-drill", "chemical-plant", "pumpjack", "electric-furnace", "beacon", "radar", "rocket-silo", "steam-turbine", "solar-panel", "accumulator", "small-lamp"}
FILL = set()        # landfilled cells
FUTURE = set()      # cells that some later drawing wants: no pole goes there (filled by a first run of make.py without poles)
DRY = bool(os.environ.get('LAY_DRY'))
def rot(name, d):
    w, h = CAT.size(name)
    return (h, w) if d in ("E", "W") and w != h else (w, h)
def cells(name, x, y, d=None):
    w, h = rot(name, d)
    x0 = x - w // 2; y0 = y - h // 2
    return [(x0 + i, y0 + j) for i in range(w) for j in range(h)]
def filt(*names): return dict(use_filters=True, filters=[dict(index=i + 1, name=n, quality="normal", comparator="=") for i, n in enumerate(names)])
def notfilt(*names): return dict(filter_mode="blacklist", **filt(*names))
def ask(**kv): return dict(request_filters=dict(sections=[dict(index=1, filters=[dict(index=i + 1, name=k.replace("_", "-"), quality="normal", comparator="=", count=v) for i, (k, v) in enumerate(kv.items())])]))
def when(item, op, n): return dict(connect_to_logistic_network=True, logistic_condition=dict(comparator=op, constant=n, first_signal=dict(name=item, type="item")))
class Lay:
    def __init__(self, name): self.name, self.rows, self.mine, self.n, self.bad = name, [], [], 0, []
    def put(self, name, x, y, d=None, over=False, **a):
        for c in cells(name, x, y, d):
            if c in WET and c not in FILL and name != "offshore-pump": self.bad.append((name, x, y, "wet", c))
            if c in CLIFF: self.bad.append((name, x, y, "cliff", c))
            if c in WORLD and not over: self.bad.append((name, x, y, "on", WORLD[c]))
            WORLD[c] = (self.name, name, x, y)
        k = f"{self.name}{self.n}"; self.n += 1
        s = f"e {k} {name} {x},{y}" + (f" {d}" if d and d != "N" else "")
        for q, v in a.items(): s += f" {q}=" + (v if isinstance(v, str) else "true" if v is True else "false" if v is False else str(v) if isinstance(v, (int, float)) else "'" + json.dumps(v, separators=(",", ":")) + "'")
        self.rows.append(s); self.mine.append((name, x, y, d))
        if name.endswith("electric-pole") or name == "substation": POLES.append((x, y, name))
        elif name in POWERED: CONS.append((frozenset(cells(name, x, y, d)), name))
        return k
    def belt(self, *pts, kind="transport-belt", last=None, over=False):
        """A belt through corner points; its last tile faces `last` (default: on as it came)."""
        path = [pts[0]]
        for a, b in zip(pts, pts[1:]):
            dx = (b[0] > a[0]) - (b[0] < a[0]); dy = (b[1] > a[1]) - (b[1] < a[1]); assert not (dx and dy), (a, b)
            while path[-1] != b: path.append((path[-1][0] + dx, path[-1][1] + dy))
        D = {(1, 0): "E", (-1, 0): "W", (0, 1): "S", (0, -1): "N"}
        for i, p in enumerate(path):
            q = path[i + 1] if i + 1 < len(path) else None
            d = D[(q[0] - p[0], q[1] - p[1])] if q else (last or D[(p[0] - path[i - 1][0], p[1] - path[i - 1][1])])
            self.put(kind, *p, d, over=over)
    def poles(self, kind="medium-electric-pole", near=None, off=()):
        """Poles for everything unpowered so far, each within a wire of one that stands (lua/wireup.lua pulls the wires)."""
        f = os.path.join(HERE, "built", self.name + ".fkp")      # what already stands in a save keeps the poles it was built with
        if os.path.exists(f):
            for q in open(f):
                w = q.split()
                if q.startswith("e ") and w[2].endswith("electric-pole"):
                    c = tuple(map(int, w[3].split(",")))
                    if WORLD.get(c) != (self.name, w[2], *c): self.put(w[2], *c)
            return 0
        if DRY: return 0
        R, W = {"medium-electric-pole": (3, 9), "small-electric-pole": (2, 7.5)}[kind]
        reach = {"medium-electric-pole": (3, 9), "small-electric-pole": (2, 7.5), "big-electric-pole": (1, 30), "substation": (8, 18)}
        lit = lambda cs: any(abs(x - px) <= reach[k][0] and abs(y - py) <= reach[k][0] for x, y in cs for px, py, k in POLES)
        need = [c for c, n in CONS if not lit(c)]; made = 0
        free = lambda c: c not in WORLD and (c not in WET or c in FILL) and c not in CLIFF and c not in off and c not in FUTURE
        while need:
            cand = {}
            for cs in need:
                for x, y in cs:
                    for i in range(-R, R + 1):
                        for j in range(-R, R + 1):
                            if free((x + i, y + j)): cand.setdefault((x + i, y + j), set()).add(id(cs))
            if not cand: self.bad.append(("pole", "no room for", sorted(need[0])[0])); break
            def dist(c): return min(((c[0] - px) ** 2 + (c[1] - py) ** 2) ** .5 - min(W, reach[k][1]) for px, py, k in POLES)
            ok = [c for c in cand if dist(c) <= 0]
            if ok: best = max(ok, key=lambda c: (len(cand[c]), dist(c), c))
            else:
                goal = min(cand, key=lambda c: (dist(c), c)); near_ = min(POLES, key=lambda p: (p[0] - goal[0]) ** 2 + (p[1] - goal[1]) ** 2)
                # one pole towards it
                w = min(W, reach[near_[2]][1]); opts = [(near_[0] + i, near_[1] + j) for i in range(-9, 10) for j in range(-9, 10) if i * i + j * j <= w * w and free((near_[0] + i, near_[1] + j))]
                best = min(opts, key=lambda c: (c[0] - goal[0]) ** 2 + (c[1] - goal[1]) ** 2)
                if (best[0] - goal[0]) ** 2 + (best[1] - goal[1]) ** 2 >= (near_[0] - goal[0]) ** 2 + (near_[1] - goal[1]) ** 2: self.bad.append(("pole", "no way to", goal)); break
            self.put(kind, *best); made += 1; need = [c for c in need if not lit(c)]
        return made
    def split(self, name, kind, x, y):
        """The machine of that kind on that cell goes into a layout of its own, so that it can be pasted when its turn comes."""
        i = next(i for i, m in enumerate(self.mine) if m[:3] == (kind, x, y)); o = Lay(name)
        o.rows = [self.rows[i]]; o.mine = [self.mine[i]]; del self.rows[i], self.mine[i]; o.save()
    def save(self):
        if DRY: return
        open(os.path.join(OUT, self.name + ".fkp"), "w").write(f"fkp 3 {self.name}\n" + "\n".join(self.rows) + "\n")
        b = {}
        for n, *_ in self.mine: b[n] = b.get(n, 0) + 1
        print(self.name, " ".join(f"{k}={v}" for k, v in sorted(b.items())))
        for q in self.bad[:12]: print("   BAD", *q)
def adopt(path, stage):
    """A layout the toolkit compiled, taken into the world."""
    l = read_layout(path)
    for e in l.entities.values():
        x, y = l.xy(e); d = "NESW"[(l.dir(e) or 0) // 4]
        for c in l.cells(CAT, e): WORLD[tuple(c)] = (stage, e.name, x, y)
        if e.name.endswith("electric-pole"): POLES.append((x, y, e.name))
        elif e.name in POWERED: CONS.append((frozenset(map(tuple, l.cells(CAT, e))), e.name))

def first_pass():
    """Runs the drawing script once without poles and keeps every cell it uses."""
    global FUTURE
    if DRY:
        import atexit; atexit.register(lambda: print("CELLS" + json.dumps([list(c) for c, w in WORLD.items()])))
    else:
        import subprocess
        o = subprocess.run([sys.executable, os.path.abspath(sys.argv[0])], env={**os.environ, "LAY_DRY": "1"}, capture_output=True, text=True, cwd=HERE); assert o.returncode == 0, o.stderr
        FUTURE |= {tuple(c) for c in json.loads(o.stdout.split("CELLS")[1])}
