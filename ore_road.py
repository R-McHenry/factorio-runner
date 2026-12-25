"""The ore of the home patch to the smelter of the first line: one belt, its way found on the map as it stands (belts, and undergrounds of four tiles where something is in the way)."""
import heapq
from s22_walls import *
D = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}
def way(no, start, d0, goal, box):
    """Cheapest way of a belt from tile `start` (heading d0) to tile `goal`; returns [(kind, x, y, d)]."""
    x0, y0, x1, y1 = box; Q = [(0, start, d0, None)]; seen = {}
    while Q:
        c, p, d, back = heapq.heappop(Q)
        if (p, d) in seen: continue
        seen[p, d] = back
        if p == goal: break
        for nd, (dx, dy) in D.items():                           # the piece on p points nd: straight on or a turn
            if (nd - d) % 16 == 8: continue
            q = (p[0] + dx, p[1] + dy)
            if q not in no and x0 <= q[0] <= x1 and y0 <= q[1] <= y1: heapq.heappush(Q, (c + 1 + (nd != d) * .3, q, nd, (p, d, "b", nd)))
        dx, dy = D[d]                                            # p an entrance, k tiles on the exit, and the tile after it goes on
        for k in range(2, 6):
            e = (p[0] + dx * k, p[1] + dy * k); q = (e[0] + dx, e[1] + dy)
            if e not in no and q not in no and x0 <= q[0] <= x1 and y0 <= q[1] <= y1 and back and back[2] != "u": heapq.heappush(Q, (c + k + 6, q, d, (p, d, "u", e)))
    else: return None
    out = []; at = (p, d)
    while seen[at]:
        p, d, k, a = seen[at]
        if k == "b": out.append(("transport-belt", *p, a))
        else: out += [("in", *p, d), ("out", *a, d)]
        at = (p, d)
    return out[::-1], (goal, at)
def road(r):
    no = power.taken(r, -10, 20, 215, 100); S = Sheet2(); goal = (173, 37); w_ = way(no, (0, 63), 4, goal, (-5, 22, 214, 98))
    if not w_: raise SystemExit("no way")
    S.tile("splitter", -1, 64, 0)
    for k, x, y, d in w_[0]:
        if k == "in": S.tile("underground-belt", x, y, d, type="input")
        elif k == "out": S.tile("underground-belt", x, y, d, type="output")
        else: S.tile("transport-belt", x, y, d)
    S.tile("transport-belt", *goal, 4); return S
if __name__ == "__main__":
    r = Run(log=False); S = road(r); print(S.bill())
    if len(sys.argv) > 1: r.decon(-1, 64, -1, 64, ["transport-belt"]); r.go(5 * SEC) if False else None; import time; time.sleep(4); r.lay(S, "the ore road")
