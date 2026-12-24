"""One way to compile every fk drawing of this run: compile_(name, text, box, ...) -> out/NAME.fkp"""
import os, sys, time
CH = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.dirname(CH)]
from fk.api import *
from scripts.bill import bill_of
def rect(x0, y0, x1, y1): return {(x, y) for x in range(x0, x1+1) for y in range(y0, y1+1)}
def compile_(name, text, box, ground="out/ground4.txt", keep=(), research=("automation-2", "fast-inserter"), hands=("inserter", "fast-inserter", "long-handed-inserter"), stands="out/stands.json", poles=True, show=12, lanes=True, tier="transport-belt"):
    os.chdir(CH); force(research=list(research))
    st = read_reading(stands); cat = Catalog.load(); g = read_terrain(ground) if ground else None
    off = set(keep)
    if g: off |= set(g.blocking()) | g.cliffs
    for e in st.layout.entities.values(): off |= set(st.layout.cells(cat, e))
    x0, y0, x1, y1 = box
    off |= rect(x0-8, y0-8, x1+8, y1+8) - rect(*box)
    open(f"out/{name}.fk", "w").write(text)
    d = elaborate(f"out/{name}.fk"); t = asks(d)
    for f in list(d.findings)[:show]: print(f.code, f.where, f.msg)
    base = standing_layout(d); mine = {c for e in base.entities.values() for c in base.cells(cat, e)}
    if mine & off: print("OVERLAP", sorted(mine & off)[:9])
    t0 = time.time()
    r = route(d, base, t, options=Options(keep_off=frozenset(off-mine), effort=Scoped(Effort(lanes=lanes, ground=True, inserters=tuple(hands), tier=tier))))
    j = judge(d, r.layout, t, routed=r); print(name, j.verdict, round(time.time()-t0), "s")
    n = 0
    for f in j.findings:
        if not f.warning and n < show: print(" ", f.code, f.where, f.msg[:230]); n += 1
    lay = r.layout
    write_layout(lay, f"out/{name}_bare.fkp")
    if poles:
        l2, ps, _ = join_standing(r.layout, st)
        c = place_poles(l2, pole="medium-electric-pole", standing=ps, keep_off=frozenset(off))
        for f in list(c.findings)[:6]: print("  pole:", f.code, f.where, f.msg[:150])
        lay = merge(r.layout, c.layout)
    write_layout(lay, f"out/{name}.fkp")
    print({l.item: l.count for l in bill_of(lay).lines})
    return j
