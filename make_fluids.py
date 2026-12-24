"""Routes the pipes of fluids.fk; make_ship.py takes the pipes from out/fluids.fkp."""
import os, sys
sys.path[:0] = ["/home/runner/factorio-toolkit"]
from fk.api import *
H = os.path.dirname(os.path.abspath(__file__))
force(research="all")
d = elaborate(H + "/fluids.fk")
for f in d.findings: print("design", f.code, f.where, f.msg[:300])
base = standing_layout(d); t = asks(d); cat = Catalog.load()
off = {(x, y) for x in (-2, -1) for y in range(-62, -7)}
own = {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
r = route(d, base, t, options=Options(keep_off=frozenset(off - own), effort=Scoped(Effort(ground=True))))
j = judge(d, r.layout, t, routed=r)
print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:300])
write_layout(r.layout, H + "/out/fluids.fkp")
