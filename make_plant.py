from fac import *
import fac
k = Lay("kit"); k.add("roboport", 8, 8)
for x in (8, 12, 16):
    for y in (15, 19): k.add("solar-panel", x, y)
for y in (15, 19): k.add("accumulator", 21, y)
for p in ((8, 11), (10, 14), (14, 14), (10, 18), (14, 18), (21, 13), (21, 17)): k.pole(*p)
for x in (2, 3, 4):
    for y in (8, 9): k.add("storage-chest", x, y)
k.save()
force(research="none")
d = elaborate(HERE + "/plant.fk"); t = asks(d); stands = read_reading(HERE + "/kit.json")
o = set(HARD)
r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(o - {tuple(c) for e in standing_layout(d).entities.values() for c in standing_layout(d).cells(CAT, e)})))
j = judge(d, r.layout, t, routed=r); print(j.verdict); [print(f.code, f.msg) for f in j.findings if not f.warning]
w = place_wires(d, r.layout, keep_off=frozenset(o))
layout, poles, ports = join_standing(w.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=frozenset(o))
write_layout(merge(layout, c.layout), OUT + "/plant.fkp"); print([f.msg for f in c.findings])
