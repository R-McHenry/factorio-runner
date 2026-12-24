import os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from fk.api import *
force(research="none")
stands = read_reading("out/start.json")
ground = read_terrain("out/ground.txt")
cat = Catalog.load()
off = set(ground.blocking()) | ground.cliffs | ground.trees
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
d = elaborate("plant.fk"); t = asks(d)
r = route(d, standing_layout(d), t, options=Options(keep_off=off))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg)
wired = place_wires(d, r.layout, keep_off=off)
layout, poles, roboports = join_standing(wired.layout, stands)
cover = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=off)
for f in cover.findings: print(f)
write_layout(merge(layout, cover.layout), "out/plant.fkp")
