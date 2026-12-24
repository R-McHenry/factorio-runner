"""Routes the engine pipes of stern.fk; make_ship.py takes them from out/stern.fkp."""
import os, sys
sys.path[:0] = ["/home/runner/factorio-toolkit"]
from fk.api import *
H = os.path.dirname(os.path.abspath(__file__))
force(research="all")
d = elaborate(H + "/stern.fk")
for f in d.findings: print("design", f.code, f.where, f.msg[:300])
base = standing_layout(d); t = asks(d); cat = Catalog.load()
off = {(x, y) for x in range(-2, 6) for y in range(36, 57)} | {(x, y) for x in range(-24, 24) for y in (52, 53)} | {(x, y) for x in range(-24, -5) for y in range(36, 37)} | {(-7, y) for y in (54, 55)} | {(x, y) for x in (-5, -4, -3) for y in range(53, 57)}
off |= {(x, y) for x in range(-24, 24) for y in range(63, 70)} | {(x, y) for x in list(range(-24, -13)) + list(range(13, 25)) for y in range(36, 64)}
own = {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
r = route(d, base, t, options=Options(keep_off=frozenset(off - own), effort=Scoped(Effort(ground=True))))
j = judge(d, r.layout, t, routed=r)
print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:300])
write_layout(r.layout, H + "/out/stern.fkp")
