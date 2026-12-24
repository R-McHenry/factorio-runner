"""coalpower.py: lasting power beside the reactor, whose cells will not last. Sixteen boilers, thirty-two engines, 28.8 MW, east of the rings; ten drills in the home coal; water from the lake.
The hands that fire the boilers read the charge of four accumulators: the grid says when it wants more."""
from tune import *
import heapq
def pipeway(w, a, b, start, end, reach=9, box=None):
    """A water line from cell a to cell b, all in dives of up to ten: `start` the way it leaves a, `end` the way it enters b. No mouth stands beside another line's pipe."""
    PIPE = ("pipe", "pipe-to-ground", "storage-tank", "offshore-pump")
    fluid = {(x + i, y + j) for (x, y), e in w.at.items() if e.name in PIPE or "chemical" in e.name or "refinery" in e.name for i, j in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))}
    old = {(x, y): e for (x, y), e in w.at.items() if e.name == "pipe-to-ground"}
    free = lambda c: c not in w.at and c not in w.hard and c not in fluid
    ok = lambda c: free(c) or c in (a, b)
    x0, y0, x1, y1 = box or (min(a[0], b[0]) - 20, min(a[1], b[1]) - 20, max(a[0], b[0]) + 20, max(a[1], b[1]) + 20)
    h = lambda c: (abs(c[0] - b[0]) + abs(c[1] - b[1])) * .3
    todo = [(h(a), 0, a, start)]; best, back = {}, {(a, start): None}
    while todo:
        f, g, c, d = heapq.heappop(todo)
        if (c, d) in best: continue
        best[c, d] = g
        if c == b and d == end: break
        dx, dy = V[d]
        for k in range(1, reach + 2):                                 # down at c, up at m; the next mouth is the cell after m, any way but back
            m = (c[0] + dx * k, c[1] + dy * k)
            if (m in old) : break
            if not ok(m) or not (x0 <= m[0] <= x1 and y0 <= m[1] <= y1): continue
            for e in "NESW":
                if e == OPP[d]: continue
                q = (m[0] + dx, m[1] + dy)
                if e == d: n, piece = q, None                         # straight on: mouth to mouth
                else: n, piece = (q[0] + V[e][0], q[1] + V[e][1]), q       # a bend: one plain pipe at q, then a mouth
                if not ok(n) or piece and not ok(piece): continue
                cost = g + 4 + (2 if piece else 0) + k * .1
                if (n, e) not in best and cost < back.get((n, e), (None, 1e9))[1] if back.get((n, e)) else (n, e) not in best:
                    back[n, e] = ((c, d, m, piece), cost); heapq.heappush(todo, (cost + h(n), cost, n, e))
    if (b, end) not in best: raise SystemExit(f"pipeway: none from {a} to {b}")
    s, out = (b, end), []
    while back[s]:
        (c, d, m, piece), _ = back[s]
        if piece: out.append(w.put("pipe", *piece))
        out += [w.put("pipe-to-ground", *m, d), w.put("pipe-to-ground", *c, OPP[d])]; s = (c, d)
    return out
def coalpower(w, n=8, W=107, B=-14):
    N, st = "power", "power1"; X = lambda k: W + 2 + 3 * k
    with w.stage("power_makers"):
        w.l_boiler = w.clear(w.r1.xc(2) - 1, 33, w.r1.xc(2) + 1, 37)
        w.r1.inner("L", 2, "boiler", 16, "power_makers", chain=True); w.r2.inner("L", 4, "steam-engine", 32, "power_makers", inp="fast-inserter", am="assembling-machine-2", chest="passive-provider-chest")
    with w.stage(st):
        for k in range(n):
            x = X(k); c = dict(on=("signal-A", "<", 98), wire="red:" + N)
            w.put("boiler", x, B - 2); w.put("inserter", x, B - 1, "S", **c); w.put("steam-engine", x, B - 6); w.put("steam-engine", x, B - 11)
            w.put("boiler", x, B + 2, "S"); w.put("inserter", x, B + 1, "N", **c); w.put("steam-engine", x, B + 6); w.put("steam-engine", x, B + 11)
        for y in (B - 1, B + 1):
            for x in range(W + 4, X(n), 6): w.pole(x, y, N)
        for y in (B - 14, B + 14):
            for x in range(W + 4, X(n), 6): w.pole(x, y, N)
        w.put("pipe", W, B - 2); w.put("pipe-to-ground", W, B - 1, "N"); w.put("pipe-to-ground", W, B + 1, "S"); w.put("pipe", W, B + 2)
        for x in (X(n), X(n) + 2):
            for y in (B - 3, B + 3): w.put("accumulator", x + 1, y, output_signal={"type": "virtual", "name": "signal-A"}, wire="red:" + N)
        for y in (B - 9, B - 5, B + 5, B + 9): w.pole(X(n), y, N)
        w.pole(X(n), B, N); w.pole(X(n) + 5, B, N)
        line = w.belt([(106, B), (X(n) - 1, B)]); read_belt(line[2]); w.hang(line[2], "red", N)
    with w.stage("power_water"):
        w.put("offshore-pump", -11, -51, "W"); w.put("pipe", -10, -51); 
        out = pipeway(w, (-9, -51), (W, B - 4), "E", "S", box=(-12, -70, 112, -10)); w.put("pipe", W, B - 3); w.put("pipe", W, B - 4); print("water", len(out), "pieces")
    with w.stage(st):
        for x, y in ((98, -33), (106, -33)): w.pole(x, y, N)
    with w.stage("power_coal"):
        P = dict(on=("coal", "<", 900), wire="red:pcoal")
        for x in (36, 40, 43): w.put("electric-mining-drill", x, 48, "S", **P)
        for x in (36, 40, 43): w.put("electric-mining-drill", x, 52, "N", **P)
        for x, y in ((38, 48), (38, 52), (41, 45), (47, 42)): w.pole(x, y, "pcoal")
        w.belt([(43, 50), (34, 50)])
        for x in (44, 47, 50): w.put("electric-mining-drill", x, 44, "S", **P)
        w.belt([(51, 46), (41, 46)]); trail(w, (40, 46), (33, 49), "S", start="W", box=(30, 40, 56, 60))
        t = trail(w, (33, 50), (105, B), "E", start="S", box=(20, -30, 112, 100)); read_belt(t[6]); w.hang(t[6], "red", "pcoal"); print("coal", len(t), "pieces", [(e.x, e.y, e.d) for i, e in enumerate(t) if e.name != "transport-belt" or i and t[i-1].d != e.d])
    w.autopoles("power_coal", "pcoal", [e for e in w.ents.values() if e.stage == "power_coal" and "drill" in e.name], start=w.nets["pcoal"])
    with w.stage("spent"):                                           # fifty spent cells fill the reactor's own place for them, and it stops: a hand takes them out
        w.hard -= {(-15, -13), (-16, -13)}
        w.put("inserter", -15, -13, "E", logi=("depleted-uranium-fuel-cell", "<", 2000)); w.put("passive-provider-chest", -16, -13)
    return w
def all_coalpower(): w = all_tune(); ring4fast(w); grenades(w); coalpower(w); return w
if __name__ == "__main__":
    w = all_coalpower()
    w.write(only=["power_makers", "power1", "power_water", "power_coal", "grenade2", "spent"]); print(w.l_boiler)
    for s in ("power_makers", "power1", "power_water", "power_coal"): print(s, w.bill(s))
