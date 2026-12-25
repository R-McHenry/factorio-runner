"""The city: what stands in which block, its stations and its trains.  python challenge/city.py bill|draw|paste ...

Station names: 'L item' loads, 'U a+b' takes a in the front wagon and b in the rear one ('U a': both), 'Fuel' fills the locomotive."""
import sys; sys.path[:0] = ['challenge/lib', 'challenge', '.']
from cluster import *; from blocks import *; from oilblock import oil
import json
FIELD = {}
def field(ore):
    if not FIELD:
        for ln in open('challenge/ore.txt'):
            n, x, y = ln.split(); FIELD.setdefault(n, set()).add((int(x), int(y)))
    return FIELD[ore]
def coalmine(i, j):
    b = mine(i, j, 'coal', field('coal'), ss=(69, 77), y0=33, y1=82, tier=RED); fuel(b, 87, field('coal'), 'N', 14, 25); north_load(b); split_feed(b); return b
def third_shaft(b, c=87, y0=26, y1=68, yb=87, to=78):
    """the lower half of the fuel shaft and more drills under it run south, into the second shaft's turn"""
    F = field('coal'); ys = []
    for y in range(y0, y1, 3):
        for sx, d in ((-3, E), (1, W)):
            X, Y = b.c(c+sx, y)
            if sum((X+i, Y+j) in F for i in range(-1, 4) for j in range(-1, 4)) < 8 or any(q in b.L.occ for q in [(X+i, Y+j) for i in range(3) for j in range(3)]): continue
            b.L.at('electric-mining-drill', X, Y, 3, 3, d); ys.append(y); b.drills += 1
    b.path([(c, min(ys)), (c, yb), (to, yb)], tier=RED)
def north_load(b, c=87, y0=26, y1=68):
    """the shaft goes on south under the fuel shaft's drills and all of it runs north, past the wagons of the train at the fuel stop: the second loading platform"""
    F = field('coal'); ys = []
    for y in range(y0, y1, 3):
        for sx, d in ((-3, E), (1, W)):
            X, Y = b.c(c+sx, y)
            if sum((X+i, Y+j) in F for i in range(-1, 4) for j in range(-1, 4)) < 8 or any(q in b.L.occ for q in [(X+i, Y+j) for i in range(3) for j in range(3)]): continue
            b.L.at('electric-mining-drill', X, Y, 3, 3, d); ys.append(y); b.drills += 1
    top = min(y for x, y in ((x-b.ox, y-b.oy) for (x, y), v in b.L.occ.items() if 'belt' in str(v)) if x == c); low = max(y for (x, y) in ((x-b.ox, y-b.oy) for (x, y), v in b.L.occ.items() if 'belt' in str(v)) if x == c)
    b.path([(c, max(ys)+2), (c, low+1)], last=N, tier=RED)
    for e in b.L.ents:
        if 'transport-belt' in e['name'] and int(e['position']['y']//1)-b.oy <= low and (int(e['position']['x']//1)-b.ox == c or int(e['position']['y']//1)-b.oy == top): e['name'] = 'fast-transport-belt'
    w, inn = b.cells('N'); dx, dy = VEC[inn]
    e0 = min(x-b.ox for (x, y), v in b.L.occ.items() if 'belt' in str(v) and y-b.oy == top); b.path([(e0-1, top), (min(x for cs in w for x, _ in cs), top)], tier=RED)
    for cs in w:
        for x, y in cs: b.at(b.hand, x, y, d=inn); b.at(b.chest, x+dx, y+dy, bar=13); b.at(b.hand, x+2*dx, y+2*dy, d=inn)
def split_feed(b, l=57, x0=50, mid=53, yb=87):
    """the first shaft goes round to the front wagon's far end on a belt of its own: one belt for all three shafts was the limit"""
    X = lambda x: x + b.ox + .5; Y = lambda y: y + b.oy + .5
    for e in b.L.ents:
        p = e['position']
        if 'belt' in e['name'] and p['y'] == Y(yb) and X(x0+1) <= p['x'] <= X(mid): e['direction'] = E
        if 'belt' in e['name'] and p['y'] == Y(yb) and p['x'] == X(l): e['direction'] = W
        if 'belt' in e['name'] and p['y'] == Y(yb-1) and p['x'] == X(l): e['direction'] = W
    b.path([(l-1, yb-1), (x0, yb-1), (x0, yb)], last=E, tier=RED)
def copper0(i, j):
    b = mine(i, j, 'copper-ore', field('copper-ore'), ns=(36, 44), y0=11, y1=34); store(b, 'W', ['iron-plate', 'copper-plate'], 25)
    store(b, 'S', ['steel-plate']); store(b, 'E', ['electronic-circuit', 'advanced-circuit']); return b
def steam0(i, j): b = steam(i, j, cols=21); store(b, 'W', ['plastic-bar']); return b
S_ = dict(furnace='stone-furnace', tier=YELLOW)
PLAN = {      # (column, row): how the block is made
    (1, 0): ('oil', oil),
    (0, 0): ('steam', steam0),
    (2, 0): ('iron mine', lambda i, j: mine(i, j, 'iron-ore', field('iron-ore'), ns=(31, 59), ss=(50, 68))),
    (0, 1): ('copper mine', copper0),
    (1, 1): ('iron smelter', lambda i, j: smelter(i, j, 'iron-ore', 'iron-plate', furnace='stone-furnace', tier=YELLOW, pairs=2)),
    (2, 1): ('copper smelter', lambda i, j: smelter(i, j, 'copper-ore', 'copper-plate', furnace='stone-furnace', tier=RED, pairs=1)),
    (2, 2): ('coal mine', coalmine),
    (1, 2): ('circuits', lambda i, j: circuits(i, j)),
    (0, 2): ('steel', lambda i, j: smelter(i, j, 'iron-plate', 'steel-plate', furnace='stone-furnace', pairs=1, tier=YELLOW)),
}
PLAN.update({      # phase B: columns 3 and 4
    (3, 0): ('copper mine 2', lambda i, j: mine(i, j, 'copper-ore', field('copper-ore'), ns=(50, 58), ss=(42, 66))),
    (4, 1): ('iron mine 2', lambda i, j: mine(i, j, 'iron-ore', field('iron-ore'), ns=(72, 80), ss=(56, 64))),
    (3, 1): ('copper smelter 2', lambda i, j: smelter(i, j, 'copper-ore', 'copper-plate', pairs=2, furnace='stone-furnace', tier=RED)),
    (4, 0): ('red circuits', redcircuits),
    (3, 2): ('red and green', redgreen),
    (4, 2): ('blue', blue),
})
PLAN.update({      # phase C: rows 3 and 4.  Blocks with many lanes stand on even rows, where the S station is on the right.
    (0, 3): ('steel 2', lambda i, j: smelter(i, j, 'iron-plate', 'steel-plate', pairs=2, **S_)),
    (1, 3): ('labs', labs),
    (2, 3): ('circuits 2', circuits),
    (3, 3): ('iron smelter 2', lambda i, j: smelter(i, j, 'iron-ore', 'iron-plate', pairs=2, **S_)),
    (0, 4): ('purple', purple),
    (1, 4): ('red circuits 2', redcircuits),
    (3, 4): ('iron mine 3', lambda i, j: mine(i, j, 'iron-ore', field('iron-ore'), ns=(50, 58), ss=(42, 66))),
})
PLAN.update({      # phase D: iron was the limit
    (4, 3): ('iron smelter 3', lambda i, j: smelter(i, j, 'iron-ore', 'iron-plate', pairs=2, **S_)),
    (2, 4): ('red circuits 3', redcircuits),
    (4, 4): ('iron smelter 4', lambda i, j: smelter(i, j, 'iron-ore', 'iron-plate', pairs=2, **S_)),
})
NORTH = [(0, -1), (0, -2)]      # phase E: north of the steam plant, one column: (0,-1) processing units, (0,-2) yellow packs
PLAN.update({(0, -1): ('processing units', chem), (0, -2): ('yellow', yellow)})
BOX = json.load(open('challenge/box.json')) if __import__('os').path.exists('challenge/box.json') else [2, 2]
DEPOTS = 60
OUTER = [(i, 5, 'N') for i in range(5)] + [(-1, j, 'E') for j in (2, 3, 4)] + [(5, j, 'W') for j in range(5)] + [(-1, -1, 'E'), (-1, -2, 'E'), (1, -1, 'W'), (1, -2, 'W'), (0, -3, 'S')]      # depots on the outer side of the ring street: with 21 for 47 trains an empty train held the steam plant's stop and the city went dark
def segs(): return box_segs(0, 0, *BOX) + [q for q in box_segs(0, -2, 0, -1) if q not in box_segs(0, 0, *BOX)]
def phase(): return [(i, j) for i in range(BOX[0]+1) for j in range(BOX[1]+1)] + NORTH
def clean(it): return it.split('#')[0]
def stations(b):
    r = []
    for side, k, items in b.st:
        its = []
        for q in items:
            if clean(q) not in its: its.append(clean(q))
        r.append((side, 'Fuel' if k == 'F' else ('L ' if k == 'L' else 'U ') + '+'.join(its)))
    return r
STACK = {'iron-ore': 50, 'copper-ore': 50, 'coal': 50, 'stone': 50, 'sulfur': 50, 'electronic-circuit': 200, 'advanced-circuit': 200, 'processing-unit': 100, 'engine-unit': 50}
ENOUGH = {'advanced-circuit+sulfur': ('advanced-circuit', 2000), 'electronic-circuit+advanced-circuit': ('advanced-circuit', 3000), 'copper-plate+electronic-circuit': ('copper-plate', 8000), 'steel-plate+iron-plate': ('steel-plate', 5000),
    'iron-plate+steel-plate': ('iron-plate', 5000), 'copper-plate+plastic-bar': ('plastic-bar', 6000), 'stone+stone-brick': ('stone', 5000), 'iron-plate+sulfur': ('sulfur', 1500), 'steel-plate+plastic-bar': ('plastic-bar', 3000)}      # two items to a stop: it is open while the scarce one is below this
SCARCE = {'electronic-circuit': 15000, 'advanced-circuit': 2500, 'processing-unit': 600}      # one-item stops that would swallow what others wait for
def stops(c, b):
    """the block's train stops.  A stop where one item is unloaded counts its chests and is open only while a whole train's load has room."""
    for (side, name), (s_, k, items) in zip(stations(b), b.st):
        g = Seg(*b.sides[side][:3]); sd = b.sides[side][3]; x, y = g.at(STOP, OFF*sd + 2)
        kw = dict(station=name, manual_trains_limit=1, **(dict(priority=200) if PLAN[c][0].startswith('steam') else dict(priority=120) if PLAN[c][0].startswith('oil') else {})); its = {clean(q) for q in items}
        w, inn = b.cells(side); dx, dy = VEC[inn]; cs = {b.c(cx+dx, cy+dy) for q in w for cx, cy in q}
        ch = [e for e in b.L.ents if 'chest' in e['name'] and (int(e['position']['x']//1), int(e['position']['y']//1)) in cs]
        if k == 'L':
            for e in ch: e['bar'] = 13      # twelve stacks a chest: the first wagon's chests must not swallow the whole belt
        if k == 'U' and len(its) == 1:
            it = next(iter(its)); room = sum((e.get('bar') or (48 if 'provider' in e['name'] else 32)) - (1 if e.get('bar') else 0) for e in ch)*STACK.get(it, 100)
            n = max(room - 90*STACK.get(it, 100), room//3); n = min(n, SCARCE.get(it, n))
            kw['control_behavior'] = dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name=it, type='item'), constant=n, comparator='<'))
        if k == 'U' and '+'.join(clean(q) for q in items) in ENOUGH:
            it, n = ENOUGH['+'.join(clean(q) for q in items)]; kw['control_behavior'] = dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name=it, type='item'), constant=n, comparator='<'))
        
        if k == 'U' and PLAN[c][0].startswith('steam') and 'coal' in its: kw['manual_trains_limit'] = 2      # one at a time brought 1,600 coal a minute, 107 MW burns more
        t = b.L.add('train-stop', x, y, g.d, 2, 2, **kw)
        if 'control_behavior' in kw:
            ch.sort(key=lambda e: (e['position']['x'], e['position']['y']))
            for p, q in zip(ch, ch[1:]): b.L.wires.append([p['entity_number'], 1, q['entity_number'], 1])
            near = min(ch, key=lambda e: abs(e['position']['x']-x)+abs(e['position']['y']-y)); b.L.wires.append([near['entity_number'], 1, t['entity_number'], 1])
def make(cells, streets=None):
    """the yard (rails, stops, street poles) round `cells` and the blocks themselves"""
    B = {c: PLAN[c][1](*c) for c in cells if c in PLAN}
    Y = Yard()
    for s in streets or [s for c in cells for s in box_segs(*c, *c)]: Y.seg(*s)
    Y.streets()
    for c, b in B.items():
        for side, name in stations(b): Y.station(*b.sides[side], name, stop=False)
        stops(c, b)
    OCC = {k for b in B.values() for k in b.L.occ}
    for x, y in list(Y.poles):
        if any((x+i, y+j) in OCC for i in (-1, 0) for j in (-1, 0)): del Y.poles[x, y]      # a street pole a block's belt needs the place of
    # depots: sidings on sides no station uses, where nothing of the block (nor of its neighbour's platform) stands
    n = 0
    for c in cells:
        for side in 'NSWE':
            sd = block(*c)[side]
            if sd[:3] not in Y.segs or any(tuple(sd) == tuple(b.sides[s_[0]]) for q, b in B.items() for s_ in b.st if q == c): continue
            g = Seg(*sd[:3]); cells_ = {(int(x//1)+i, int(y//1)+j) for a in range(S0, S3+1) for x, y in [g.at(a, OFF*sd[3])] for i in (-2, -1, 0, 1, 2) for j in (-2, -1, 0, 1, 2)}
            occ = B[c].L.occ if c in B else {}
            if any(k in occ for k in cells_) or n >= DEPOTS: continue
            Y.station(*sd, 'Depot'); n += 1
    if len(cells) > 20:
        for i, j, side in OUTER: Y.station(*block(i, j)[side], 'Depot'); n += 1
    Y.depots = n
    return Y, B
if __name__ == '__main__':
    bx = list(map(int, sys.argv[1:3])) or BOX; cells = phase()
    Y, B = make(cells, segs()); L = Y.out(); T = dict(L.bill())
    print('yard', L.clash[:3], 'depots', Y.depots, L.bill())
    for c, b in B.items():
        poles(b.L); print(c, PLAN[c][0], 'clash', b.L.clash[:4], 'dark', b.L.unpowered[:3], 'parts', b.L.pole_parts, b.notes, 'drills', getattr(b, 'drills', ''), stations(b))
        for k, v in b.L.bill().items(): T[k] = T.get(k, 0) + v
    print(dict(sorted(T.items(), key=lambda a: -a[1])))
