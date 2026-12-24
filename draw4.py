"""draw4.py: the mall's second line, bricks, the kit's oil, red circuits and blue packs."""
from draw3 import *
import compile as C
MP = "medium-electric-pole"
def routed(name, box, src="draw", pole=MP, bar=None, chest=None, filters={}, **k):
    """a design routed on the board as it stands (kept in layouts/NAME_raw.fkp; again when the design or the box changed), taken in and given poles"""
    import hashlib
    txt = open(f"{H}/designs/{name}.fk").read() + open(f"{H}/designs/cells.fk").read() + repr((box, sorted(k.items()), sorted(c for c in W.occ if box[0] <= c[0] <= box[2] and box[1] <= c[1] <= box[3])))
    h = hashlib.sha1(txt.encode()).hexdigest(); f = f"{OUT}/{name}_raw.fkp"; m = f + ".sha"
    if not (os.path.exists(f) and os.path.exists(m) and open(m).read() == h):
        C.compile_(name, box, W, HARD, **k); open(m, "w").write(h)
    l = take(name + "_raw")
    if bar:
        for key, (n, x, y, d, a) in l.e.items():
            if n == "passive-provider-chest":
                a["bar"] = bar
                if (x, y) in filters: a.update(want(**{filters[(x, y)].replace('-', '_'): 1}))
                if chest: l.e[key] = (chest, x, y, d, a); W.occ[(x, y)] = (chest, x, y, d, l.name)
    l.cover(pole); l.write(); return l
def swap(l, n, x, y, d, **a):
    """a splitter put over a standing belt"""
    for c in foot(n, x, y, d):
        if c in W.occ and W.occ[c][0].endswith("transport-belt"): del W.occ[c]
    l.put(n, x, y, d, **a)
# ---- the mall's second line, its lower machines on the first line's chests
m2 = W.layer("mall2"); M2 = Mall(m2, MX, MY - 13)
# it is the first line's belts led round its east end: the inner one (iron | gears) comes back on row -4, the outer (circuits | steel) on row -5
m2.path([(MX + 31, 8), (127, 8), (127, -4), (MX - 2, -4)]); m2.path([(MX + 31, 9), (128, 9), (128, -5), (MX - 2, -5)])
PR = "passive-provider-chest"
M2.cell("b", 0, "pumpjack", 6, far=True, ask=dict(pipe=20))
M2.cell("b", 1, "oil-refinery", 4, far=True, ask=dict(pipe=20, stone_brick=20))
M2.cell("b", 2, "chemical-plant", 12, far=True, ask=dict(pipe=10))
M2.cell("b", 3, "storage-tank", 6, far=True)
M2.cell("b", 4, "steel-furnace", 100, near=False, far=True, ask=dict(stone_brick=40))
M2.cell("b", 5, "radar", 4, far=True)
M2.cell("b", 6, "solar-panel", 20, far=True)
M2.cell("b", 7, "fast-transport-belt", 200)
M2.poles(8, MP); m2.cover(MP); m2.write()
# ---- bricks for the mall: one furnace on the stone chest
bk = W.layer("brick1")
bk.put("inserter", 63, -7, "E"); bk.put("stone-furnace", 62, -6); bk.put("inserter", 60, -7, "E", **below("stone-brick", 200)); bk.put("active-provider-chest", 59, -7)
bk.put("inserter", 61, -5, "S"); bk.put("requester-chest", 61, -4, **want(coal=10)); bk.cover(SP_); bk.write()

# ---- oil
ol = routed("oil1", (-8, -46, 60, -11), pole=MP)
of = W.layer("oilfeed")
swap(of, "splitter", 33, 49, "W"); of.path([(32, 49), (32, 45), (34, 45), (34, -10)])
of.write()
# the bus on: circuits, steel, iron and copper have their belts; sulfur on 38, plastic on 39, red circuits on 37
bl = W.layer("blueway")
bl.path([(36, -10), (36, 39), (83, 39), (83, 83)]); bl.path([(38, -10), (38, 38), (84, 38), (84, 83)])
t = tap(bl, ST, 84); bl.path([t, (85, 83)])
bl.path(south(tap(bl, GC, 84), 83)); bl.path(south(tap(bl, FE1, 85), 83)); bl.path(south(tap(bl, CU1, 86), 83))
bw = routed("blue", (83, 84, 158, 117), pole=MP)
bl.path([(90, 83), (90, 37), (130, 37)])
bl.path([(157, 100), (163, 100), (163, 91)]); bl.put("splitter", 164, 90, "N")
bl.path([(163, 89), (163, 79), (LX - 2, 79)]); bl.path([(164, 89), (164, 67), (LX - 2, 67)])
for k in range(NL): bl.put("inserter", LX + 3 * k, 68, "N"); bl.put("inserter", LX + 3 * k, 78, "S")
bl.cover(MP); bl.write()
