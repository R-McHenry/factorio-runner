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
        n = max(abs(x1 - x0), abs(y1 - y0)) + 1
        back = {(1, 0): W, (-1, 0): E, (0, 1): N, (0, -1): S}[(dx, dy)]; fwd = {W: E, E: W, N: S, S: N}[back]
        i = 0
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
        if E in m or S in m: s.add(chest, x + 3, y + 3)
        if N in m or W in m: s.add(chest, x - 3, y - 3)
        if poles: s.pole(x - 2, y - 2); s.pole(x + 2, y + 2)
    def furnaces(s, x, y, m, ask, out, fuel="coal", ent="stone-furnace"):
        """the same with four 2x2 furnaces. m: {side: (ore, product, limit)}; out: the two chests' items (NW, SE)"""
        A = {E: (3, 0), S: (0, 3), W: (-2, 1), N: (1, -2)}
        I = {N: (0, -1, S), E: (1, 0, W), S: (0, 1, N), W: (-1, 0, E)}
        O = {E: (2, 1, N), S: (1, 2, W), W: (-2, -1, S), N: (-1, -2, E)}
        s.add("requester-chest", x, y, **requests(ask))
        for k, (ore, made, lim) in m.items():
            s.add(ent, x + A[k][0], y + A[k][1])
            i = I[k]; s.add("inserter", x + i[0], y + i[1], i[2], **filters([ore, fuel]))
            i = O[k]; s.add("inserter", x + i[0], y + i[1], i[2], **below(made, lim))
        for (cx, cy), it in zip(((-2, -2), (2, 2)), out):
            s.add("storage-chest", x + cx, y + cy, **requests({it: 1}))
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
