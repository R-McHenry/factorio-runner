"""A spider's way round lava or water: python challenge/walk.py GROUND x0,y0 x1,y1 ... -> way points"""
import sys, heapq, math; sys.path.insert(0, '.')
from fk.terrain import load
t = load(sys.argv[1]); M = 3; ST = 3
bad = set()
for n, cs in t.blocked.items():
    for x, y in cs: bad.add((x // ST, y // ST))
wide = {(a + i, b + j) for a, b in bad for i in (-1, 0, 1) for j in (-1, 0, 1)}
x0, y0, x1, y1 = t.box
def ok(c): return c not in wide and x0 // ST <= c[0] <= x1 // ST and y0 // ST <= c[1] <= y1 // ST
def near(c):
    for r in range(12):
        for i in range(-r, r + 1):
            for j in range(-r, r + 1):
                if ok((c[0] + i, c[1] + j)): return (c[0] + i, c[1] + j)
def way(a, b):
    a = near((a[0] // ST, a[1] // ST)); b = near((b[0] // ST, b[1] // ST)); pq = [(0, 0, a)]; best = {a: 0}; prev = {}
    while pq:
        f, c, u = heapq.heappop(pq)
        if u == b: break
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                v = (u[0] + i, u[1] + j)
                if (i or j) and ok(v):
                    n = c + math.hypot(i, j)
                    if n < best.get(v, 1e9): best[v] = n; prev[v] = u; heapq.heappush(pq, (n + math.dist(v, b), n, v))
    else: return None
    p = [b]
    while p[-1] != a: p.append(prev[p[-1]])
    p.reverse(); out = [p[0]]; i = 0
    def clear(u, v):
        k = int(math.dist(u, v) * 3) + 1
        return all(ok((round(u[0] + (v[0] - u[0]) * q / k), round(u[1] + (v[1] - u[1]) * q / k))) for q in range(k + 1))
    while i < len(p) - 1:
        j = len(p) - 1
        while j > i + 1 and not clear(p[i], p[j]): j -= 1
        out.append(p[j]); i = j
    return [(c[0] * ST + 1, c[1] * ST + 1) for c in out]
if __name__ == '__main__':
    pts = [tuple(map(int, a.split(','))) for a in sys.argv[2:]]
    for a, b in zip(pts, pts[1:]): w = way(a, b); print(a, '->', b, ' '.join(f'{x},{y}' for x, y in w) if w else None)
