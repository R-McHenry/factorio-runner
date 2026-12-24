"""compile.py NAME X0,Y0,X1,Y1 [inserters]: route designs/NAME.fk inside a box on the board as it stands; -> layouts/NAME_raw.fkp"""
import sys, time, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.environ.setdefault("FK_PACK", "base-game")
from fk.api import *
def compile_(name, box, W, HARD, hands=("inserter", "long-handed-inserter", "fast-inserter"), tier="transport-belt", say=True, ground=True):

    force(research="all")
    H = os.path.dirname(os.path.abspath(__file__)); t0 = time.time()
    d = elaborate(f"{H}/designs/{name}.fk"); base = standing_layout(d); cat = Catalog.load()
    mine = {tuple(c) for e in base.entities.values() for c in base.cells(cat, e)}
    hit = [c for c in mine if c in W.occ or c in HARD]
    if hit: print("  OVERLAP", [(c, W.occ.get(c, ("ground",))[0]) for c in sorted(hit)[:8]])
    x0, y0, x1, y1 = box
    ring = {(x, y) for x in range(x0 - 12, x1 + 13) for y in range(y0 - 12, y1 + 13) if not (x0 <= x <= x1 and y0 <= y <= y1)}
    off = frozenset((ring | set(W.occ) | set(HARD)) - mine)
    t = asks(d)
    r = route(d, base, t, options=Options(keep_off=off, effort=Scoped(Effort(lanes=True, ground=ground, inserters=hands, tier=tier))))
    j = judge(d, r.layout, t, routed=r)
    f = [x for x in (*d.findings, *j.findings) if not x.warning]
    w = place_wires(d, r.layout, keep_off=off)
    print(name, "complete" if j.verdict.complete else j.verdict, len(r.layout.entities), "pieces", f"{time.time()-t0:.0f}s")
    for x in f[:12]: print("   ", x.code, x.where, x.msg[:260])
    write_layout(w.layout, f"{H}/layouts/{name}_raw.fkp"); return w.layout, j
if __name__ == "__main__":
    import importlib
    b = importlib.import_module(sys.argv[3] if len(sys.argv) > 3 else "draw3"); compile_(sys.argv[1], tuple(map(int, sys.argv[2].split(","))), b.W, b.HARD)
