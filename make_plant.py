"""The kit's 20 MW plant, as `fk help start` has it, with its poles joined to the kit's."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/..")
from fk.api import *
cat = Catalog.load(); force(research="none")
stands = read_reading(H + "/kit.json"); g = read_terrain(H + "/ground-home.txt")
off = set(g.blocking()) | set(g.cliffs)
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
d = elaborate(H + "/plant.fk"); t = asks(d); base = standing_layout(d)
off = frozenset(off)
r = route(d, base, t, options=Options(keep_off=off)); j = judge(d, r.layout, t, routed=r)
print(j.verdict); [print(f.code, f.where, f.msg) for f in j.findings if not f.warning]
w = place_wires(d, r.layout, keep_off=off)
layout, poles, ports = join_standing(w.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=off)
write_layout(merge(layout, c.layout), H + "/out/plant.fkp")
from scripts.bill import bill_of
print({l.item: l.count for l in bill_of(w.layout).lines}, len(c.layout.entities))
