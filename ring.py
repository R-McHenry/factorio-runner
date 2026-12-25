"""The fire ring: crude from the wells to flame turrets at the guards' places, under ground wherever it can be.
Lines are found by A*: a pipe at the corners, pairs of pipe-to-ground (ten cells apart at most) between; what stands is read from occ-SAVE.txt."""
import sys, heapq, fac
from fac import *
SAVE = sys.argv[1] if len(sys.argv) > 1 else "h245"
T = set()
for l in open(f"{HERE}/occ-{SAVE}.txt"):
    if "=" not in l: continue
    y, r = l.strip().split("=")
    for p in r.split(","): a, b = map(int, p.split(":")); T |= {(x, int(y)) for x in range(a, b + 1)}
T |= HARD; T |= set(map(tuple, GROUND.cliffs))
for n in ("coalway", "steel2"):          # drawn, and not standing yet
    l = read_layout(f"{OUT}/{n}.fkp")
    for e in l.entities.values(): T |= {tuple(c) for c in l.cells(CAT, e)}
PIPE = set()          # foreign pipes: no plain pipe of ours may touch them
for n in ("blue", "plant", "op_frame"):
    l = read_layout(f"{OUT}/{n}.fkp")
    for e in l.entities.values():
        if any(k in e.name for k in ("pipe", "pump", "refinery", "chemical", "exchanger", "turbine", "boiler", "engine", "assembling-machine-2")): PIPE |= {tuple(c) for c in l.cells(CAT, e)}
UND = {tuple(c) for n in ("blue",) for l in [read_layout(f"{OUT}/{n}.fkp")] for e in l.entities.values() if e.name == "pipe-to-ground" for c in l.cells(CAT, e)}
SHUT = set()          # cells before the pipe mouths of machines: only their own line may stand there
MINE = {}             # our own pieces: cell -> what
L = Lay("ring"); END = (999, 999)
PORTS = [(8, 8), (38, -12), (-25, 56), (40, 38), (24, -32)]
def reach(c): return any(abs(c[0] - x) <= 53 and abs(c[1] - y) <= 53 for x, y in PORTS)       # where the robots of some port build
def near(c, S): return any((c[0] + a, c[1] + b) in S for a, b in D.values())
def free(c): return c not in T and c not in MINE
def path(src, sport, dst, dport, ok_touch=()):
    """Pieces from cell src (it must open to sport) to cell dst (it must open to dport)."""
    N = lambda c, d, k=1: (c[0] + D[d][0] * k, c[1] + D[d][1] * k)
    d0 = next(d for d in D if N(sport, d) == src); d1 = next(d for d in D if N(dst, d) == dport)
    box = reach
    H = [(0, 0, src, d0, 0, None)]; best = {}; n = 0; came = {}
    while H:
        f, g, c, d, _, prev = heapq.heappop(H)
        if (c, d) in came: continue
        if len(came) > 30000: break
        came[c, d] = prev
        if c == END:
            out = []; k = (c, d)
            while came[k]: p, piece = came[k]; out.append(piece); k = p
            return [x for p in reversed(out) for x in p]
        if not free(c) or not box(c) or (c in SHUT and c not in (src, dst)): continue
        def push(c2, d2, cost, piece):
            if (c2, d2) not in came:
                h = 0 if c2 == END else (abs(c2[0] - dst[0]) + abs(c2[1] - dst[1])) * .28
                nonlocal n; n += 1; heapq.heappush(H, (g + cost + h, g + cost, c2, d2, n, ((c, d), piece)))
        plain = not (near(c, PIPE - set(ok_touch)) or any(MINE.get((c[0] + a, c[1] + b)) in ("p", "t") and (c[0] + a, c[1] + b) not in (sport, dport) for a, b in D.values()))
        if plain:
            if c == dst: push(END, d, 1, [("pipe", c, None)])
            for d2 in D:
                if d2 != OPP[d]: push(N(c, d2), d2, 1, [("pipe", c, None)])
        for k in range(10, 1, -1):
            e = N(c, d, k)
            if not free(e) or (e in SHUT and e != dst) or any(N(c, d, i) in UND or MINE.get(N(c, d, i)) == "ug" for i in range(1, k)): continue
            pc = [("pipe-to-ground", c, OPP[d]), ("pipe-to-ground", e, d)]
            if e == dst and d == d1: push(END, d, 2.6, pc)
            push(N(e, d), d, 2.6, pc)
    raise SystemExit(f"no way {src} {dst}")
def ptg_dir(d): return d
def lay(pieces):
    for n, c, d in pieces: L.add(n, *c, d) if d else L.add(n, *c); MINE[c] = "ug" if n == "pipe-to-ground" else "p"
def turret(wx, wy, face):
    """The free place nearest the wish: cells, and the two mouths (outside cells and the turret's own)."""
    for r in range(0, 14):
        for cx in range(wx - r, wx + r + 1):
            for cy in range(wy - r, wy + r + 1):
                if max(abs(cx - wx), abs(cy - wy)) != r: continue
                w, h = (2, 3) if face in "NS" else (3, 2); cs = [(cx + i, cy + j) for i in range(w) for j in range(h)]
                if face == "N": a, b = (cx, cy + 2), (cx + 1, cy + 2); m = ((cx - 1, cy + 2), (cx + 2, cy + 2))
                if face == "S": a, b = (cx, cy), (cx + 1, cy); m = ((cx - 1, cy), (cx + 2, cy))
                if face == "E": a, b = (cx, cy), (cx, cy + 1); m = ((cx, cy - 1), (cx, cy + 2))
                if face == "W": a, b = (cx + 2, cy), (cx + 2, cy + 1); m = ((cx + 2, cy - 1), (cx + 2, cy + 2))
                if all(free(c) and reach(c) for c in cs + list(m)) and not near(m[0], PIPE) and not near(m[1], PIPE): return cs, ((m[0], a), (m[1], b)), (cx + (1 if face in "NS" else 1), cy + 1)
    raise SystemExit(f"no place for a turret at {wx},{wy}")
def chain(src, sport, wishes, touch):
    for wx, wy, face in wishes:
        cs, mouths, at = turret(wx, wy, face)
        for c in cs: MINE[c] = "t"
        opts = []
        for i in (0, 1):
            try: opts.append((path(src, sport, *mouths[i], touch), i))
            except SystemExit: pass
        p, i = min(opts, key=lambda o: len(o[0])); lay(p)
        L.add("flamethrower-turret", at[0], at[1], face); src, sport = mouths[1 - i]; touch = ()
        print(face, at, len(p))
if __name__ == "__main__":
    chain((34, -6), (33, -6), [(91, 6, "E"), (91, 20, "E"), (91, 40, "E"), (64, 66, "S"), (30, 80, "S"), (4, 82, "S")], {(33, -6)})
    chain((18, -12), (17, -12), [(20, -66, "N"), (52, -56, "N"), (76, -42, "E")], {(17, -12)})
    chain((6, -12), (7, -12), [(-42, -16, "W"), (-43, 4, "W"), (-66, 30, "W"), (-62, 60, "W"), (-42, 82, "W"), (-30, 100, "S"), (-18, 100, "S"), (-6, 96, "S")], {(7, -12)})
    L.save()
