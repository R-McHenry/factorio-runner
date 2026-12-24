"""The guard: stands of four gun turrets round everything, 23 cells apart, stepped aside from what stands and from water. Writes out/guard.fkp."""
from make_white import *
from fk.api import read_terrain
off = set(read_terrain(HERE + "/ground.txt").blocking()); full = {}
for f in ("full",):
    for l in open(f"{OUT}/{f}.fkp"):
        w = l.split()
        if w[0] == "e":
            for c in cells_of(w[2], *map(int, w[3].split(","))): off.add(c)
X0, X1, Y0, Y1 = -120, 84, -48, 110; STEP = 23; G = Lay(); n = 0; miss = 0
per = []; L_ = 2 * (X1 - X0 + Y1 - Y0); k = round(L_ / STEP)
for i in range(k):
    d = i * L_ / k
    for p, q, ln in (((X0, Y0), (1, 0), X1 - X0), ((X1, Y0), (0, 1), Y1 - Y0), ((X1, Y1), (-1, 0), X1 - X0), ((X0, Y1), (0, -1), Y1 - Y0)):
        if d < ln: per.append((round(p[0] + q[0] * d), round(p[1] + q[1] * d))); break
        d -= ln
for x, y in per:
    ok = lambda a, b: all((i, j) not in off and (i, j) not in G.at for i in range(a - 1, a + 5) for j in range(b - 1, b + 5))
    c = min(((a, b) for a in range(x - 14, x + 15) for b in range(y - 14, y + 15) if ok(a, b)), key=lambda c: math.dist(c, (x, y)), default=None)
    if not c: miss += 1; continue
    for a, b in ((0, 0), (2, 0), (0, 2), (2, 2)): G.put("gun-turret", *corner("gun-turret", c[0] + a, c[1] + b), tag=f"guard{n}")
    n += 1
if "--far" in sys.argv:      # stands round the far iron field, once it is mined
    for l in open(f"{OUT}/full1.fkp"):
        w = l.split()
        if w[0] == "e":
            for c in cells_of(w[2], *map(int, w[3].split(","))): off.add(c)
    old = set(G.at); G2 = Lay()
    for x, y in ((-172, 66), (-172, 88), (-160, 104), (-138, 106), (-160, 56), (-138, 58)):
        ok = lambda a, b: all((i, j) not in off and (i, j) not in old and (i, j) not in G2.at for i in range(a - 1, a + 5) for j in range(b - 1, b + 5))
        c = min(((a, b) for a in range(x - 8, x + 9) for b in range(y - 8, y + 9) if ok(a, b)), key=lambda c: math.dist(c, (x, y)))
        for a, b in ((0, 0), (2, 0), (0, 2), (2, 2)): G2.put("gun-turret", *corner("gun-turret", c[0] + a, c[1] + b), tag="far")
    G2.write("guard_far")
print(n, "stands", 4 * n, "turrets,", miss, "in the water"); G.write("guard")
