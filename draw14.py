"""draw14.py: the second belt of western copper, into home's idle iron array, its plates to the east end of the bus."""
from draw13 import *
import heapq
def wander(l, a, b, last=None, box=None, belt="transport-belt", first=None):
    """belts from cell a to cell b by the cheapest way, hopping under what stands; `last`: the direction the last cell must run"""
    ug, _, R = UG[belt]; occ = W.occ
    x0, y0, x1, y1 = box or (min(a[0], b[0]) - 25, min(a[1], b[1]) - 25, max(a[0], b[0]) + 25, max(a[1], b[1]) + 25)
    aim = set()                      # cells a standing belt runs into, or a standing inserter works on
    for (x, y), v in occ.items():
        if v[3] in D and (v[0].endswith("belt") or v[0].endswith("splitter")): aim.add((x + D[v[3]][0], y + D[v[3]][1]))
        if "inserter" in v[0]:
            r = 2 if v[0].startswith("long") else 1
            for s in (r, -r): aim.add((x + s * D[v[3] or "N"][0], y + s * D[v[3] or "N"][1]))
    def ok(c): return x0 <= c[0] <= x1 and y0 <= c[1] <= y1 and c not in occ and c not in HARD and (c not in aim or c in (a, b))
    def ugs(c, d):
        for s in (1, -1):
            for k in range(1, R + 1):
                v = occ.get((c[0] + s * k * D[d][0], c[1] + s * k * D[d][1]))
                if v and v[0] == ug and v[3] in (d, OPP[d]): return False
        return True
    q = [(0, 0, a, first, None, None)]; best = {}; n = 0        # f, g, cell, dir it was entered in, parent, how
    while q:
        f, g, c, d, par, how = heapq.heappop(q)
        if (c, d) in best: continue
        best[c, d] = (par, how)
        if c == b: break
        for e in D:
            if d and e == OPP[d]: continue
            m = (c[0] + D[e][0], c[1] + D[e][1])
            turn = .6 if d and e != d else 0
            if ok(m) and not (m == b and last and e == OPP[last]): h = abs(m[0] - b[0]) + abs(m[1] - b[1]); n += 1; heapq.heappush(q, (g + 1 + turn + h, g + 1 + turn, m, e, (c, d), "step"))
            if d == e and c != a and best[c, d][1] == "step":
                for k in range(2, R + 1):
                    m = (c[0] + k * D[e][0], c[1] + k * D[e][1])
                    if not ok(m) or m == b or not ugs(c, e) or not ugs(m, e): continue
                    o = (m[0] + D[e][0], m[1] + D[e][1])
                    if not ok(o): continue
                    h = abs(o[0] - b[0]) + abs(o[1] - b[1]); heapq.heappush(q, (g + k + 5 + h, g + k + 5, o, e, (c, d), ("hop", m)))
    else: raise SystemExit(f"{l.name}: no way from {a} to {b}")
    seq = []; s = (c, d)
    while s: par, how = best[s]; seq.append((s[0], s[1], how)); s = par
    seq.reverse(); hops = 0
    # the direction a cell runs in is the one its next cell was entered in
    for i, (c, d, how) in enumerate(seq):
        nx = seq[i + 1] if i + 1 < len(seq) else None; run = nx[1] if nx else (last or d)
        if nx and nx[2] != "step": l.put(ug, *c, run, ug="in"); l.put(ug, *nx[2][1], run, ug="out"); hops += 1
        else: l.put(belt, *c, run)
    print(f"{l.name}: way {a} to {b}, {len(seq)} cells, {hops} hops")
c2 = W.layer("copperw2"); ends = []
for x in (-420, -413, -385):
    n, b, a, g, u = mine(c2, "copper-ore", "v", x, 194, 238, "N", least=2500); mine_poles(c2, "v", x, g, u); print("copper W2 col", x, n, a, b); ends.append((x, a, b))
ends.sort(); top = Y - 3
cb = W.layer("copperw2b")
for x, a, b in ends[1:]:            # the lasers of lasersw stand in the westernmost column
    for q in range(b, a + 3, -1):       # as far south as what stands there lets a belt through
        if any((x, q - d) in W.occ or (x, q - d) in HARD for d in (0, 1, 2)): continue
        try: wander(cb, (x, q), (x, a + 1), last="N", first="N", box=(x, a + 1, x, q)); break
        except SystemExit: pass
W.occ.pop((-392, Y + 1)); cb.put("underground-belt", -392, Y + 1, "N", ug="in"); cb.put("underground-belt", -392, Y - 1, "N", ug="out"); cb.put("transport-belt", -392, Y - 2, "N")   # the first belt had one column too many
cb.write()
for i, (x, a, b) in enumerate(ends):
    wander(c2, (x, a), (x, top + (1 if i else 0)), last="N" if i else "E", first="N")
    if i == 0: head = x
c2.path([(head + 1, top), (-374, top)])
wander(c2, (-373, top), (-373, 103), last="N", first="E")
wander(c2, (-373, 102), (-61, 102), last="E", first="N")
wander(c2, (-60, 102), (-31, 57), last="E", first="E")
c2.put("splitter", -30, 57, "E"); c2.path([(-29, 57), (-28, 57)]); c2.path([(-29, 56), (-26, 56)])
c2.cover(MP); c2.write()
# the iron array's plates are copper from now on: its way to the bus's iron row is cut, a new one goes to the copper row's far end
OUT_ = "28,29,28,48"
for y in range(30, 49):
    if y != 39: W.occ.pop((28, y), None)          # the coal trunk crosses at y 39
W.occ.pop((28, 29), None); W.occ.pop((28, 49), None)
cp = W.layer("copperout")
swap(cp, "splitter", 162, 26, "E")      # not at 163: its other output would run into rc2's belt at 164,26
wander(cp, (28, 49), (161, 26), last="E", first="E", box=(20, 20, 172, 100)); cp.write()
z3 = W.layer("lasers3"); guns_at(z3, [(276, -8, 4), (276, 8, 5), (276, 24, 5), (276, 44, 5), (276, 80, 3), (276, 96, 3)]); z3.cover(MP); z3.write()
