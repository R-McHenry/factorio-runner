"""draw18.py: the silo again, inside the wall this time."""
from draw17 import *
import sys
R = [(e[1] + 0, e[2]) for l in W.layers.values() for e in l.e.values() if e[0] == "roboport"]
def spots(w, h, x0, y0, x1, y1):
    return [(x, y) for y in range(y0, y1) for x in range(x0, x1) if all((a, b) not in W.occ and (a, b) not in HARD for a in range(x, x + w) for b in range(y, y + h))]
if __name__ == "__main__" and "spots" in sys.argv:
    print(spots(13, 15, 130, 0, 262, 130)[::15]); print(R)

for l in ("silo", "orbit"):                 # the first silo stood outside the wall and fell at 16h45
    pass
s2_ = W.layer("silo2"); SX, SY = 247, 86
s2_.put("rocket-silo", SX, SY, recipe="rocket-part", launch_to_orbit_automatically=True)
for dx in (-3, 0, 3):
    s2_.put("fast-inserter", SX + dx, SY - 5, "N"); s2_.put("requester-chest", SX + dx, SY - 6, **want(processing_unit=60, low_density_structure=60, rocket_fuel=60))
s2_.put("fast-inserter", SX + 1, SY - 5, "N"); s2_.put("requester-chest", SX + 1, SY - 6, **want(satellite=1))
s2_.cover(MP); s2_.write()
sb = W.layer("padbench")               # the first one's asking chest stood a tile outside every port's reach
bench(sb, 254, 24, "cargo-landing-pad", 1, dict(concrete=200, steel_plate=25, processing_unit=10), bar=1)
sb.cover(MP); sb.write()
em = W.layer("enginetap")               # blue science's engines stand full on their belt; the one maker of electric engines waited for engines
for y in (104, 106): em.put("fast-inserter", 138, y, "W", **below("engine-unit", 200)); em.put("passive-provider-chest", 139, y)
em.put("fast-inserter", 208, 77, "W"); em.put("requester-chest", 207, 77, **want(engine_unit=60))
em.cover(MP); em.write()
pf = Layer(W, "pufast")                 # one long hand gave each processing-unit maker 72 circuits a minute, 3.6 units' worth; the belt's end lies next to them
for x in (204, 211, 218, 225): pf.put("fast-inserter", x, 49, W.occ[(x, 49)][3], force=True)
pf.write()
g10 = W.layer("gunsw")                  # batteries ran short: guns with rounds by robot hold the western port meanwhile
guns_at(g10, [(-392, 176, 5), (-374, 176, 4), (-368, 188, 4), (-396, 190, 4), (-412, 176, 4), (-426, 188, 4)], kind="gun-turret"); g10.write()
ac = W.layer("acidhands")               # one long hand of sulfur held all acid, so all batteries, at 14 crafts a minute
W.occ.pop((192, 96), None)
for y in (96, 97): ac.put("transport-belt", 192, y, "S", force=True)
ac.put("long-handed-inserter", 190, 97, "E"); ac.cover(MP); ac.write()
wa = Layer(W, "westall")                # all that stands in the west but the poles (a pasted pole loses wires): laid again when a raid has passed
for l in list(W.layers.values()):
    for k, (n, x, y, d, a) in list(l.e.items()):
        if x < -330 and "pole" not in n and any(W.occ.get(c, [0] * 5)[4] == l.name for c in foot(n, x, y, d)): wa.e[k] = (n, x, y, d, a)
wa.write()
c1 = W.layer("creep1")                  # nine spawners stand 40 tiles east of the western copper: lasers within reach of the first four
guns_at(c1, [(-353, 194, 9)]); c1.cover(MP); c1.write()
