"""trail.py: a belt laid by search, cell by cell, round water and what stands, under what it must cross."""
import heapq
from led import V, OPP
def trail(w, a, b, end, start=None, name="transport-belt", under="underground-belt", reach=4, box=None, keep=(), turn=3, pad=()):
    """From cell a to cell b; at b the belt faces `end`. `start`: the way it faces at a. `pad`: cells it may use only at a cost. Returns the pieces put down in the stage that is open."""
    free = lambda c: c not in w.at and c not in w.hard and c not in keep
    x0, y0, x1, y1 = box or (min(a[0], b[0]) - 60, min(a[1], b[1]) - 60, max(a[0], b[0]) + 60, max(a[1], b[1]) + 60)
    if not free(a) or not free(b): raise SystemExit(f"trail: an end is taken: {a} {w.at.get(a) and w.at[a].name} {b} {w.at.get(b) and w.at[b].name}")
    h = lambda c: abs(c[0] - b[0]) + abs(c[1] - b[1])
    todo = [(h(a), 0, a, d, None) for d in ([start] if start else "NESW")]; best = {}; back = {}
    # state: (cell, the way the belt there faces); a jump puts two pieces
    while todo:
        f, g, c, d, prev = heapq.heappop(todo)
        if (c, d) in best: continue
        best[c, d] = g; back[c, d] = prev
        if c == b and d == end: break
        dx, dy = V[d]; n = (c[0] + dx, c[1] + dy)
        if free(n) and x0 <= n[0] <= x1 and y0 <= n[1] <= y1:
            for e in "NESW":
                if e == OPP[d] or n == b and e != end: continue
                heapq.heappush(todo, (g + 1 + (turn if e != d else 0) + (5 if n in pad else 0) + h(n), g + 1 + (turn if e != d else 0) + (5 if n in pad else 0), n, e, (c, d, 0)))
            for k in range(2, reach + 1):                                 # down at n, up k further on
                m = (n[0] + dx * k, n[1] + dy * k)
                if free(m) and m != b and x0 <= m[0] <= x1 and y0 <= m[1] <= y1: heapq.heappush(todo, (g + k + 9 + h(m), g + k + 9, m, d, (c, d, k)))
    if (b, end) not in best: raise SystemExit(f"trail: no way from {a} to {b}")
    path, s = [], (b, end)
    while s: p = back[s]; path.append((s[0], s[1], p[2] if p else 0)); s = p and (p[0], p[1])
    out = []
    for c, d, k in reversed(path):
        if k: dx, dy = V[d]; out += [w.put(under, c[0] - dx * k, c[1] - dy * k, d, ug="in"), w.put(under, *c, d, ug="out")]
        else: out.append(w.put(name, *c, d))
    return out
