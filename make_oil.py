"""The home oil works, routed by the toolkit: pipes, hands, poles. Reads what stands from out/stands.json."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/..")
from fk.api import *
cat = Catalog.load(); force(research="none")
stands = read_reading(H + "/stands_oil.json"); g = read_terrain(H + "/ground-home.txt")
off = set(g.blocking()) | set(g.cliffs)
for e in stands.layout.entities.values():
    c = set(stands.layout.cells(cat, e)); off |= c
    if e.name in ("pipe", "pipe-to-ground"): off |= {(x + a, y + b) for x, y in c for a in (-1, 0, 1) for b in (-1, 0, 1)}
places = [(c, d) for c, d in pump_places(g) if -20 <= c[0] <= 0 and c[1] > -56 and c not in off]
(px, py), d = min(places, key=lambda p: (p[0][0] - 5) ** 2 + (p[0][1] + 25) ** 2); print("pump", px, py, d)
src = open(H + "/oil.fk").read().replace("PX", str(px)).replace("PY", str(py)).replace("rot PR", f"rot {d // 4}")
open(H + "/out/oil_placed.fk", "w").write(src)
off = frozenset(off)
D = elaborate(H + "/out/oil_placed.fk"); t = asks(D)
r = route(D, standing_layout(D), t, options=Options(keep_off=off, effort=Scoped(Effort(ground=True, lanes=False, inserters=("inserter", "long-handed-inserter")))))
j = judge(D, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
layout, poles, ports = join_standing(r.layout, stands)
c = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=off)
for f in c.findings: print("poles:", f.msg[:160])
write_layout(merge(layout, c.layout), H + "/out/oil.fkp")
from scripts.bill import bill_of
print({l.item: l.count for l in bill_of(r.layout).lines}, "poles", len(c.layout.entities))
