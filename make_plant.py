from lib import *
import dataclasses
force(research="none")
d = elaborate(os.path.join(HERE, "plant.fk")); g = [x for x in d.findings if not x.warning]; print(g)
r = route(d, standing_layout(d), asks(d), options=Options(effort=Scoped(Effort(ground=False))))
j = judge(d, r.layout, asks(d), routed=r); print(j.verdict, [f.msg for f in j.findings if not f.warning])
w = place_wires(d, r.layout).layout
write_layout(w, os.path.join(OUT, "plant.fkp"))
