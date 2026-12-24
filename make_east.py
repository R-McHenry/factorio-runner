"""The eastern iron line. Home's iron is dug out by hour 28 and the rust field thins; the spidertron found two million at (290,-53). Sixteen drills
lay ore on one belt that runs round the base and joins the blue ring just before its iron furnaces (bottom run). Like the copper line it is no
ring and feeds no machine: the ore gets onto the sushi belt at its end, whose last belt hears the stretch it joins and the ring's guard."""
from make_north import *
EY, EX, ED = -52, 90, 95
for p in (275, 282, 289, 296):
    L.pole(p, EY - 1, tag="east.line")
    for x in (p + 2, p + 5): L.put("electric-mining-drill", x, EY - 2, "S", tag="east.drills"); L.put("electric-mining-drill", x, EY + 2, "N", tag="east.drills")
def ebelts(cells, d):
    for x, y in cells: L.put("transport-belt", x, y, d, tag="east.belt")
ebelts([(x, EY) for x in range(302, EX, -1)], "W"); ebelts([(EX, y) for y in range(EY, ED)], "S"); ebelts([(x, ED) for x in range(EX, -9, -1)], "W"); ebelts([(-9, 95), (-9, 94), (-9, 93)], "N")
# a second row north of it (hour 43: all sixteen ran and it was not enough); it flows east and into the head of the first
for p in (275, 282, 289, 296):
    L.pole(p, EY - 9, tag="east.line")
    for x in (p + 2, p + 5): L.put("electric-mining-drill", x, EY - 10, "S", tag="east.drills"); L.put("electric-mining-drill", x, EY - 6, "N", tag="east.drills")
L.pole(303, EY - 9, tag="east.line"); ebelts([(x, EY - 8) for x in range(276, 304)], "E"); ebelts([(304, y) for y in range(EY - 8, EY)], "S"); ebelts([(304, EY), (303, EY)], "W")
EPORTS = ((81, 45), (129, 0), (177, -25), (225, -45), (270, -48))
for x, y in EPORTS: L.put("roboport", x, y, tag="east.port")
way = [(62, 45), (78, 47), (127, 3), (175, -22), (223, -42), (267, -46), (275, -53)]
L.pole(303, EY - 1, tag="east.line")
for a, b in zip(way, way[1:]): L.line(a, b, tag="east.line", step=7.8)
# the sun field: 42 fuel cells are left at hour 30, and none can be made here. By day three hundred panels carry the base; the reactor keeps the nights
L.pole(133, 8, tag="sun")
for i in range(5):
    for j in range(7):
        x, y = 134 + 9 * i, 9 + 9 * j; L.pole(x - 1, y - 1, tag="sun"); L.put("accumulator", x + 1, y + 1, tag="sun")
        for a in (-3, 0, 3):
            for b in (-3, 0, 3):
                if a or b: L.put("solar-panel", x + a, y + b, tag="sun")
EG = (L.put("transport-belt", -9, 92, "N", tag="east.gate", circuit_enabled=True, circuit_condition=cond("iron-ore", "<", 23)), (-9, 91))
def gates_all():
    m = sys.modules.get("make_field") or sys.modules["__main__"]; extra = [(getattr(m, n), r) for n, r in (("CG", K), ("IG", R), ("UG", U)) if hasattr(m, n)]
    rings = [B, R, B] + [r for _, r in extra]; GATES.append(EG); GATES.extend(g for g, _ in extra); gates(rings)
    # the last belts hear their ring's guard too: with the ring at its limit no ore gets on
    for (g, c), ring in zip(GATES, rings):
        x, y = L.e[g]["x"], L.e[g]["y"]; near = min((k for k, r in L.poles.items() if r == ring.name), key=lambda k: math.dist((L.e[k]["x"], L.e[k]["y"]), (x, y)))
        if math.dist((L.e[near]["x"], L.e[near]["y"]), (x, y)) < 9: L.w.append(f"w 0 red {g} {near}")
        else: print("  no guard near", g)
if __name__ == "__main__":
    from fk.api import read_terrain
    b = set().union(*(read_terrain(HERE + f"/ground{k}.txt").blocking() for k in ("", "_north", "_east")))
    L.wire_up(); [L.even(r) for r in (R, K, B, W, U)]; gates_all(); L.powered(); L.check(b)
