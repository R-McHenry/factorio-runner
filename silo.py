"""The silo works east of the port: one advanced refinery, its chemical plants, two hubs of machines that need a fluid, all pipes by ring.py's lines.
usage: python silo.py SAVE   (what stands is read from occ-SAVE.txt)"""
import sys, ring
from ring import *
from parts import *
P4 = "NESW"
MOUTH = {     # own cells of the pipe mouths by direction, from the game (lua/fbox.lua): name -> [(N, E, S, W), ...]; the way out follows from the cell
    "oil-refinery": dict(water=((-1, 2), (-2, -1), (1, -2), (2, 1)), crude=((1, 2), (-2, 1), (-1, -2), (2, -1)), heavy=((-2, -2), (2, -2), (2, 2), (-2, 2)), light=((0, -2), (2, 0), (0, 2), (-2, 0)), gas=((2, -2), (2, 2), (-2, 2), (-2, -2))),
    "chemical-plant": dict(in1=((-1, -1), (1, -1), (1, 1), (-1, 1)), in2=((1, -1), (1, 1), (-1, 1), (-1, -1)), out1=((-1, 1), (-1, -1), (1, -1), (1, 1)), out2=((1, 1), (-1, 1), (-1, -1), (1, -1))),
    "assembling-machine-2": {"in": ((0, -1), (1, 0), (0, 1), (-1, 0)), "out": ((0, 1), (-1, 0), (0, -1), (1, 0))}}
WAY = {"oil-refinery": dict(water="SWNE", crude="SWNE", heavy="NESW", light="NESW", gas="NESW"), "chemical-plant": dict(in1="NESW", in2="NESW", out1="SWNE", out2="SWNE"), "assembling-machine-2": {"in": "NESW", "out": "SWNE"}}
OLD = [tuple(c) for n in ("labs8", "labs16") for l in [read_layout(f"{OUT}/{n}.fkp")] for e in l.entities.values() if e.name != "lab" for c in l.cells(CAT, e)]
OLD += [(x, y) for x in (61, 62) for y in (-23, -22, -21, -20)]      # and two old guards
OLD += [tuple(c) for l in [read_layout(f"{OUT}/bricks.fkp")] for e in l.entities.values() for c in l.cells(CAT, e)]      # the brick shop goes when the works come
T -= set(OLD)          # the first labs' poles go: these works stand on their ground
S = Lay("silo_works"); ring.L = S
def put(name, x, y, d=None, **a):
    for c in S.cells(name, x, y, d):
        if c in T or c in MINE: raise SystemExit(f"{name} {x},{y}: {c} is taken")
        MINE[c] = "m"
    S.add(name, x, y, d, **a); m = (name, x, y, d or "N")
    for k in MOUTH.get(name, ()): SHUT.add(mouth(m, k)[0])
    return m
def mouth(m, k):
    n, x, y, d = m; i = P4.index(d); a, b = MOUTH[n][k][i]; w = WAY[n][k][i]; own = (x + a, y + b); return (own[0] + D[w][0], own[1] + D[w][1]), own
def ins(x, y, to, kind="inserter", **a): MINE[x, y] = "m"; S.ins(x, y, to, kind, **a)
def net(first, *rest):
    """One fluid's pipes: from the first mouth to each other, later ones from the nearest plain pipe laid already."""
    laid = []; (c0, o0) = first
    for c, o in rest:
        best = None
        starts = [(c0, o0)] if not laid else [((p[0] + a, p[1] + b), p) for p in laid for a, b in D.values()]
        for s, sp in sorted(starts, key=lambda q: abs(q[0][0] - c[0]) + abs(q[0][1] - c[1]))[:14]:
            if not free(s): continue
            try: r = path(s, sp, c, o)
            except SystemExit: continue
            cost = sum(1 if n == "pipe" else 1.3 for n, *_ in r)
            if best is None or cost < best[0]: best = (cost, r)
        if best is None:
            for y in range(-40, -3): print(f"{y:4d} " + "".join("*" if (x, y) == c else {"p": "+", "ug": "u", "m": "M", "t": "t"}[MINE[x, y]] if (x, y) in MINE else "#" if (x, y) in T else "." for x in range(18, 66)))
            raise SystemExit(f"no pipe to {c}")
        # the first cell of the first run stays a plain pipe, so that later lines can start there
        if '-v' in sys.argv: print(c, best[1])
        lay(best[1]); laid += [q for n, q, _ in best[1] if n == "pipe"]
        if not laid: laid = []
    for q in list(MINE):
        if MINE[q] in ("p", "ug"): PIPE.add(q)
CX2, CY2, CX3, CY3 = map(int, sys.argv[2].split(",")) if len(sys.argv) > 2 and "," in sys.argv[2] else (46, -21, 53, -21)
A2 = "assembling-machine-2"
def hub(cx, cy,  W=None, N=None, E=None, So=None):
    """A requester and four machines round it, each (kind, recipe, direction)."""
    out = {}
    for k, v, dx, dy in (("W", W, -1, 0), ("N", N, 0, -1), ("E", E, 1, 0), ("S", So, 0, 1)):
        if not v: continue
        ins(cx + dx, cy + dy, k, "fast-inserter" if v[1] in ("processing-unit",) else "inserter"); out[k] = put(v[0], cx + 3 * dx, cy + 3 * dy, v[2], recipe=v[1])
    MINE[cx + 1, cy + 1] = "m"; S.pole(cx + 1, cy + 1); return out
if __name__ == "__main__":
    r1, r2 = ("oil-refinery", 24, -9, "N"), ("oil-refinery", 32, -9, "N")          # they stand: their recipe changes when all pipes lie
    for m in (r1, r2):
        for k in MOUTH["oil-refinery"]: SHUT.add(mouth(m, k)[0])
    cl = put("chemical-plant", 41, -21, "S", recipe="light-oil-cracking"); cl2 = put("chemical-plant", CX2, CY2, "S", recipe="light-oil-cracking"); ch = put("chemical-plant", CX3, CY3, "S", recipe="heavy-oil-cracking")
    lube = put("chemical-plant", 43, -27, "S", recipe="lubricant")
    sl = put("chemical-plant", 47, -27, "S", recipe="solid-fuel-from-light-oil")
    P = "passive-provider-chest"
    def chest(x, y, **a): MINE[x, y] = "m"; S.add(P, x, y)
    ins(49, -27, "E", **upto("solid-fuel", 300)); chest(50, -27)
    for x in range(50, 59):
        for y in range(-47, -38): MINE[x, y] = "m"          # the silo's own ground: rocket parts go in by hand from the two chests under it
    MINE[53, -34] = "m"; S.add("requester-chest", 53, -34, request_filters=req(electronic_circuit=80, advanced_circuit=12, engine_unit=8, solid_fuel=30, copper_plate=80, steel_plate=12, plastic_bar=30))
    a = hub(53, -34, W=(A2, "low-density-structure", None), N=(A2, "rocket-fuel", "W"), E=(A2, "processing-unit", "S"), So=(A2, "electric-engine-unit", "W"))
    ins(50, -36, "N", **upto("low-density-structure", 56)); chest(50, -37); ins(50, -38, "N")
    ins(55, -37, "E", **upto("rocket-fuel", 100))
    ins(56, -36, "N", **upto("processing-unit", 280)); chest(56, -37); ins(56, -38, "N")
    ins(55, -31, "E", **upto("electric-engine-unit", 260)); chest(56, -31)
    MINE[59, -26] = "m"; S.add("requester-chest", 59, -26, request_filters=req(sulfur=20, iron_plate=30, copper_plate=20, iron_ore=10, stone_brick=40, stone=40, coal=10))
    b = hub(59, -26, W=("chemical-plant", "sulfuric-acid", "N"), E=("chemical-plant", "battery", "N"), So=(A2, "concrete", "S"))
    ins(59, -27, "N", **filt("stone", "coal")); put("steel-furnace", 60, -28); ins(61, -29, "E", **upto("stone-brick", 400)); chest(62, -29)
    ins(61, -23, "E", **upto("concrete", 1100)); chest(62, -23); ins(62, -24, "S", **upto("battery", 80))
    pumps = [(c, d) for c, d in pump_places(GROUND) if -20 <= c[0] <= -8 and -60 <= c[1] <= -47 and free(c)]
    print("pumps", pumps[:6])
    w0 = next((c, d) for c, d in sorted(pumps, key=lambda q: -q[0][0]) if d in (0, 12)); c, d = w0
    MINE[c] = "m"; S.add("offshore-pump", c[0], c[1], P4[d // 4]); o = OPP[P4[d // 4]]; out = (c[0] + D[o][0], c[1] + D[o][1])
    GP = [(36, -15), (36, -16), (37, -39), (38, -39)]          # plain pipes of the works' gas
    def join(m): return min((((x + a, y + b), (x, y)) for x, y in GP for a, b in D.values() if free((x + a, y + b))), key=lambda q: abs(q[0][0] - m[0][0]) + abs(q[0][1] - m[0][1]))
    net(mouth(r1, "heavy"), mouth(r2, "heavy"), mouth(lube, "in1"), mouth(ch, "in2"))
    net(mouth(r1, "light"), mouth(r2, "light"), mouth(cl, "in2"), mouth(cl2, "in2"), mouth(ch, "out1"), mouth(sl, "in1"), mouth(a["N"], "in"))
    g = join(mouth(cl, "out1")); PIPE -= set(GP); net(g, mouth(cl, "out1"), mouth(cl2, "out1"))
    net((out, c), mouth(r1, "water"), mouth(r2, "water"), mouth(cl, "in1"), mouth(cl2, "in1"), mouth(ch, "in1"), mouth(b["W"], "in1"), mouth(b["S"], "in"))
    net(mouth(lube, "out1"), mouth(a["S"], "in"))
    net(mouth(b["W"], "out1"), mouth(a["E"], "in"), mouth(b["E"], "in1"))
    fac.STANDING[:] = []; FREE0 = Lay.free
    Lay.free = lambda s, n, x, y, d=None, extra=(): all(c not in T and c not in MINE for c in s.cells(n, x, y, d)) and FREE0(s, n, x, y, d, extra)
    S.cover(near=["blue", "blue_port", "port_ne"]); S.link(near=["blue", "blue_port", "port_ne", "stone1"]); print("silo_works: ok"); "-n" in sys.argv and sys.exit(); S.save()
    print("decon", *[f"{x},{y}" for x, y in OLD])
    t = Lay("taps"); t.ins(36, -43, "E", **upto("advanced-circuit", 200)); t.add("storage-chest", 37, -43); t.ins(40, -34, "S", **upto("plastic-bar", 200)); t.add("storage-chest", 40, -33)
    t.ins(-1, -42, "S", **upto("sulfur", 200)); t.add(P, -1, -41)
    t.ins(24, 34, "E", **{**filt("iron-ore"), **upto("iron-ore", 100)}); t.add(P, 25, 34); t.cover(near=["blue", "steel", "steel_b", "sc_red"]); t.link(near=["blue", "steel", "steel_b"]); t.save()
