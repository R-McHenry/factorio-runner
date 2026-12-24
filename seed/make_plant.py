import os, sys
sys.path.insert(0, '.')
from fk.api import *
H='challenge/seed/'
ground = read_terrain(H+'ground.txt'); stands = read_reading(H+'stands0.json')
pl = [p for p in pump_places(ground)]
pl = [(c, d) for c, d in pl if d == 4 and 0 <= c[1] <= 30]
pl.sort(key=lambda p: abs(p[0][0]-36) + abs(p[0][1]-16)); print(pl[:5])
(px, py), dd = pl[0]
src = open(H+'plant.fk').read().replace('@PX@', str(px)).replace('@PY@', str(py)).replace('@R@', str(dd//4))
open(H+'plant_at.fk', 'w').write(src)
cat = Catalog.load(); off = set(ground.blocking()) | set(ground.trees)
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
force(research="none")
d = elaborate(H+'plant_at.fk'); t = asks(d)
r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off)))
print(judge(d, r.layout, t, routed=r).verdict)
w = place_wires(d, r.layout, keep_off=off)
layout, poles, ports = join_standing(w.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=off)
print([str(f) for f in c.findings][:5])
write_layout(merge(layout, c.layout), H+'plant.fkp')
for f in judge(d, r.layout, t, routed=r).findings: print(f.code, f.where, str(f.msg)[:300])
for f in r.findings[:5] if hasattr(r,'findings') else []: print(f)
