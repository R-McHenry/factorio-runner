import sys; sys.path.insert(0, "..")
from fk.api import *
force(research="all")
d = elaborate("oil2.fk"); print([f.msg for f in d.findings if not f.warning][:9])
g = read_terrain("ground/ground-home.txt"); cat = Catalog.load(); off = set(g.blocking()) | g.cliffs
box = lambda x0, y0, x1, y1: {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
# what stands (poles, hands, chests, belts), and where hands and belts of the new works go
import re
for l in open("stands.txt"): n, x, y = l.split(); x, y = int(x), int(y); off |= box(x - 2, y - 2, x + 1, y + 1) if n == "roboport" else {(x, y)}
off |= box(17, -43, 23, -38) | box(17, -41, 200, -40) | box(27, -43, 27, -38)
off |= box(34, -37, 36, -37) | box(38, -35, 38, -34) | box(30, -20, 30, -20) | box(34, -20, 34, -20) | box(30, -14, 30, -14) | box(34, -14, 34, -14) | box(26, -18, 38, -16) | box(38, -30, 38, -15) | box(38, -31, 41, -31)
off |= box(40, -39, 41, -33) | box(42, -35, 90, -20) | box(-36, -36, -8, 6) | box(-40, -7, 60, 3) | box(39, -30, 41, 30)
base = standing_layout(d, "out/oil_raw.fkp"); off -= {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
t = asks(d); r = route(d, base, t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(ground=True, lanes=True))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
write_layout(r.layout, "out/oil2_raw.fkp")
