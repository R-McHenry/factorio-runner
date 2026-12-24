"""s15: the electromagnetic works, where four labs and the frame makers were: pipes by the toolkit's router (em.fk), hands, chests and poles by hand."""
from lib import *
from make_s9 import route_pipes, G
GONE = [(-46, -133, -39, -127), (-42, -121, -34, -118), (-43, -117, -36, -112), (-39, -119, -39, -119), (-38, -131, -38, -131)]      # what the plan takes away first (the pipe at x -35 and its undergrounds stay)
KEEPN = ("pipe", "pipe-to-ground", "lightning-rod", "roboport")
occ = {}
for l in open(os.path.join(HERE, "occupied.txt")):
    x, y, n = l.split(); x, y = int(x), int(y)
    if n not in KEEPN and any(a <= x <= c and b <= y <= d for a, b, c, d in GONE) and (n != POLE or (x, y) in ((-42, -118), (-38, -118), (-42, -114), (-38, -114), (-38, -131))): continue
    occ[(x, y)] = n
TAPS = [(-31, -112), (-46, -128)]
PET = {(-36, y) for y in range(-131, -122)} | {(x, -131) for x in range(-36, -30)}      # the petroleum's column goes under the ground: its place is wanted for the works' own pipes
for c in PET: occ.pop(c, None)
near = {(-36, -121), (-32, -130), (-30, -130), (-31, -131), (-37, -130), (-36, -131)}      # beside a pipe that stands: a new pipe there would join it
for l in open(os.path.join(HERE, "fluids.txt")):
    p = l.split(); c = (int(p[0]), int(p[1]))
    if c not in TAPS and c not in PET: near |= {(c[0] + dx, c[1] + dy) for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0))}
near -= {(-32, -112), (-32, -111), (-46, -129)}
if __name__ == "__main__":
    for p in ("P_-42_-118", "P_-38_-118", "P_-42_-114", "P_-38_-114", "P_-38_-131"): POLES.pop(p, None)
    L = Lay("s15_em")
    H = [(INS, -44, -129, "S", {}), (REQ, -44, -128, "N", reqs(copper_plate=20, plastic_bar=20, holmium_plate=20)), (INS, -43, -129, "N", limit("superconductor", 100)), (PASS, -43, -128, "N", dict(bar=4)),
        (INS, -40, -129, "S", {}), (REQ, -40, -128, "N", reqs(battery=10, electronic_circuit=20, holmium_plate=20, superconductor=20)), (INS, -39, -129, "N", limit("supercapacitor", 100)), (PASS, -39, -128, "N", dict(bar=4)),
        (INS, -30, -126, "S", {}), (REQ, -30, -125, "N", reqs(stone=20)),
        (INS, -35, -112, "E", {}), (REQ, -34, -112, "N", reqs(holmium_ore=20, stone=10)),
        (INS, -41, -115, "S", limit("holmium-plate", 800)), (PASS, -41, -116, "N", dict(bar=10)),
        (INS, -40, -116, "S", {}), (REQ, -40, -115, "N", reqs(supercapacitor=10, accumulator=10)), (INS, -39, -121, "S", limit("electromagnetic-science-pack", 1000)), (PASS, -39, -122, "N", dict(bar=8))]
    P15 = [(-43, -115), (-29, -125)]
    H += [("pipe", -31, -130, "N", {}), ("pipe-to-ground", -32, -130, "E", {}), ("pipe-to-ground", -35, -130, "W", {}), ("pipe", -36, -130, "N", {}), ("pipe-to-ground", -36, -129, "N", {}), ("pipe-to-ground", -36, -123, "S", {})]
    T = Lay("_t")
    for n, x, y, d, at in H:
        T.add(n, x, y, d)
        if (x, y) in occ and (x, y) != (-31, -130): print("!! s15: hand or chest on", occ[(x, y)], x, y)
    for x, y in P15:
        if (x, y) in occ and occ[(x, y)] != POLE: print("!! s15: pole on", occ[(x, y)], x, y)
    route_pipes(L, "em.fk", (set(occ) - set(TAPS)) | near | set(T.used) | set(P15), (-57, -134, -22, -110))
    for n, x, y, d, at in H: L.add(n, x, y, d, **at)
    if "-v" in sys.argv:
        off = set(occ) | near
        for y in range(-134, -108): print(f"{y:5d} " + "".join((L.used[(x, y)][:4] == "pipe" and ("u" if "ground" in L.used[(x, y)] else "+") or L.used[(x, y)][0].upper()) if (x, y) in L.used else "#" if (x, y) in occ else "~" if (x, y) in set(G.blocking()) else "," if (x, y) in near else "." for x in range(-58, -20)))
    L.pole(*P15); L.write()
    # the router called heavy, light and water routed though it had laid nothing (a tap that drives no rate passes as complete): these pipes are by hand
    keep = dict(POLES); M = Lay("_s15b_pipes")
    M.add("offshore-pump", -30, -132); M.pipe((-30, -131), (-29, -131)); M.pipe((-46, -131), (-46, -129))
    M.add("pipe-to-ground", -32, -111, "E"); M.add("pipe-to-ground", -37, -111, "W"); M.pipe((-38, -111), (-38, -111)); M.write()
