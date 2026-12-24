"""A works routed by the toolkit: make_works.py blue|space -> out/NAME.fkp"""
import os, sys; NAME = sys.argv[1]; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + "/..")
from fk.api import *
force(research="none"); cat = Catalog.load()
d = elaborate(H + f"/{NAME}.fk"); t = asks(d); off = frozenset()
r = route(d, standing_layout(d), t, options=Options(keep_off=off, effort=Scoped(Effort(ground=True, lanes=True, inserters=("fast-inserter", "inserter", "long-handed-inserter")))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg[:220])
w = place_wires(d, r.layout, keep_off=off)
c = place_poles(w.layout, pole="medium-electric-pole", standing=[], keep_off=off)
L = merge(w.layout, c.layout); write_layout(L, H + f"/out/{NAME}.fkp")
from scripts.bill import bill_of
print({l.item: l.count for l in bill_of(L).lines})
