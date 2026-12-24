"""growth.py: pits, mines and smelters. Each works has a net of its own (`iron`, `copper`): its belts are read whole, and drills and furnaces run on what the belts hold."""
from base import *
BOARD = {}
def read_belt(e): e.attrs.update(circuit_read_hand_contents=True, circuit_contents_read_mode=2); return e

def ports(w):
    with w.stage("ports"):
        for x, y in ((-12, 14), (-19, 19), (-19, 27), (-19, 35), (-19, 43), (-22, 50), (-26, 56),      # west, past the ring's left end
                     (36, 12), (36, 20), (36, 28), (36, 32), (39, 38), (42, 44),                       # east, to the coal
                     (38, 1), (45, -2), (49, -5), (56, -9)): w.pole(x, y, "main")                      # north-east, to the stone
        w.put("roboport", -23, 45); w.put("roboport", 37, 36); w.put("roboport", 52, -2)

def chestpit(w, st, item, cx, cy, n, dirs="NSEW", limit=400):
    """Up to four electric drills dropping into one provider chest; each stops at `limit` in the store."""
    with w.stage(st):
        w.put("passive-provider-chest", cx, cy)
        for d in dirs[:n]:
            dx, dy = V[d]; w.put("electric-mining-drill", cx + 2 * dx, cy + 2 * dy, OPP[d], logi=(item, "<", limit))

def smelter(w, st, plate, ore, at, flow, pdir, rows, net, cap_p, cap_o=200, item_coal="coal"):
    """at(u, v) -> cell. Feeds run +u on v=0 and v=10 (ore one lane, coal the other), plates on v=5 towards `pdir`.
    rows: {v0: [(stage, first k, last k)]}. Furnace k stands at u = 2k+1, 2k+2."""
    A = lambda v: "+v" == v
    dirs = {"+u": flow, "-u": OPP[flow]}; o0, o1 = at(0, 0), at(0, 1); vd = next(k for k, d in V.items() if d == (o1[0] - o0[0], o1[1] - o0[1])); dirs["+v"], dirs["-v"] = vd, OPP[vd]
    for v0, parts in rows.items():
        s = 1 if v0 == 0 else -1; away, back = ("+v", "-v") if s == 1 else ("-v", "+v")
        for stg, k0, k1 in parts:
            with w.stage(stg):
                for k in range(k0, k1):
                    u = 2 * k + 1
                    for du in (0, 1): w.put("transport-belt", *at(u + du, v0), dirs["+u"])
                    w.put("inserter", *at(u, v0 + s), dirs[back])                 # picks from the feed
                    cs = [at(u + a, v0 + s * b) for a in (0, 1) for b in (2, 3)]
                    w.put("stone-furnace", max(c[0] for c in cs), max(c[1] for c in cs), on=(plate, "<", cap_p), wire="red:" + net)
                    w.put("inserter", *at(u, v0 + s * 4), dirs[back])              # picks from the furnace
                    if k % 3 == 1 or k == k1 - 1 and k % 3 == 0 and k1 == parts[-1][2]: w.pole(*at(u + 1, v0 + s), net)

def mine(w, ore, net, at, rows, cap, flow, sides=(1, -1), skip=()):
    """Drills on both sides of a belt that runs -u. Drill rows at u = 7j+2, 7j+5; poles at 7j."""
    o0, o1 = at(0, 0), at(0, 1); vd = next(k for k, d in V.items() if d == (o1[0] - o0[0], o1[1] - o0[1]))
    for stg, js in rows:
        with w.stage(stg):
            for j in js:
                if j == 0: w.pole(*at(0, 1), net)
                w.pole(*at(7 * j + 7, 1), net)
                for u in range(7 * j, 7 * j + 7): w.put("transport-belt", *at(u, 0), flow)
                for du in (2, 5):
                    for s in sides:
                        if (j, du, s) in skip: continue
                        w.put("electric-mining-drill", *at(7 * j + du, 2 * s), OPP[vd] if s == 1 else vd, on=(ore, "<", cap), wire="red:" + net)

def iron(w):
    at = lambda u, v: (-27 - u, 48 + v)
    with w.stage("iron1"):
        w.put("transport-belt", -26, 58, "W"); read_belt(w.put("transport-belt", -27, 58, "W", wire="red:iron"))
        w.put("requester-chest", -29, 60, request_filters=request(coal=100)); w.put("inserter", -29, 59, "S", on=("coal", "<", 112), wire="red:iron")
        w.belt([(-27, 66), (-27, 59)]); w.pole(-26, 61, "iron")
        a = w.belt([(-39, 53), (-21, 53), (-21, 37)]); read_belt(a[4]); w.hang(a[4], "red", "iron")
        w.put("inserter", -20, 41, "W", logi=("iron-plate", "<", 400)); w.put("passive-provider-chest", -19, 41)
    with w.stage("iron2"): w.belt([(-59, 53), (-40, 53)])
    smelter(w, "", "iron-plate", "iron-ore", at, "W", "E", {10: [("iron1", 0, 6), ("iron2", 6, 16)]}, "iron", 250)
    mine(w, "iron-ore", "iron", lambda u, v: (-27 + v, 67 + u), [("iron1", (0,)), ("iron2", (1, 2))], 116, "N")

def copper(w):
    at = lambda u, v: (-32 + v, 41 - u)
    with w.stage("copper1"):
        w.put("transport-belt", -32, 42, "N"); read_belt(w.put("transport-belt", -32, 41, "N", wire="red:copper"))
        w.put("requester-chest", -34, 39, request_filters=request(coal=100)); w.put("inserter", -33, 39, "W", on=("coal", "<", 88), wire="red:copper")
        w.belt([(-35, 36), (-35, 41), (-33, 41)]); w.pole(-23, 31, "copper")
        a = w.belt([(-27, 40), (-27, 16), (-21, 16), (-21, 29)]); read_belt(a[6]); w.hang(a[6], "red", "copper")
        w.put("inserter", -20, 22, "W", logi=("copper-plate", "<", 400)); w.put("passive-provider-chest", -19, 22)
    smelter(w, "", "copper-plate", "copper-ore", at, "N", "N", {0: [("copper1", 0, 6), ("copper2", 6, 12)]}, "copper", 250)
    mine(w, "copper-ore", "copper", lambda u, v: (-36 - u, 36 + v), [("copper1", (0,)), ("copper2", (1,))], 90, "E")

def pits(w):
    chestpit(w, "coal", "coal", 46, 50, 2); chestpit(w, "stone", "stone", 60, -12, 2)
    with w.stage("coal"): w.pole(44, 50, "main")
    with w.stage("stone"): w.pole(58, -12, "main")

def benches(w):
    """The benches' poles and the opening's machines, as they stand."""
    with w.stage("=open"):
        for x, y in ((25, 4), (31, 4), (25, 8), (31, 8), (-2, 6), (-6, 9), (25, 0), (31, 0), (25, 12), (31, 12)): w.pole(x, y, "main")

def grown():
    w = World(G); kit(w); benches(w); ports(w); pits(w); iron(w); copper(w)
    return w

if __name__ == "__main__":
    w = grown(); w.write()
    for s in w.stages: print(s, w.bill(s))
