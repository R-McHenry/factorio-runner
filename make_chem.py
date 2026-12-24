"""Compiles chem.fk: python -m fk compile challenge/make_chem.py. Writes out/chem.fkp (pipes, belts, hands, machines) with its poles."""
import os, sys, time
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from fk.api import *
force(research=["automation-2", "fast-inserter"])
stands = read_reading("out/stands.json"); ground = read_terrain("out/ground4.txt"); cat = Catalog.load()
ports = [(8, 8), (52, -14), (88, 30), (134, 30), (40, 30)]
reach = lambda c: any(abs(c[0]-x) < 54 and abs(c[1]-y) < 54 for x, y in ports)
pl = [q for q in pump_places(ground) if reach(q[0]) and q[0][1] < -20]
(sx, sy), sd = max(pl, key=lambda q: q[0][0] + 0.2*q[0][1]); print("pump", sx, sy, sd)
off = set(ground.blocking()) | ground.cliffs | {c for r in ground.rocks.values() for c in r}
for e in stands.layout.entities.values(): off |= set(stands.layout.cells(cat, e))
B = (-30, -66, 152, 8)
off |= {(x, y) for x in range(B[0]-6, B[2]+7) for y in range(B[1]-6, B[3]+7) if not (B[0] <= x <= B[2] and B[1] <= y <= B[3])}
off |= {(x, y) for x in range(108, 114) for y in range(4, 9)} | {(x, y) for x in range(140, 146) for y in range(4, 9)}
off |= {(x, y) for x in range(-1, 24) for y in range(1, 9)} | {(x, y) for x in range(20, 72) for y in range(-2, 9)}
open("out/chem.fk", "w").write(open("chem.fk.in").read().replace("SXV", str(sx)).replace("SYV", str(sy)).replace("SRV", str(sd//4)))
d = elaborate("out/chem.fk"); t = asks(d)
for f in d.findings: print(f.code, f.where, f.msg)
base = standing_layout(d); mine = {c for e in base.entities.values() for c in base.cells(cat, e)}
print("overlap", sorted(mine & off)[:9])
t0 = time.time()
r = route(d, base, t, options=Options(keep_off=frozenset(off - mine), effort=Scoped(Effort(lanes=True, ground=True, inserters=("inserter", "fast-inserter", "long-handed-inserter"), tier="transport-belt"))))
j = judge(d, r.layout, t, routed=r); print(j.verdict, round(time.time()-t0), "s")
for f in j.findings:
    if not f.warning: print(f.code, f.where, f.msg)
layout, poles, robo = join_standing(r.layout, stands)
cover = place_poles(layout, pole="medium-electric-pole", standing=poles, keep_off=frozenset(off))
for f in list(cover.findings)[:8]: print(f)
write_layout(merge(r.layout, cover.layout), "out/chem.fkp")
from scripts.bill import bill_of
print({l.item: l.count for l in bill_of(merge(r.layout, cover.layout)).lines})
