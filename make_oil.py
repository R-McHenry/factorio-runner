"""Compiles oil.fk round everything the rings draw. Writes out/oil_raw.fkp, which make_all.py takes in."""
import sys; from make_white import *
from fk.api import *
force(research="none"); cat = Catalog.load()
g = read_terrain(HERE + "/ground.txt"); off = set(g.blocking())
for l in open(OUT + "/plant.fkp"):
    w = l.split()
    if w[0] == "e":
        x, y = map(int, w[3].split(",")); r = 0 if w[2] in ("pipe", "medium-electric-pole", "inserter", "requester-chest", "heat-pipe") else 2
        for a in range(-r, r + 1):
            for b in range(-r, r + 1): off.add((x + a, y + b))
        if w[2] == "pipe": off |= {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}
off |= set(L.at) | {(x, y) for x in range(-3, 22) for y in range(2, 22)}
d = elaborate(HERE + "/oil.fk"); base = standing_layout(d)
off -= {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
t = asks(d); r = route(d, base, t, options=Options(keep_off=frozenset(off), effort=Scoped(Effort(lanes=True, ground=True))))
j = judge(d, r.layout, t, routed=r); print(j.verdict)
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg)
write_layout(r.layout, OUT + "/oil_raw.fkp")
import collections; print(collections.Counter(e.name for e in r.layout.entities.values()))
