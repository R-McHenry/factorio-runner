"""plant.fkp: the starter plant, compiled by the toolkit; its poles come from make.py"""
from lay import *
from fk.api import *
force(research="none"); d = elaborate(os.path.join(HERE, "plant.fk"))
off = (WET | CLIFF) - {(94, 86)}
r = route(d, standing_layout(d), asks(d), options=Options(keep_off=frozenset(off), effort=Scoped(Effort(lanes=False, ground=False)))); j = judge(d, r.layout, asks(d), routed=r)
print(j.verdict); [print(f.code, f.where, f.msg) for f in j.findings if not f.warning]
w = place_wires(d, r.layout, keep_off=frozenset(off))
write_layout(w.layout, os.path.join(OUT, "plant.fkp"))
