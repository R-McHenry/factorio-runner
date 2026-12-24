"""The kit's reactor, routed by the toolkit on the start's own ground -> out/plant.fkp"""
import os, subprocess, sys
from g import G, HERE, ROOT
from fk.api import *
g = G("bench", save="start")
gr = os.path.join(ROOT, ".game", "ground.txt")
st = os.path.join(ROOT, ".game", "stands.json")
fk = [sys.executable, "-m", "fk"]
F = ["--sim", "--folder", g.folder]
for a in (["terrain", "read", "-60,-60,40,40", "-o", gr], ["read", "-o", st]):
    print(subprocess.run(fk + a + F, cwd=ROOT, capture_output=True, text=True).stdout[-300:])
force(research="none")
d = elaborate(os.path.join(HERE, "designs", "plant.fk"))
t = asks(d)
ground = read_terrain(gr)
stands = read_reading(st)
cat = Catalog.load()
off = set(ground.blocking()) | ground.cliffs | ground.trees
for e in stands.layout.entities.values():
    off |= set(stands.layout.cells(cat, e))
off |= {(x, y) for x in range(-60, 30) for y in range(10, 40)}
r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off)))
j = judge(d, r.layout, t, routed=r)
print(j.verdict, [(f.code, f.msg) for f in j.findings if not f.warning][:5])
w = place_wires(d, r.layout, keep_off=off)
layout, poles, ports = join_standing(w.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=off)
print(c.findings[:3])
write_layout(merge(layout, c.layout), os.path.join(HERE, "out", "plant.fkp"))
