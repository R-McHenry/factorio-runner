"""draw13.py: more batteries, more panels."""
from draw12 import *
b2 = W.layer("bat2")
for y in (100, 101, 102): b2.put("pipe", 200, y)
for x in range(201, 211): b2.put("pipe", x, 102)
for x in (201, 205, 209): bench(b2, x, 104, "battery", 2000, dict(iron_plate=20, copper_plate=20), m="chemical-plant", bar=11)
b2.cover(MP); b2.write()
s2 = W.layer("sunmake")
for k, (r, n, a) in enumerate([("solar-panel", 150, dict(copper_plate=80, steel_plate=80, electronic_circuit=240)), ("solar-panel", 150, dict(copper_plate=80, steel_plate=80, electronic_circuit=240)), ("accumulator", 150, dict(iron_plate=30, battery=75)),
                               ("solar-panel", 150, dict(copper_plate=80, steel_plate=80, electronic_circuit=240)), ("laser-turret", 60, dict(steel_plate=60, battery=36, electronic_circuit=60))]):
    bench(s2, 143 + 4 * k, 140, r, n, a, bar=5)
s2.cover(MP); s2.write()
zw = W.layer("lasersw"); guns_at(zw, [(-416, 229, 5), (-416, 218, 4), (-416, 204, 5), (-402, 234, 4), (-386, 230, 4), (-382, 214, 4), (-396, 188, 4)]); zw.cover(MP); zw.write()
open(H + "/plans/mil.inc", "w").write("".join(f"  carry military-science-pack 6 in @{LX + 3 * k},{y} --name lab\n" for k in range(NL) for y in (70, 76)))
hs = W.layer("homesteel")               # the eastern steel to the head of the bus's steel row: the mall and the chest makers stood without
del W.occ[(178, -18)]; hs.put("splitter", 178, -19, "W")
hs.path([(177, -19), (175, -19), (175, -29), (47, -29), (47, 34), (80, 34)]); hs.write()
open(H + "/plans/milrep.inc", "w").write("".join(f"on mil{k}{y} repeat 8m when have military-science-pack >= 112 do carry military-science-pack 4 in @{LX + 3 * k},{y} --name lab\n" for k in range(NL) for y in (70, 76)))
