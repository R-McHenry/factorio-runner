"""The coal belt from the coal line's east end to the plastic plant, by A*: plain belts, and pairs of undergrounds under whatever stands.   usage: python coalway.py SAVE"""
import sys, heapq, fac
from fac import *
from parts import *
SAVE = sys.argv[1]; T = set()
for l in open(f"{HERE}/occ-{SAVE}.txt"):
    if "=" in l:
        y, r = l.strip().split("=")
        for p in r.split(","): a, b = map(int, p.split(":")); T |= {(x, int(y)) for x in range(a, b + 1)}
T |= HARD; T |= set(map(tuple, GROUND.cliffs))
for n in ("ring", "silo_works", "taps", "belt_tap"):
    l = read_layout(f"{OUT}/{n}.fkp")
    for e in l.entities.values(): T |= {tuple(c) for c in l.cells(CAT, e)}
T |= {(x, y) for x in range(49, 60) for y in range(-48, -37)}
T -= {(45, -36)}
PORTS = [(8, 8), (38, -12), (-25, 56), (40, 38), (24, -32)]
ok = lambda c: c not in T and any(abs(c[0] - x) <= 52 and abs(c[1] - y) <= 52 for x, y in PORTS)
src, dst = (36, 54), (45, -36); H = [(0, 0, 0, src, "N", None, None)]; came = {}; n = 0
while H:
    f, g, _, c, d, prev, piece = heapq.heappop(H)
    if (c, d) in came: continue
    came[c, d] = (prev, piece)
    if c == dst: break
    def push(c2, d2, cost, pc):
        global n
        if ok(c2) and (c2, d2) not in came: n += 1; heapq.heappush(H, (g + cost + abs(c2[0] - dst[0]) + abs(c2[1] - dst[1]), g + cost, n, c2, d2, (c, d), pc))
    for d2 in D:
        if d2 != OPP[d]: push((c[0] + D[d2][0], c[1] + D[d2][1]), d2, 1, [("transport-belt", c, d2)])
    # c is entered going d: an underground must keep that way, so it goes in at c and comes out k further; the next cell follows
    for k in range(2, 6):
        e = (c[0] + D[d][0] * k, c[1] + D[d][1] * k); a = (e[0] + D[d][0], e[1] + D[d][1])
        if ok(e): push(a, d, k + 5, [("under", c, e)])
else: raise SystemExit("no way")
W = Lay("coalway", over=["coal_line"]); k = (c, d); out = []
while came[k][0]: out += came[k][1]; k = came[k][0]
W.add("splitter", 37, 56, "W") if 0 else None
W.add("transport-belt", *dst, d)
for p in out[::-1]:
    if p[0] == "under": W.under(*p[1], *p[2])
    else: W.add(*p[:1], *p[1], p[2])
print("belts", sum(p[0] != "under" for p in out), "pairs", sum(p[0] == "under" for p in out)); print(out[::-1])
W.add("splitter", 37, 56, "W"); W.add("transport-belt", 36, 55, "N")
W.save()
