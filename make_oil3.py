import sys; sys.path.insert(0, "..")
from fk.api import *
force(research="all")
d = elaborate("oil3.fk"); print([f.msg for f in d.findings][:9])
box = lambda x0, y0, x1, y1: {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
# hands, belts and poles of the plastic row; the column of the coal line; room for poles between the tanks and crackers
off = box(100, 0, 107, 60) | box(108, 1, 134, 6) | box(115, 13, 115, 28) | box(121, 13, 121, 28) | box(117, 28, 117, 34) | box(125, 28, 125, 34) | {(117, 8), (123, 8), (117, 7), (123, 7)}
t = asks(d); r = route(d, standing_layout(d), t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(ground=True, lanes=True))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:200])
write_layout(r.layout, "out/oil3_raw.fkp")
