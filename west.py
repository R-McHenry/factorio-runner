"""The west iron field (-160..-142, 72..87; 360k): 24 drills, one belt home, two roboports, poles, crude for three flame turrets.
usage: python west.py SAVE   (what stands is read from occ-SAVE.txt; out/west_port.fkp, west_line.fkp, west_ore.fkp, west_fire.fkp)"""
import sys, heapq
import ring, fac
from ring import *
from parts import *
G2 = read_terrain(os.path.join(HERE, "ground_west.txt")); T |= set(G2.blocking()) | set(map(tuple, G2.cliffs)); TREES = set(map(tuple, G2.trees)) | {tuple(c) for v in G2.rocks.values() for c in v}
P1, P2 = (-72, 66), (-118, 74); ring.PORTS += [P1, P2]
fac.FREE1 = Lay.free; Lay.free = lambda s, n, x, y, d=None, extra=(): all(c not in T and c not in MINE for c in s.cells(n, x, y, d))
def take(l, n, x, y, d=None, **a):
    for c in l.cells(n, x, y, d):
        if c in T or c in MINE: raise SystemExit(f"{n} {x},{y}: {c} taken")
        MINE[c] = "m"
    l.add(n, x, y, d, **a)
def near_free(n, x, y):
    L0 = Lay("x"); return min(((x + i, y + j) for i in range(-9, 10) for j in range(-9, 10) if all(c not in T and c not in MINE and c not in TREES for c in L0.cells(n, x + i, y + j, None))), key=lambda p: abs(p[0] - x) + abs(p[1] - y))
# ports
p = Lay("west_port"); P1 = near_free("roboport", *P1); P2 = near_free("roboport", *P2)
for q in (P1, P2): take(p, "roboport", *q)
ring.PORTS[-2:] = [P1, P2]; print("ports", P1, P2)
# drills and their belts
o = Lay("west_ore")
for yb in (76, 83):
    for x in (-159, -155, -152, -148, -145): take(o, "electric-mining-drill", x, yb - 2, "S"); take(o, "electric-mining-drill", x, yb + 2, "N")
    for x in (-157, -150, -143): take(o, "medium-electric-pole", x, yb - 2)
    for x in range(-160, -140): take(o, "transport-belt", x, yb, "E")
for y in range(76, 82): take(o, "transport-belt", -140, y, "S")
take(o, "splitter", -139, 83, "E") if 0 else None
for c in ((-140, 82), (-140, 83)): MINE[c] = "m"
o.add("splitter", -140, 83, "E")                 # cells -140,82 and -140,83: both rows into one belt
MINE[-139, 82] = "x"
# the trunk: A* on belts
def trunk(l, src, d0, dst, d1):
    H = [(0, 0, 0, src, d0, None, None)]; came = {}; n = 0; ok = lambda c: c not in T and c not in MINE and reach(c)
    while H:
        f, g, _, c, d, prev, piece = heapq.heappop(H)
        if (c, d) in came: continue
        came[c, d] = (prev, piece)
        if c == dst: break
        def push(c2, d2, cost, pc):
            nonlocal n
            if ok(c2) and (c2, d2) not in came: n += 1; heapq.heappush(H, (g + cost + abs(c2[0] - dst[0]) + abs(c2[1] - dst[1]), g + cost, n, c2, d2, (c, d), pc))
        for d2 in D:
            if d2 != OPP[d]: push((c[0] + D[d2][0], c[1] + D[d2][1]), d2, 1 + (.6 if c in TREES else 0) + (.3 if d2 != d else 0), ("transport-belt", c, d2))
        for k in range(2, 6):
            e = (c[0] + D[d][0] * k, c[1] + D[d][1] * k)
            if ok(e): push((e[0] + D[d][0], e[1] + D[d][1]), d, k + 5, ("under", c, e))
    else: raise SystemExit("no way for the trunk")
    out = []; k = (c, d)
    while came[k][0]: out.append(came[k][1]); k = came[k][0]
    way = []
    for q in out[::-1]:
        if q[0] == "under": l.under(*q[1], *q[2]); way += [q[1], q[2]]; MINE[q[1]] = MINE[q[2]] = "b"
        else: l.add("transport-belt", *q[1], q[2]); way.append(q[1]); MINE[q[1]] = "b"
    l.add("transport-belt", *dst, d1); way.append(dst); MINE[dst] = "b"; return way
w = Lay("west_line"); way = trunk(w, (-139, 83), "E", (-37, 88), "E"); print("trunk", len(way), way[0], way[-1])
# the feet at home: the column x -36 feeds three rows
f = Lay("west_feet", over=["fe2_d", "fe2", "fe1"])
f.add("splitter", -35, 84, "N"); f.add("transport-belt", -35, 83, "N"); f.add("transport-belt", -35, 82, "N"); f.belt((-35, 81), (-20, 81), last="E")
f.add("splitter", -35, 77, "N"); f.add("transport-belt", -35, 76, "N"); f.add("transport-belt", -35, 75, "N"); f.belt((-35, 74), (-34, 74), last="E"); f.save()
MINE.update({c: 'b' for c in f.at}); fac.STANDING[:] = []; p.cover(near=["fe2_d", "ring"]) ; p.link(near=["fe2_d", "fe1", "mine_poles"]); p.save()
w.save(); o.cover(near=["west_port"]); o.link(near=["west_port"]); o.save()

for l in (p, w, o): MINE.update({c: "m" for c in l.at if c not in MINE})
fire = ring.L = Lay("west_fire")
chain((-67, 59), (-66, 59), [(-98, 92, "S"), (-140, 94, "S"), (-166, 80, "W"), (-150, 64, "N")], {(-66, 59)}); fire.save()

import math
P0 = [(e[1], e[2]) for l in (p, o) for e in l.e if e[0] == "medium-electric-pole"]; seen = [P0[0]]
for q in seen: seen += [r for r in P0 if r not in seen and math.dist(q, r) <= 9]
print("poles joined", len(seen), "of", len(P0))
