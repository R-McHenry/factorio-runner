"""b.py: a small drawing board. A Layer collects entities by cell (fk's origin-cell rule), refuses overlaps with
everything drawn before it in the Site, wires its poles to all poles in reach, and writes a .fkp the plans paste."""
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from fk.api import Catalog
CAT = Catalog.load()
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32, "substation": 18}
N, E, S, W = "N", "E", "S", "W"

def J(x): return "'" + json.dumps(x, separators=(",", ":")) + "'"
def filt(items, counts=True):
    if isinstance(items, dict):
        return [{"comparator": "=", "count": c, "index": i + 1, "name": n, "quality": "normal"} for i, (n, c) in enumerate(items.items())]
    return [{"comparator": "=", "index": i + 1, "name": n, "quality": "normal"} for i, n in enumerate(items)]
def req(**_): pass
def requests(items): return {"request_filters": J({"sections": [{"filters": filt(items), "index": 1}]})}
def filters(items): return {"filters": J(filt(items)), "use_filters": "true"}
def below(item, n, cmp="<"):
    return {"connect_to_logistic_network": "true", "logistic_condition": J({"comparator": cmp, "constant": n, "first_signal": {"name": item, "type": "item"}})}

class Site:
    def __init__(s): s.cells, s.poles, s.layers = {}, [], {}
    def layer(s, name): L = Layer(s, name); s.layers[name] = L; return L
    def free(s, x0, y0, x1, y1):
        for c in [c for c in s.cells if x0 <= c[0] <= x1 and y0 <= c[1] <= y1]: del s.cells[c]
        s.poles = [p for p in s.poles if not (x0 <= p[1] <= x1 and y0 <= p[2] <= y1)]

class Layer:
    def __init__(s, site, name): s.site, s.name, s.rows, s.newp, s.n, s.extra = site, name, [], [], 0, []
    def add(s, ent, x, y, d="N", **kw):
        w, h = CAT.size(ent)
        if d in "EW": w, h = h, w
        x0, y0 = x - w // 2, y - h // 2          # odd: the middle cell; even: the higher one
        for i in range(w):
            for j in range(h):
                c = (x0 + i, y0 + j)
                if c in s.site.cells: raise SystemExit(f"{s.name}: {ent} at {x},{y}: cell {c} is {s.site.cells[c]}")
                s.site.cells[c] = f"{ent}@{x},{y}"
        s.n += 1
        k = f"{s.name}{s.n}"
        a = " ".join(f"{a}={v}" for a, v in kw.items())
        s.rows.append(f"e {k} {ent} {x},{y}" + (f" {d}" if d != "N" else "") + (" " + a if a else ""))
        if ent in REACH: s.newp.append((k, x, y, ent, w)); 
        return k
    def pole(s, x, y, ent="medium-electric-pole"): return s.add(ent, x, y)
    def belt(s, pts, ent="transport-belt"):
        """pts: corner cells; the last leg's direction holds at the end"""
        for i in range(len(pts) - 1):
            (x, y), (u, v) = pts[i], pts[i + 1]
            dx, dy = (u > x) - (u < x), (v > y) - (v < y)
            d = {(1, 0): E, (-1, 0): W, (0, 1): S, (0, -1): N}[(dx, dy)]
            while (x, y) != (u, v): s.add(ent, x, y, d); x += dx; y += dy
        s.add(ent, x, y, d)
    def line(s, ent, x0, y0, x1, y1):
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        while True:
            s.add(ent, x0, y0)
            if (x0, y0) == (x1, y1): break
            x0 += dx; y0 += dy
    def pipe(s, x0, y0, x1, y1, ug=True):
        """a straight run of pipe; undergrounds (10 apart) where it is long. Both ends are open"""
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        if (dx, dy) == (0, 0): s.add("pipe", x0, y0); return
        n = max(abs(x1 - x0), abs(y1 - y0)) + 1
        back = {(1, 0): W, (-1, 0): E, (0, 1): N, (0, -1): S}[(dx, dy)]; fwd = {W: E, E: W, N: S, S: N}[back]
        i = 0
        if n == 1: s.add("pipe", x0, y0); return
        while i < n:
            if ug and n - i >= 4:
                g = min(11, n - i)
                s.add("pipe-to-ground", x0 + dx * i, y0 + dy * i, back)
                s.add("pipe-to-ground", x0 + dx * (i + g - 1), y0 + dy * (i + g - 1), fwd); i += g
            else: s.add("pipe", x0 + dx * i, y0 + dy * i); i += 1
    # -- blocks
    def quad(s, x, y, m, ask, asm="assembling-machine-1", chest="passive-provider-chest", hand="inserter", poles=True):
        """a requester in the middle, a machine on each side, two chests for what they make. m: {side: (recipe, limit)}"""
        A = {N: (0, -3), E: (3, 0), S: (0, 3), W: (-3, 0)}
        I = {N: (0, -1, S), E: (1, 0, W), S: (0, 1, N), W: (-1, 0, E)}
        O = {N: (-2, -3, E), E: (3, 2, N), S: (2, 3, W), W: (-3, -2, S)}
        s.add("requester-chest", x, y, **requests(ask))
        for k, (r, lim) in m.items():
            ax, ay = A[k]; s.add(asm, x + ax, y + ay, recipe=r)
            i = I[k]; s.add(hand, x + i[0], y + i[1], i[2])
            i = O[k]; s.add(hand, x + i[0], y + i[1], i[2], **below(r, lim))
        se, nw = chest if isinstance(chest, tuple) else (chest, chest)
        if E in m or S in m: s.add(se, x + 3, y + 3)
        if N in m or W in m: s.add(nw, x - 3, y - 3)
        if poles: s.pole(x - 2, y - 2); s.pole(x + 2, y + 2)
    def furnaces(s, x, y, m, ask, out, fuel="coal", ent="stone-furnace", chest="storage-chest"):
        """the same with four 2x2 furnaces. m: {side: (ore, product, limit)}; out: the two chests' items (NW, SE)"""
        A = {E: (3, 0), S: (0, 3), W: (-2, 1), N: (1, -2)}
        I = {N: (0, -1, S), E: (1, 0, W), S: (0, 1, N), W: (-1, 0, E)}
        O = {E: (2, 1, N), S: (1, 2, W), W: (-2, -1, S), N: (-1, -2, E)}
        s.add("requester-chest", x, y, **requests(ask))
        for k, (ore, made, lim) in m.items():
            s.add(ent, x + A[k][0], y + A[k][1])
            i = I[k]; s.add("inserter", x + i[0], y + i[1], i[2], **filters([ore, fuel]), **below(made, lim))   # a furnace fills its own slot: stop what feeds it
            i = O[k]; s.add("inserter", x + i[0], y + i[1], i[2], **below(made, lim))
        for (cx, cy), it in zip(((-2, -2), (2, 2)), out):
            s.add(chest, x + cx, y + cy, **(requests({it: 1}) if chest == "storage-chest" else {}))
        s.pole(x + 1, y + 1); s.pole(x - 3, y - 3)
    def write(s):
        def pos(p): return (p[1] + (0.5 if p[4] % 2 else 0), p[2] + (0.5 if p[4] % 2 else 0))
        old, new, wires, names = list(s.site.poles), list(s.newp), [], set()
        cand = []
        for i, a in enumerate(new):
            for b in old + new[:i]:
                d = math.dist(pos(a), pos(b))
                if d <= min(REACH[a[3]], REACH[b[3]]) + 1e-6: cand.append((d, a, b))
        cand.sort(key=lambda t: t[0])
        root, deg = {}, {}
        def find(k):
            while root.setdefault(k, k) != k: k = root[k]
            return k
        oldkeys = {p[0] for p in old}
        # the old poles are one net already where they were joined; treat them as one
        for p in old: root[p[0]] = "OLD"
        for d, a, b in cand:
            ra, rb = find(a[0]), find(b[0])
            if ra != rb or (deg.get(a[0], 0) < 3 and deg.get(b[0], 0) < 3 and (a[0], b[0]) not in wires):
                if ra == rb and d < 3: continue
                root[ra] = rb if rb == "OLD" else rb
                if ra == "OLD": root["OLD"] = "OLD"; root[rb] = "OLD"
                wires.append((a[0], b[0])); deg[a[0]] = deg.get(a[0], 0) + 1; deg[b[0]] = deg.get(b[0], 0) + 1
        lone = {find(p[0]) for p in new} - {find("OLD")} if old else set()
        if old and lone: print(f"  {s.name}: {len(lone)} pole groups NOT joined: " + ", ".join(f"{p[1]},{p[2]}" for p in new if find(p[0]) != find("OLD")))
        used = {k for w in wires for k in w}
        rows = list(s.rows) + [f"e {p[0]} {p[3]} {p[1]},{p[2]}" for p in old if p[0] in used]
        os.makedirs(OUT, exist_ok=True)
        with open(os.path.join(OUT, s.name + ".fkp"), "w") as f:
            f.write(f"fkp 3 {s.name}\n" + "\n".join(rows) + "\n" + "".join(f"w 0 copper {a} {b}\n" for a, b in wires))
        s.site.poles += new
        print(f"{s.name}: {s.n} entities, {len(wires)} wires")

# -- long roads: the cheapest way over free ground, few bends
import heapq
_G = None
def east():
    """the ground north-east, from 60,-330 (240 wide, 280 deep), asked of the untouched map: ~ lava, # cliff"""
    return [(x, y, c) for y, r in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "east.txt")).read().split("\n")) for x, c in enumerate(r) if c in "~#"]
def east2():
    """the ground east, from 110,-90 (211 wide, 131 deep), asked of the real map: ~ lava, # cliff"""
    return [(x, y, c) for y, r in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "east2.txt")).read().split("\n")) for x, c in enumerate(r) if c in "~#"]
def ground():
    """cells nothing stands on (lava, cliffs of every kind): asked of the game cell by cell on the map without rocks, from -130,-90"""
    global _G
    if _G is None:
        _G = {(x - 130, y - 90) for y, r in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "blocked.txt")).read().split("\n")) for x, c in enumerate(r) if c == "#"}
        for x in range(-12, 12):        # the kit's own cells were standing when it was asked
            for y in range(-28, -10): _G.discard((x, y))
        for x in range(-18, -14): _G -= {(x, -24), (x, -23)}
        # north of -90, for the tungsten: a second map, from -140,-290; the survey copy's own drills stood on the ore, so ore cells count as free
        _G |= {(x - 140, y - 290) for y, r in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "north.txt")).read().split("\n")) if y < 200 for x, c in enumerate(r) if c == "#"}
        # cliffs of the real game the survey copy no longer had (benches had blown them away)
        _G |= {tuple(map(int, l.split(","))) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "north2.txt")).read().split("\n") if l}
        _G |= {(x + 60, y - 330) for x, y, c in east() if y < 270 or c == "~"}
        # east of 110, for the second acid field: a fourth map, from 110,-90
        _G |= {(x + 110, y - 90) for x, y, c in east2()}
        # north-east of -330, for the great coal field: a third map, from 180,-450
        _G |= {(x + 180, y - 450) for y, r in enumerate(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "north3.txt")).read().split("\n")) for x, c in enumerate(r) if c in "~#"}
    return _G
def way(site, a, b, keep=(), bend=6, box=(-129, -249, 199, 129), first=None, fluid=False):
    """cells from a to b, both free, as corner points. keep: cells to stay off"""
    bad = ground(); keep = set(keep)
    ok = lambda c: box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3] and c not in bad and c not in site.cells and c not in keep
    for c in (a, b):
        if not ok(c): raise SystemExit(f"way: {c} is taken: {site.cells.get(c, 'ground')}")
    D = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    if fluid:       # stay off cells beside other pipes: they would join
        for c, e in site.cells.items():
            if e.startswith("pipe"): keep |= {(c[0] + i, c[1] + j) for i, j in D if (c[0] + i, c[1] + j) not in (a, b)}
    q = [(0, 0, a, d) for d in range(4) if first is None or d == first]; best, frm = {}, {}
    n = 0
    for x in q: best[(a, x[3])] = 0
    while q:
        f, _, c, d = heapq.heappop(q)
        if c == b:
            path = [c]; k = (c, d)
            while k in frm: k = frm[k]; path.append(k[0])
            path.reverse(); pts = [path[0]]
            for i in range(1, len(path) - 1):
                if (path[i][0] - path[i - 1][0], path[i][1] - path[i - 1][1]) != (path[i + 1][0] - path[i][0], path[i + 1][1] - path[i][1]): pts.append(path[i])
            return pts + [path[-1]]
        g0 = best[(c, d)]
        for e in range(4):
            if (e - d) % 4 == 2: continue
            m = (c[0] + D[e][0], c[1] + D[e][1])
            if not ok(m): continue
            g = g0 + 1 + (bend if e != d else 0)
            if g < best.get((m, e), 1e9):
                best[(m, e)] = g; frm[(m, e)] = (c, d); n += 1
                heapq.heappush(q, (g + abs(m[0] - b[0]) + abs(m[1] - b[1]), n, m, e))
    raise SystemExit(f"no way from {a} to {b}")
def road(L, pts, ent="transport-belt", end=None):
    """end: the way the last belt faces, where it must turn into a port"""
    L.belt(pts, ent)
    if end:
        w = L.rows[-1].split(); w = w[:4] + ([end] if end != "N" else []); L.rows[-1] = " ".join(w)
    return sum(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in zip(pts, pts[1:])) + 1
def main(L, pts):
    """a long pipe along corner points: pipes at the corners, undergrounds between"""
    for i, (p, q) in enumerate(zip(pts, pts[1:])):
        dx, dy = (q[0] > p[0]) - (q[0] < p[0]), (q[1] > p[1]) - (q[1] < p[1])
        L.add("pipe", *p)
        a, b = (p[0] + dx, p[1] + dy), (q[0] - dx, q[1] - dy)
        if a != q: L.pipe(*a, *b)
    L.add("pipe", *pts[-1])

# -- districts drawn as .fk and routed by the toolkit, taken into the same site
ALL = None
def district(site, name, box, research=(), pole="medium-electric-pole", inserters=("inserter", "long-handed-inserter", "fast-inserter"), tier="transport-belt", show=True):
    """fk/NAME.fk -> out/NAME.fkp: routed on the ground and round what the site holds, poles placed and joined to the site's"""
    import fk.api as A
    here = os.path.dirname(os.path.abspath(__file__))
    x0, y0, x1, y1 = box
    import hashlib
    off = frozenset(c for c in set(ground()) | set(site.cells) if x0 - 9 <= c[0] <= x1 + 9 and y0 - 9 <= c[1] <= y1 + 9)
    src = open(os.path.join(here, "fk", name + ".fk")).read() + open(os.path.join(here, "fk", "mine.fk")).read()
    h = hashlib.sha1((src + repr(sorted(off)) + repr((sorted(research), pole, inserters, tier))).encode()).hexdigest()
    hp = os.path.join(OUT, name + ".sha")
    if os.path.exists(hp) and open(hp).read() == h: print(f"{name}: as routed before"); return take(site, name)
    A.force(research=list(research))
    d = A.elaborate(os.path.join(here, "fk", name + ".fk")); t = A.asks(d)
    r = A.route(d, A.standing_layout(d), t, options=A.Options(keep_off=off, effort=A.Scoped(A.Effort(lanes=True, ground=True, inserters=inserters, tier=tier))))
    j = A.judge(d, r.layout, t, routed=r)
    lay = r.layout
    c = A.place_poles(lay, pole=pole, keep_off=off); lay = A.merge(lay, c.layout)
    bad = [f for f in list(j.findings) + list(c.findings) if not f.warning]
    print(f"{name}: {'complete' if j.verdict.complete else 'NOT complete'}, {len(list(lay.entities.values()))} entities, {len(bad)} findings")
    if show:
        for f in bad: print("   ", f.code, f.where, str(f.msg)[:170])
    p = os.path.join(OUT, name + ".fkp"); A.write_layout(lay, p)
    if not bad: open(hp, 'w').write(h)
    return take(site, name)
def take(site, name):
    """a layout file into the site: its cells and its poles; and the wire that joins its poles to the rest, as NAME_join"""
    L = Layer(site, name); hit = []
    for row in open(os.path.join(OUT, name + ".fkp")):
        f = row.split()
        if not f or f[0] != "e": continue
        ent, (x, y) = f[2], map(int, f[3].split(",")); d = f[4] if len(f) > 4 and f[4] in "NESW" else "N"
        w, h = CAT.size(ent)
        if d in "EW": w, h = h, w
        for i in range(w):
            for j in range(h):
                c = (x - w // 2 + i, y - h // 2 + j)
                if ent.endswith("splitter"): c = (x + i - (d == "N"), y + j - (d == "E"))     # its anchor moves as it turns
                if c in site.cells: hit.append((ent, x, y, site.cells[c]))
                site.cells[c] = f"{ent}@{x},{y}"
        if ent in REACH: L.newp.append((f"{name}:{x},{y}", x, y, ent, w))
    if hit: print("    HITS", hit[:6])
    return L
def join(site, L, name, extra=()):
    """a layer that wires a routed district's poles to the nearest standing ones, over extra poles if it needs them"""
    J2 = Layer(site, name)
    J2.newp = list(L.newp)
    for q in L.newp: J2.rows.append(f"e {q[0]} {q[3]} {q[1]},{q[2]}")
    for x, y in extra: J2.pole(x, y)
    J2.write()
def polechain(L, a, b, ent="medium-electric-pole", keep=()):
    """poles from the standing pole a to the pole b, as few as the ground allows"""
    R = REACH[ent]; r = int(R); bad = ground(); site = L.site; keep = set(keep)
    off = [(i, j) for i in range(-r, r + 1) for j in range(-r, r + 1) if R - 3.2 < math.hypot(i, j) <= R]
    q, best, frm = [(0, 0, a)], {a: 0}, {}
    while q:
        f, g, c = heapq.heappop(q)
        if math.dist(c, b) <= R:
            out = []
            while c != a: out.append(c); c = frm[c]
            for x, y in reversed(out): L.pole(x, y, ent)
            return len(out)
        if g > best[c]: continue
        for i, j in off:
            m = (c[0] + i, c[1] + j)
            if m in bad or m in site.cells or m in keep: continue
            if g + 1 < best.get(m, 1e9):
                best[m] = g + 1; frm[m] = c; heapq.heappush(q, (g + 1 + math.dist(m, b) / R, g + 1, m))
    raise SystemExit(f"no pole chain {a} {b}")
def drills(L, x0, n, y, item_out, step=3, ent="electric-mining-drill", poles=True, d="E"):
    """n pairs of drills over and under a belt on row y; the belt runs from the far end toward item_out (x)"""
    for i in range(n):
        L.add(ent, x0 + i * step, y - 2, "S"); L.add(ent, x0 + i * step, y + 2, "N")
    if poles:
        for i in range(0, n, 2):
            for dy in (-4, 4): L.pole(x0 + i * step + 1, y + dy)
def hopway(site, a, b, keep=(), bend=6, box=(-129, -249, 199, 129), first=None, reach=5, fee=14):
    """like way(), but it may dive under what is in the way: a list of (entity, x, y, direction, ug) from a to b.
    A dive starts from a cell entered straight and its exit is followed by a straight step"""
    bad = ground(); keep = set(keep); D = [(1, 0), (0, 1), (-1, 0), (0, -1)]; W4 = "ESWN"
    lava = {tuple(map(int, l.split(","))) for l in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "lava.txt")).read().split("\n") if l} | {(x + 60, y - 330) for x, y, c in east() if c == "~"} | {(x + 110, y - 90) for x, y, c in east2() if c == "~"}
    ok = lambda c: box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3] and c not in bad and c not in site.cells and c not in keep
    for c in (a, b):
        if not ok(c): raise SystemExit(f"hopway: {c} is taken: {site.cells.get(c, 'ground')}")
    h = lambda c: abs(c[0] - b[0]) + abs(c[1] - b[1]); n = 0
    q, best, frm = [], {}, {}          # state: cell, direction it was entered in, whether it is a dive's exit
    for d in range(4):
        if first is None or d == first: s = (a, d, False); best[s] = 0; q.append((h(a), 0, s))
    heapq.heapify(q); end = None
    while q:
        f, _, s = heapq.heappop(q); c, d, out = s
        if c == b and not out: end = s; break
        if f > best[s] + h(c): continue
        for e in range(4):
            if (e - d) % 4 == 2 or (out and e != d): continue
            steps = [(1, False)] + ([(k, True) for k in range(2, reach + 1)] if e == d and not out and s in frm else [])
            for k, dive in steps:
                m = (c[0] + D[e][0] * k, c[1] + D[e][1] * k)
                if not ok(m): continue
                if dive and any((c[0] + D[e][0] * j, c[1] + D[e][1] * j) in lava for j in range(1, k)): continue      # nothing goes under lava
                t = (m, e, dive); g = best[s] + k + (bend if e != d else 0) + (fee if dive else 0)
                if g < best.get(t, 1e9): best[t] = g; frm[t] = s; n += 1; heapq.heappush(q, (g + h(m), n, t))
    if end is None: raise SystemExit(f"no hopway from {a} to {b}")
    st = [end]
    while st[-1] in frm: st.append(frm[st[-1]])
    st.reverse(); R = []
    for i, (c, d, out) in enumerate(st):
        nx = st[i + 1] if i + 1 < len(st) else None
        if out: R.append(("underground-belt", *c, W4[d], "out"))
        elif nx and nx[2]: R.append(("underground-belt", *c, W4[nx[1]], "in"))
        else: R.append(("transport-belt", *c, W4[nx[1] if nx else d], None))
    return R
def hoproad(L, R):
    for ent, x, y, d, ug in R: L.add(ent, x, y, d, **({"ug": ug} if ug else {}))
    return len(R)
def pipehop(L, a, b, **k):
    """a pipe from a to b that dives under what is in the way and stays off other pipes (they would join). a and b are free cells beside what they are to join"""
    site = L.site; D = [(1, 0), (0, 1), (-1, 0), (0, -1)]; near = set()
    for (x, y), e in site.cells.items():
        if str(e).startswith(("pipe@", "pipe-to-ground@", "foundry@", "chemical-plant@", "pumpjack@", "steam-turbine@", "oil-refinery@", "storage-tank@")) : near |= {(x + u, y + v) for u, v in D}
    near -= {a, b}; R = hopway(site, a, b, keep=near, reach=10, fee=3, bend=2, **k)
    F = {E: W, W: E, N: S, S: N}
    for ent, x, y, d, ug in R:
        if ug: L.add("pipe-to-ground", x, y, F[d] if ug == "in" else d)
        else: L.add("pipe", x, y)
    return len(R)

# path searches are most of site.py's half minute: an answer is kept under everything it depends on (arguments, taken cells, ground, lava, the search's own text)
def _kept(f):
    import hashlib, inspect, pickle, tempfile
    here = os.path.dirname(os.path.abspath(__file__)); box = os.path.join(tempfile.gettempdir(), "hopways"); os.makedirs(box, exist_ok=True)
    maps = "".join(open(os.path.join(here, n)).read() for n in sorted(os.listdir(here)) if n.endswith(".txt")) + inspect.getsource(f)
    def g(site, a, b, keep=(), **kw):
        keep = set(keep); key = repr((a, b, sorted(keep), sorted(kw.items()), sorted(site.cells), sorted(ground()))) + maps
        p = os.path.join(box, hashlib.sha256(key.encode()).hexdigest())
        if os.path.exists(p): return pickle.load(open(p, "rb"))
        r = f(site, a, b, keep=keep, **kw); pickle.dump(r, open(p + ".new", "wb")); os.replace(p + ".new", p); return r
    return g
hopway = _kept(hopway)
