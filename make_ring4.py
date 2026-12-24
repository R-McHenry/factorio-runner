"""Home's ring closed: stands of four turrets along a line eight cells outside everything that stands (read from the game: lua/occupied.lua -180 -140 140 160 > ground-occ.txt), about 22 apart."""
from lib import *
import math
X0, Y0 = -180, -140
R = [l.rstrip("\n") for l in open("ground-occ.txt") if l.strip()]
W, H = len(R[0]), len(R)
tur = [(x, y) for y in range(H) for x in range(W) if R[y][x] == "T"]
def dil(m, r):
    """how many cells of m lie within r of each"""
    S = [[0] * (W + 1) for _ in range(H + 1)]
    for y in range(H):
        t = 0
        for x in range(W): t += m[y][x]; S[y + 1][x + 1] = S[y][x + 1] + t
    c = lambda v, k: max(0, min(k, v))
    return [[S[c(y + r + 1, H)][c(x + r + 1, W)] - S[c(y - r, H)][c(x + r + 1, W)] - S[c(y + r + 1, H)][c(x - r, W)] + S[c(y - r, H)][c(x - r, W)] for x in range(W)] for y in range(H)]
body = [[c in "#M" for c in r] for r in R]; d7 = dil(body, 7)
m = dil([[body[y][x] and d7[y][x] > 60 for x in range(W)] for y in range(H)], 9)          # what is no thin line, grown by nine
from collections import deque
out = [[False] * W for _ in range(H)]; q = deque([(0, 0)]); out[0][0] = True
while q:
    y, x = q.popleft()
    for v, u in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
        if 0 <= v < H and 0 <= u < W and not out[v][u] and not m[v][u]: out[v][u] = True; q.append((v, u))
edge = [(x, y) for y in range(1, H - 1) for x in range(1, W - 1) if out[y][x] and not all(out[y + a][x + b] for a in (-1, 0, 1) for b in (-1, 0, 1))]
free = lambda x, y: x > 0 and y > 0 and x + 6 < W and y + 6 < H and all(R[y + a][x + b] == "." for a in range(-1, 6) for b in range(-1, 6))
cells_free = [(x - 2, y - 2) for x, y in edge if free(x - 2, y - 2)]
stands = [(tx, ty) for tx, ty in tur]; new = []
while True:                                            # the spot farthest from every stand, till none is farther than 20
    d, x, y = max((min((math.hypot(a - x, b - y) for a, b in stands), default=99), x, y) for x, y in cells_free)
    if d < 21: break
    stands.append((x, y)); new.append((x + X0, y + Y0))
new = [p for p in new if p not in ((28, 69), (0, 86))]          # the fuel works and the yards' poles stand there
first = [p for p in new if p in ((-35, -106), (-13, -106), (-52, -79))] + [(-46, -98), (-7, -97)]          # where they come in
for name, spots in (("guard4a", first), ("guard4", [p for p in new if p not in first])):
    L = Lay(name)
    for x, y in spots:
        for a, b in ((0, 0), (3, 0), (0, 3), (3, 3)):
            if all(R[y + b + j - Y0][x + a + i - X0] == "." for i in (0, 1) for j in (0, 1)): L.put("gun-turret", x + a, y + b)
    L.save()
print(len(new), new)
