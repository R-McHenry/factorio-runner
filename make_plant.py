import sys; sys.path.insert(0, ".."); 
from fk.api import *
force(research="none")
d = elaborate("plant.fk"); stands = read_reading("ground/kit.json"); cat = Catalog.load()
g = read_terrain("ground/ground-home.txt"); off = set(g.blocking()) | g.cliffs | g.trees
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
off |= {(x, y) for x in range(-30, 40) for y in range(0, 60)} - {(x, 0) for x in range(-9, 9)}
t = asks(d); r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off)))
print(judge(d, r.layout, t, routed=r).verdict)
w = place_wires(d, r.layout, keep_off=frozenset(off))
off -= {(x, y) for x in range(-2, 10) for y in range(0, 14)}
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
layout, poles, ports = join_standing(w.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=frozenset(off))
print(c.findings)
write_layout(merge(layout, c.layout), "out/plant.fkp")
for l in open("out/plant.fkp"):
    if "pole" in l and l[0] == "e": print(l.strip())
