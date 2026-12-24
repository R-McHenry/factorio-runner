"""Layout generator for the rocket speedrun: entities placed by hand coordinates, checked for overlap, written as .fkp.

A World holds everything placed; every entity belongs to a stage, and each stage is written to out/STAGE.fkp together with all
poles of the stages before it (a pasted pole gets just the wires its file lists)."""
import os, sys, json, math, heapq
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]
OUT = os.path.join(HERE, "out"); os.makedirs(OUT, exist_ok=True)
N, E, S, W = 0, 1, 2, 3
DV = {N: (0, -1), E: (1, 0), S: (0, 1), W: (-1, 0)}; DN = "NESW"
from fk.api import Catalog
CAT = Catalog.load(); _sz = {}
def size(n):
    if n not in _sz: _sz[n] = tuple(CAT.size(n))
    return _sz[n]
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 30}
SUPPLY = {"small-electric-pole": 2, "medium-electric-pole": 3}
NOPOWER = {"transport-belt", "underground-belt", "splitter", "pipe", "pipe-to-ground", "stone-furnace", "steel-furnace", "burner-mining-drill", "wooden-chest", "iron-chest", "steel-chest",
           "storage-chest", "requester-chest", "passive-provider-chest", "active-provider-chest", "storage-tank", "offshore-pump", "nuclear-reactor", "boiler", "heat-exchanger", "heat-pipe", "steam-turbine",
           "small-electric-pole", "medium-electric-pole", "gun-turret", "fast-transport-belt", "burner-inserter", "stone-wall", "solar-panel", "accumulator"}
class Ent:
    __slots__ = "id name x y w h d attrs stage".split()
    def cells(s): return [(s.x + i, s.y + j) for i in range(s.w) for j in range(s.h)]
class World:
    def __init__(s): s.ents = []; s.grid = {}; s.stage = "s0"; s.stages = []; s.blocked = set(); s.wires = []; s.polewires = []; s.nopole = set()
    def begin(s, stage): s.stage = stage; s.stages.append(stage) if stage not in s.stages else None
    def add(s, name, x, y, d=0, **a):
        """x, y: the top left cell. d: direction."""
        w, h = size(name)
        if d in (E, W) and w != h: w, h = h, w
        e = Ent(); s.n = getattr(s, "n", -1) + 1; e.id = s.n; e.name, e.x, e.y, e.w, e.h, e.d, e.attrs, e.stage = name, x, y, w, h, d, a, s.stage
        for c in e.cells():
            if c in s.grid: o = s.grid[c]; raise ValueError(f"overlap at {c}: {name} on {o.name} ({o.stage}) @{o.x},{o.y}")
            if c in s.blocked: raise ValueError(f"blocked ground at {c}: {name}")
        for c in e.cells(): s.grid[c] = e
        s.ents.append(e); return e
    def mid(s, name, cx, cy, d=0, **a):
        w, h = size(name)
        if d in (E, W): w, h = h, w
        return s.add(name, cx - w // 2, cy - h // 2, d, **a)
    def anc(s, name, ax, ay, d=0, **a):
        """As add, by the toolkit's anchor cell (what a plan's @x,y names)."""
        w, h = size(name); cs = [(i - w // 2, j - h // 2) for i in range(w) for j in range(h)]
        for _ in range(d): cs = [(-q, p) for p, q in cs]
        return s.add(name, ax + min(p for p, _ in cs), ay + min(q for _, q in cs), d, **a)
    def pipe(s, pts):
        """Plain pipes along pts."""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            n = max(abs(x1 - x0), abs(y1 - y0))
            for i in range(n + 1):
                c = (x0 + (x1 - x0) * i // max(n, 1), y0 + (y1 - y0) * i // max(n, 1))
                if c in s.grid and s.grid[c].name == "pipe": continue
                s.add("pipe", *c)
    def drop(s, e): s.ents.remove(e); [s.grid.pop(c) for c in e.cells()]
    def free(s, c): return c not in s.grid and c not in s.blocked
    def hand(s, x, y, frm, kind="inserter", filt=None, cond=None, **a):
        """An inserter at x, y that picks from side `frm`. cond=(item, n): works while the network holds fewer than n."""
        if filt:
            fs = filt if isinstance(filt, (list, tuple)) else [filt]
            a["use_filters"] = "true"; a["filters"] = json.dumps([{"comparator": "=", "index": i + 1, "name": f, "quality": "normal"} for i, f in enumerate(fs)], separators=(",", ":"))
        if cond:
            a["connect_to_logistic_network"] = "true"; a["logistic_condition"] = json.dumps({"comparator": cond[2] if len(cond) > 2 else "<", "constant": cond[1], "first_signal": {"name": cond[0], "type": "item"}}, separators=(",", ":"))
        return s.add(kind, x, y, frm, **a)
    def req(s, x, y, **items):
        f = [{"comparator": "=", "count": n, "index": i + 1, "name": k.replace("_", "-"), "quality": "normal"} for i, (k, n) in enumerate(items.items())]
        return s.add("requester-chest", x, y, 0, request_filters=json.dumps({"sections": [{"filters": f, "index": 1}]}, separators=(",", ":")))
    def run(s, pts, end=None, belt="transport-belt", under=None, start=None):
        """A belt along the polyline pts; what already stands on a straight piece is tunnelled under. `end`: direction of the last belt (default: as the last leg)."""
        cells = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0); assert dx == 0 or dy == 0, (x0, y0, x1, y1)
            d = {(0, -1): N, (1, 0): E, (0, 1): S, (-1, 0): W}[dx, dy]
            x, y = x0, y0
            while (x, y) != (x1, y1): cells.append([x, y, d]); x += dx; y += dy
        cells.append([*pts[-1], end if end is not None else cells[-1][2]])
        i = 0; out = []
        busy = lambda c: not s.free((c[0], c[1]))
        while i < len(cells):
            x, y, d = cells[i]
            if busy(cells[i]): raise ValueError(f"belt starts or turns on {s.grid.get((x, y)) and s.grid[x, y].name} at {x, y}")
            if i + 1 < len(cells) and busy(cells[i + 1]):
                j = i + 1
                while j < len(cells) and (busy(cells[j]) or (j + 1 < len(cells) and busy(cells[j + 1]))): j += 1
                if j >= len(cells) or any(c[2] != d for c in cells[i:j]) or j - i > 5: raise ValueError(f"cannot tunnel from {x, y} over {cells[i + 1][:2]}..{cells[min(j, len(cells) - 1)][:2]} ({j - i})")
                # the entry must be reached straight on
                out.append((x, y, d, "in")); out.append((cells[j][0], cells[j][1], d, "out")); i = j + 1; continue
            out.append((x, y, d, None)); i += 1
        for x, y, d, u in out:
            if u: s.add("underground-belt", x, y, d, ug=u)
            else: s.add(belt, x, y, d)
        return out
    def tunnel(s, x, y, d, n):
        """An underground from x, y in direction d, n cells ahead comes out."""
        s.add("underground-belt", x, y, d, ug="in"); s.add("underground-belt", x + DV[d][0] * n, y + DV[d][1] * n, d, ug="out")
    def pipes(s, pts, sides=False):
        """Pipes along pts, underground wherever the next stretch allows (keeps apart from neighbours). Ends are always open pipes-to-ground."""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = {(0, -1): N, (1, 0): E, (0, 1): S, (-1, 0): W}[(x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)]; n = abs(x1 - x0) + abs(y1 - y0); at = lambda i: (x0 + DV[d][0] * i, y0 + DV[d][1] * i)
            i = 0; back = (d + 2) % 4
            while i < n:
                k = min(10, n - i)
                while k > 0 and not s.free(at(i + k)): k -= 1
                if k < 1: raise ValueError(f"pipe blocked near {at(i)}")
                if n - i - k == 1: k -= 1
                if s.free(at(i)): s.add("pipe-to-ground", *at(i), back)
                else: raise ValueError(f"pipe blocked at {at(i)} by {s.grid[at(i)].name}")
                s.add("pipe-to-ground", *at(i + k), d); i += k + 1
    # ---- poles
    def standing(s): q = set(s.stages[:s.stages.index(s.stage) + 1]); return [e for e in s.ents if e.name in SUPPLY and e.stage in q]
    def poles(s, kind="medium-electric-pole", only=None, avoid=(), power=()):
        """Poles for whatever of this stage no pole supplies yet, then one net with all poles there are."""
        r = SUPPLY[kind]; ps = s.standing(); avoid = set(avoid) | s.nopole
        def supplied(e): return any(e.x <= p.x + SUPPLY[p.name] and e.x + e.w - 1 >= p.x - SUPPLY[p.name] and e.y <= p.y + SUPPLY[p.name] and e.y + e.h - 1 >= p.y - SUPPLY[p.name] for p in ps)
        need = {e.id: e for e in s.ents if e.stage == s.stage and (e.name not in NOPOWER or e.name == "steam-turbine") and not supplied(e)}
        cov = {}
        for e in need.values():
            for x in range(e.x - r, e.x + e.w + r):
                for y in range(e.y - r, e.y + e.h + r):
                    if s.free((x, y)) and (x, y) not in avoid: cov.setdefault((x, y), set()).add(e.id)
        left = set(need); made = []
        pos = [(p.x, p.y, REACH[p.name]) for p in ps]
        while left:
            best = None
            for c, ids in cov.items():
                n = len(ids & left)
                if not n or not s.free(c): continue
                near = min((math.dist(c, p[:2]) for p in pos), default=0); k = (n + (1.5 if near <= REACH[kind] else 0), -near)
                if best is None or k > best[0]: best = (k, c)
            if best is None and kind == "small-electric-pole": print("  FALL", s.stage, [(need[i].name, need[i].x, need[i].y) for i in left][:3]) or s.join(kind, avoid); return made + s.poles("medium-electric-pole", None, avoid)
            if best is None: print("  NO POLE for", [(need[i].name, need[i].x, need[i].y) for i in left][:8]); break
            c = best[1]; made.append(s.add(kind, *c)); pos.append((*c, REACH[kind])); left -= cov[c]
        s.join(kind, avoid); return made
    def join(s, kind="medium-electric-pole", avoid=()):
        avoid = set(avoid) | s.nopole
        while True:
            ps = s.standing(); top = list(range(len(ps)))
            def root(i):
                while top[i] != i: i = top[i]
                return i
            for i, a in enumerate(ps):
                for j in range(i):
                    b = ps[j]
                    if abs(a.x - b.x) <= 9 and abs(a.y - b.y) <= 9 and math.dist((a.x, a.y), (b.x, b.y)) <= min(REACH[a.name], REACH[b.name]): top[root(i)] = root(j)
            groups = {}
            for i, p in enumerate(ps): groups.setdefault(root(i), []).append(p)
            if len(groups) <= 1: break
            main = groups.pop(root(0)); best = min(((math.dist((a.x, a.y), (b.x, b.y)) - min(REACH[a.name], REACH[kind]) , a.id, b.id, a, b) for g in groups.values() for a in g for b in main), key=lambda t: t[:3]); a, b = best[3], best[4]
            # step from a towards b
            R = min(REACH[a.name], REACH[kind]); R0 = int(R); cand = []
            for dx in range(-R0, R0 + 1):
                for dy in range(-R0, R0 + 1):
                    c = (a.x + dx, a.y + dy)
                    if math.hypot(dx, dy) <= R and s.free(c) and c not in avoid: cand.append((math.dist(c, (b.x, b.y)), c))
            c = min(cand)[1]
            if math.dist(c, (b.x, b.y)) >= math.dist((a.x, a.y), (b.x, b.y)): print("  POLES NOT JOINED near", a.x, a.y, b.x, b.y); break
            s.add(kind, *c)
    def wiring(s, before):
        """Copper wires that only ever grow: each stage's new poles join what stands by the shortest wires, no older wire is cut (a paste sets just the wires it lists, and a wire that waits for a pole not yet built carries nothing)."""
        have = []; top = {}; out = []
        def root(i):
            while top[i] != i: i = top[i]
            return i
        for st in before:
            new = [e for e in s.ents if e.stage == st and e.name in SUPPLY]
            for e in new: top[e.id] = e.id
            have += new; ed = []
            for a in new:
                for b in have:
                    if b is not a:
                        d = math.dist((a.x, a.y), (b.x, b.y))
                        if d <= min(REACH[a.name], REACH[b.name]): ed.append((d, a.id, b.id))
            for d, a, b in sorted(ed):
                if root(a) != root(b): top[root(a)] = root(b); out.append((a, b))
        return out
    # ---- writing
    def anchor(s, e):
        w, h = size(e.name); cs = [(i - w // 2, j - h // 2) for i in range(w) for j in range(h)]
        for _ in range(e.d): cs = [(-b, a) for a, b in cs]
        return (e.x - min(a for a, _ in cs), e.y - min(b for _, b in cs))
    def write(s, name, stages=None, skip=(), nopoles=(), split=None):
        stages = [stages] if isinstance(stages, str) else (stages or [name]); before = s.stages[:max(s.stages.index(q) for q in stages) + 1]
        lines = []; ids = {}
        for e in s.ents:
            mine = e.stage in stages
            if not mine and not (e.name in SUPPLY and e.stage in before): continue
            if e.name in skip or (not mine and (e.x, e.y) in nopoles): continue
            x, y = s.anchor(e); ids[e.id] = f"s/m{len(ids)}"      # numbered in the file, so that an edit elsewhere leaves it (and the checkpoints) alone
            t = f"e {ids[e.id]} {e.name} {x},{y}" + (f" {DN[e.d]}" if e.d else "") + "".join(f" {k}='{v}'" if '"' in str(v) else f" {k}={v}" for k, v in e.attrs.items())
            if split and e.name in SUPPLY and split(e): t += " power=port"
            lines.append(t)
        for a, b, col in s.wires:
            if a.id in ids and b.id in ids: lines.insert(0, f"w sig {col} {ids[a.id]} {ids[b.id]}")
        from fk.layout import text
        from fk.api import write_layout
        lay = text.loads(f"fkp 3 {name}\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + ("net sig\n" if s.wires else "") + "\n".join(lines) + "\n"); write_layout(lay, os.path.join(OUT, name + ".fkp"), catalog=CAT)
        if not split:
            f = os.path.join(OUT, name + ".fkp"); q = [l for l in open(f).read().split("\n") if not l.startswith("w 0 copper")]
            q[2:2] = [f"w 0 copper {ids[a]} {ids[b]}" for a, b in s.wiring(before) if a in ids and b in ids]; open(f, "w").write("\n".join(q))
        return len(lines)
    def count(s, stages=None):
        from collections import Counter
        return Counter(e.name for e in s.ents if stages is None or e.stage in stages)
    def show(s, x0, y0, x1, y1):
        ch = {"transport-belt": "^>v<", "underground-belt": "nuUc", "inserter": "i", "long-handed-inserter": "l", "fast-inserter": "f", "stone-furnace": "F", "pipe": "+", "pipe-to-ground": "=", "medium-electric-pole": "P", "small-electric-pole": "p", "splitter": "Y",
              "requester-chest": "R", "storage-chest": "C", "passive-provider-chest": "O", "electric-mining-drill": "D", "lab": "L"}
        for y in range(y0, y1 + 1):
            r = ""
            for x in range(x0, x1 + 1):
                e = s.grid.get((x, y))
                r += ("~" if (x, y) in s.blocked else ".") if e is None else (lambda c: c[e.d % len(c)])(ch.get(e.name, "A"))
            print(f"{y:4d} {r}")
