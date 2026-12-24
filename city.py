"""The city: what stands in which block, its stations and its trains.  python challenge/city.py bill|draw|paste ...

Station names: 'L item' loads, 'U a+b' takes a in the front wagon and b in the rear one ('U a': both), 'Fuel' fills the locomotive."""
import sys; sys.path[:0] = ['challenge/lib', 'challenge', '.']
from cluster import *; from blocks import *
import json
FIELD = {}
def field(ore):
    if not FIELD:
        for ln in open('challenge/ore.txt'):
            n, x, y = ln.split(); FIELD.setdefault(n, set()).add((int(x), int(y)))
    return FIELD[ore]
def coalmine(i, j):
    b = mine(i, j, 'coal', field('coal'), ss=(69, 77), y0=33, y1=82); fuel(b, 87, field('coal'), 'N', 14, 48); return b
def copper0(i, j):
    b = mine(i, j, 'copper-ore', field('copper-ore'), ns=(36, 44), y0=11, y1=34); store(b, 'W', ['iron-plate', 'copper-plate']); return b
PLAN = {      # (column, row): how the block is made
    (0, 0): ('steam', lambda i, j: steam(i, j)),
    (2, 0): ('iron mine', lambda i, j: mine(i, j, 'iron-ore', field('iron-ore'), ns=(31, 59), ss=(50, 68))),
    (0, 1): ('copper mine', copper0),
    (1, 1): ('iron smelter', lambda i, j: smelter(i, j, 'iron-ore', 'iron-plate', furnace='stone-furnace', tier=YELLOW, pairs=2)),
    (2, 1): ('copper smelter', lambda i, j: smelter(i, j, 'copper-ore', 'copper-plate', furnace='stone-furnace', tier=YELLOW, pairs=1)),
    (2, 2): ('coal mine', coalmine),
    (1, 2): ('circuits', lambda i, j: circuits(i, j)),
    (0, 2): ('red and green', lambda i, j: redgreen(i, j)),
}
def clean(it): return it.split('#')[0]
def stations(b):
    r = []
    for side, k, items in b.st:
        its = []
        for q in items:
            if clean(q) not in its: its.append(clean(q))
        r.append((side, 'Fuel' if k == 'F' else ('L ' if k == 'L' else 'U ') + '+'.join(its)))
    return r
OWN = {('steam', 'U coal'): 'U coal power'}      # the power stations' coal has trains of its own
def make(cells, streets=None):
    """the yard (rails, stops, street poles) round `cells` and the blocks themselves"""
    B = {c: PLAN[c][1](*c) for c in cells if c in PLAN}
    Y = Yard()
    for s in streets or [s for c in cells for s in box_segs(*c, *c)]: Y.seg(*s)
    Y.streets()
    for c, b in B.items():
        for side, name in stations(b): Y.station(*b.sides[side], OWN.get((PLAN[c][0], name), name))
    return Y, B
if __name__ == '__main__':
    cells = [(i, j) for i in range(3) for j in range(3)]
    Y, B = make(cells, box_segs(0, 0, 2, 2)); L = Y.out(); T = dict(L.bill())
    print('yard', L.clash[:3], L.bill())
    for c, b in B.items():
        poles(b.L); print(c, PLAN[c][0], 'clash', b.L.clash[:4], 'dark', b.L.unpowered[:3], 'parts', b.L.pole_parts, b.notes, 'drills', getattr(b, 'drills', ''), stations(b))
        for k, v in b.L.bill().items(): T[k] = T.get(k, 0) + v
    print(dict(sorted(T.items(), key=lambda a: -a[1])))
