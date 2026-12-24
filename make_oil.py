import sys; sys.path.insert(0, "..")
from fk.api import *
force(research="all")
d = elaborate("oil.fk"); print([f.msg for f in d.findings if not f.warning][:5])
g = read_terrain("ground/ground-home.txt"); cat = Catalog.load(); off = set(g.blocking()) | g.cliffs
off |= {(x, y) for x in range(17, 30) for y in range(-43, -38)} | {(x, -37) for x in (17, 18, 19, 23, 24, 25)}     # hands and chests of the plastic and sulfur plants
off |= {(x, y) for x in range(-20, -7) for y in range(-20, 6)} | {(x, y) for x in range(-40, 60) for y in range(-7, 3)}
base = standing_layout(d); off -= {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
t = asks(d); r = route(d, base, t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(ground=True, lanes=True))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
write_layout(r.layout, "out/oil_raw.fkp")
