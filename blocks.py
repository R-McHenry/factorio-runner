"""The city's blocks, each a function of its place (column, row)."""
from busblock import *
def smelter(bi, bj, ore='iron-ore', out='iron-plate', n=24, furnace='steel-furnace', hand='fast-inserter', pairs=1, tier=RED):
    """pairs=2: a second ore station in the east and a second pair of rows, each pair to a wagon of its own"""
    b = Block(bi, bj, tier=tier, hand=hand)
    b.station_in('W', ['coal'], tier=YELLOW); b.station_in('N', [ore])
    if pairs == 2: b.station_in('E', [ore + '#2'])
    b.furnaces(ore, 'coal', out, n=n, furnace=furnace)
    if pairs == 2: b.furnaces(ore + '#2', 'coal', out + '#2', n=n, furnace=furnace); return b.build([out, out + '#2'])
    return b.build([out])
def redgreen(bi, bj):
    b = Block(bi, bj)
    b.station_in('W', ['copper-plate', 'electronic-circuit']); b.station_in('N', ['iron-plate'], tier=RED)
    b.row('iron-gear-wheel', 5, ['iron-plate'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('automation-science-pack', 13, ['copper-plate', 'iron-gear-wheel'])
    b.row('transport-belt', 1, ['iron-plate', 'iron-gear-wheel'], outhand='fast-inserter', inserter='fast-inserter')
    b.row('inserter', 3, ['iron-plate', 'iron-gear-wheel', 'electronic-circuit'], inserter='fast-inserter')
    b.row('logistic-science-pack', 14, ['inserter', 'transport-belt'])
    return b.build(['automation-science-pack', 'logistic-science-pack'])
def circuits(bi, bj, n=14, rows=2):
    b = Block(bi, bj, tier=YELLOW)
    b.station_in('W', ['iron-plate']); b.station_in('N', ['copper-plate'], tier=RED)
    o = ['electronic-circuit', 'electronic-circuit#2'][:rows]
    for k in o: b.circuits(n, out=k, out_tier=RED)
    return b.build(o)
def redcircuits(bi, bj):
    """100 a minute and more: cable, then red circuits; a second thing it makes nothing of"""
    b = Block(bi, bj)
    b.station_in('W', ['copper-plate', 'plastic-bar']); b.station_in('N', ['electronic-circuit'])
    b.row('copper-cable', 5, ['copper-plate'], inserter='fast-inserter', outhand='fast-inserter', out_tier=RED)
    b.row('advanced-circuit', 15, ['copper-cable', 'electronic-circuit', 'plastic-bar'], out='advanced-circuit')
    b.row('advanced-circuit', 15, ['copper-cable', 'electronic-circuit', 'plastic-bar'], out='advanced-circuit#2')
    return b.build(['advanced-circuit', 'advanced-circuit#2'])
def blue(bi, bj):
    """100 a minute: engines from steel and iron, packs from engines, red circuits and sulfur"""
    b = Block(bi, bj)
    b.station_in('W', ['advanced-circuit', 'sulfur']); b.station_in('N', ['iron-plate', 'steel-plate'])
    b.row('iron-gear-wheel', 2, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('pipe', 2, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('engine-unit', 15, ['steel-plate', 'iron-gear-wheel', 'pipe'])
    b.row('engine-unit', 9, ['steel-plate', 'iron-gear-wheel', 'pipe'])
    b.row('chemical-science-pack', 14, ['engine-unit', 'advanced-circuit', 'sulfur'])
    b.row('chemical-science-pack', 14, ['engine-unit', 'advanced-circuit', 'sulfur'])
    b.build(['chemical-science-pack'])
    for r in b.rows:                                                   # the last engine machine of each row works for the robots' stores
        if r['recipe'] == 'engine-unit': X = b.h + 1 + 3*r['n']; b.at('fast-inserter', X, r['y']+8, d=W); b.at('passive-provider-chest', X+1, r['y']+8, bar=5)
    return b
def purple(bi, bj):
    """100 a minute: rails, electric furnaces and productivity modules, all from the start"""
    b = Block(bi, bj)
    b.station_in('W', ['stone', 'stone-brick']); b.station_in('N', ['steel-plate', 'iron-plate']); b.station_in('E', ['electronic-circuit', 'advanced-circuit'])
    b.row('iron-stick', 4, ['iron-plate'], inserter='fast-inserter', outhand='fast-inserter')
    b.row('rail', 8, ['stone', 'steel-plate', 'iron-stick'], inserter='fast-inserter')
    b.row('electric-furnace', 6, ['steel-plate', 'stone-brick', 'advanced-circuit'])
    b.row('productivity-module', 12, ['electronic-circuit', 'advanced-circuit'])
    b.row('production-science-pack', 12, ['rail', 'electric-furnace', 'productivity-module'], inserter='fast-inserter')
    return b.build(['production-science-pack'])

def mine(bi, bj, ore, field, ns=(), ss=(), y0=14, y1=82, hand='fast-inserter', tier=YELLOW, drill='electric-mining-drill'):
    """columns of drills on a field: ns two belt columns (local x) that feed the N station, ss two for the S station.
    field: the set of ore cells (world)"""
    b = Block(bi, bj, tier=tier, hand=hand); b.drills = 0
    def shaft(c, up):
        top = bot = None
        for y in range(y0, y1-1, 3):
            for sx, d in ((-3, E), (1, W)):
                x, Y = b.c(c+sx, y)
                got = sum((x+i, Y+j) in field for i in range(-1, 4) for j in range(-1, 4))
                if got < 8: continue
                if any(c0 in b.L.occ for c0 in [(x+i, Y+j) for i in range(3) for j in range(3)]): continue
                b.L.at(drill, x, Y, 3, 3, d); b.drills += 1; top = y if top is None else top; bot = y+2
        return top, bot
    for side, cols in (('N', ns), ('S', ss)):
        if not cols: continue
        w, inn = b.cells(side); dx, dy = VEC[inn]; b.st.append((side, 'L', [ore]))
        for cs in w:
            for x, y in cs: b.at(b.hand, x, y, d=inn); b.at(b.chest, x+dx, y+dy); b.at(b.hand, x+2*dx, y+2*dy, d=inn)
        g = sorted([sorted(x for x, _ in cs) for cs in w]); yb = w[0][0][1] + 3*dy; L_, R_ = sorted(cols)
        up = side == 'N'
        def go(c, y_end, pts):
            t, bt = shaft(c, up); ys = bt if up else t
            b.path([(c, ys), (c, y_end)] + pts, tier=tier)
        gl, gr = g
        inwards = dy                                                  # the row further into the block
        # each shaft to its wagon, never crossing: both from the left, both from the right, or one from each side
        if L_ <= gl[0] and R_ >= gr[-1]: go(L_, yb, [(gl[-1], yb)]); go(R_, yb, [(gr[0], yb)])
        elif L_ > gr[0]:
            l = gl[-1] + 1; go(R_, yb, [(gr[0], yb)]) if False else None
            go(L_, yb+inwards, [(l, yb+inwards), (l, yb), (gl[0], yb)]); go(R_, yb, [(gr[0], yb)]); assert L_ > gr[-1]
        elif R_ < gl[0]:
            r = gl[-1] + 1; go(R_, yb, [(gl[-1], yb)]); go(L_, yb+inwards, [(r, yb+inwards), (r, yb), (gr[-1], yb)])
        else: raise ValueError(('shafts', cols, g))
    for (px, py) in PADS:
        if all(b.c(px+i, py+j) not in b.L.occ for i in range(4) for j in range(4)): b.at('roboport', px, py, 4, 4)
        else: b.notes.append(f'no room for the port at {px},{py}')
    return b
def store(b, side, items, bar=9):
    """a station whose chests are the robots' own (provider chests): what comes by rail is there for every workshop"""
    w, inn = b.cells(side); dx, dy = VEC[inn]; b.st.append((side, 'U', items))
    for cs in w:
        for x, y in cs: b.at(b.hand, x, y, d=(inn+8) % 16); b.at('passive-provider-chest', x+dx, y+dy, bar=bar)
def labs(bi, bj, doubles=2):
    """N: red and green (a wagon each), W: blue, E: purple, S: yellow. A lane of the bus carries two kinds, one a side."""
    b = Block(bi, bj); t = YELLOW
    w, inn = {}, {}
    for side, items in (('N', ['automation-science-pack', 'logistic-science-pack']), ('W', ['chemical-science-pack']), ('E', ['production-science-pack']), ('S', ['utility-science-pack'])):
        w[side], inn[side] = b.cells(side); dx, dy = VEC[inn[side]]; b.st.append((side, 'U', items))
        for cs in w[side]:
            for x, y in cs: b.at(b.hand, x, y, d=(inn[side]+8) % 16); b.at(b.chest, x+dx, y+dy); b.at(b.hand, x+2*dx, y+2*dy, d=(inn[side]+8) % 16)
    x1, x2, x3 = 19, 22, 25; h = 28
    for x, it in ((x1, 'RG'), (x2, 'BP'), (x3, 'Y')): b.lanes[it] = dict(x=x, y=18, taps=[], tier=t)
    f = lambda side: [[(x+3*VEC[inn[side]][0], y+3*VEC[inn[side]][1]) for x, y in cs] for cs in w[side]]
    n = sorted(f('N'), key=lambda c: min(c)[0]); A, B = (sorted(c[0] for c in q) for q in n); y = n[0][0][1]; l = A[-1]+1
    b.path([(A[-1], y), (x1-1, y), (x1-1, y+2)], last=E); b.path([(B[-1], y), (l, y), (l, y+1), (x1+1, y+1), (x1+1, y+2)], last=W); b.path([(x1, y+2), (x1, 17)])
    W_ = [c for q in f('W') for c in q]; ys = sorted(c[1] for c in W_); cx = W_[0][0]
    # blue comes up the west side and dives under the first lane
    b.path([(cx, ys[-1]), (cx, 12), (x1-2, 12)]); b.at('underground-belt', x1-1, 12, d=E, type='input'); b.at('underground-belt', x1+1, 12, d=E, type='output'); b.path([(x2-1, 12), (x2-1, 12)], last=E) if x2-1 > x1+1 else None
    E_ = [c for q in f('E') for c in q]; ys = sorted(c[1] for c in E_); cx = E_[0][0]
    b.path([(cx, ys[-1]), (cx, 11), (x2+1, 11), (x2+1, 12)], last=W); b.path([(x2, 12), (x2, 17)])
    S_ = [c for q in f('S') for c in q]; xs = sorted(c[0] for c in S_); ry = S_[0][1]
    b.path([(xs[0], ry), (cx-1, ry), (cx-1, 13), (x3, 13), (x3, 17)])
    y = 20; last = h + 3*((84-h)//3) - 1; m = (84-h)//3; b.labs = 0
    for k in range(doubles):
        # 0 far (Y), 1 near (BP), 2 hands, 3-5 labs, 6 hands, 7 middle belt (RG), 8 hands, 9-11 labs, 12 hands, 13 near (Y), 14 far (BP)
        for it, r in (('Y', 0), ('BP', 1), ('RG', 7), ('Y', 13), ('BP', 14)):
            b.tap(it, y+r); b.heads(h, y+r, it); b.path([(h, y+r), (last, y+r)])
        for i in range(m):
            x = h + 3*i
            for ly, hands in ((y+3, ((y+2, N, 1), (y+6, S, 0))), (y+9, ((y+12, S, 1), (y+8, N, 0)))):
                b.at('lab', x, ly, 3, 3); b.labs += 1
                for hy_, d, lng in hands:
                    b.at('inserter', x, hy_, d=d)
                    if lng: b.at('long-handed-inserter', x+1, hy_, d=d)
        y += 17
    for it, ln in b.lanes.items():
        taps = sorted(ln['taps']); x, y = ln['x'], ln['y']
        for i, q in enumerate(taps):
            if i == len(taps)-1: b.path([(x, y), (x, q), (x+1, q)]); 
            else:
                if y <= q-2: b.path([(x, y), (x, q-2)], last=S)
                b.at('splitter', x, q-1, 2, 1, S); b.path([(x+1, q), (x+1, q)], last=E); y = q
            b.across(x, q, t, it)
    for (px, py) in PADS: b.at('roboport', px, py+(2 if px == 10 and py == 13 else 1 if py == 13 else 0), 4, 4)
    return b

def fuel(b, c, field, side='N', y0=14, y1=50):
    """a shaft of drills on coal whose belt ends at the locomotive of a stop named Fuel"""
    f = b.frame(side); inn = f.inward; dx, dy = VEC[inn]
    cs = [tuple(v-o for v, o in zip(f.cell(a, 0), (b.ox, b.oy))) for a in (STOP-2, STOP-4)]
    b.st.append((side, 'F', ['Fuel'])); yb = cs[0][1] + 3*dy
    for x, y in cs: b.at('inserter', x, y, d=inn); b.at('iron-chest', x+dx, y+dy); b.at('inserter', x+2*dx, y+2*dy, d=inn)
    ys = []
    for y in range(y0, y1, 3):
        for sx, d in ((-3, E), (1, W)):
            x, Y = b.c(c+sx, y)
            if sum((x+i, Y+j) in field for i in range(-1, 4) for j in range(-1, 4)) < 8 or any(q in b.L.occ for q in [(x+i, Y+j) for i in range(3) for j in range(3)]): continue
            b.L.at('electric-mining-drill', x, Y, 3, 3, d); ys.append(y)
    xs = [x for x, _ in cs]; end = min(xs) if c > max(xs) else max(xs)
    b.path([(c, max(ys)+2 if dy > 0 else min(ys)), (c, yb), (end, yb)])
def steam(bi, bj, cols=18, water='W'):
    """Coal in the north, boilers both sides of a belt and two engines behind each: 1.8 MW a boiler. water: a pipe comes in at (12, y)"""
    b = Block(bi, bj); b.station_in('N', ['coal'], tier=RED); h = b.lanes['coal']['x'] + 3 + 4; X = h+1; b.water = []
    for y in (32, 62):                                       # the belt's row
        b.tap('coal', y); b.heads(h, y, 'coal'); b.path([(h, y), (X+3*cols-1, y)])
        for i in range(cols):
            x = X+3*i
            b.at('inserter', x+1, y-1, d=S); b.at('boiler', x, y-3, 3, 2, N); b.at('steam-engine', x, y-8, 3, 5); b.at('steam-engine', x, y-13, 3, 5)
            b.at('inserter', x+1, y+1, d=N); b.at('boiler', x, y+2, 3, 2, S); b.at('steam-engine', x, y+4, 3, 5); b.at('steam-engine', x, y+9, 3, 5)
        # water runs along the boilers' ends: the boiler row's back row is the one next to the hands
        for yy in (y-2, y+2): b.at('pipe', X-1, yy); b.water.append((X-1, yy))
        b.L.at('pipe', *b.c(X-1, y-1)) if False else None
    ln = b.lanes['coal']; ln['tier'] = RED
    b.path([(ln['x'], 18), (ln['x'], 30)], last=S, tier=RED); b.at('fast-splitter', ln['x'], 31, 2, 1, S); b.path([(ln['x']+1, 32), (ln['x']+1, 32)], last=E)
    b.path([(ln['x'], 32), (ln['x'], 62), (ln['x']+1, 62)], tier=RED)
    for t in (32, 62): b.path([(ln['x']+2, t), (h-1, t)], last=E)
    # one water main down x = X-2, dived under the coal belts; it comes in from the west on row 47
    x = X-2; tx = ln['x']
    def under(a, c, da, dc): b.at('pipe-to-ground', *a, d=da); b.at('pipe-to-ground', *c, d=dc)
    for y in (30, 34, 60, 64): b.at('pipe', x, y)
    under((x, 31), (x, 33), N, S); under((x, 61), (x, 63), N, S)
    for y in range(35, 60): b.at('pipe', x, y)
    under((tx-1, 47), (tx+2, 47), W, E)
    for q in range(tx+3, x): b.at('pipe', q, 47)
    b.inlet = b.c(tx-2, 47); return b

def chem(bi, bj, n=8, rows=2):
    """processing units: sulfuric acid made here from iron, sulfur and water (which comes in from the west on local row 15), then the units"""
    b = Block(bi, bj); b.station_in('W', ['iron-plate', 'sulfur']); b.station_in('N', ['electronic-circuit']); b.station_in('E', ['advanced-circuit'])
    b.acid(); R = [b.row('processing-unit', n, ['electronic-circuit', 'advanced-circuit'], inserter='fast-inserter', fluid=True) for _ in range(rows)]
    b.build(['processing-unit'])
    a = b.rows[0]; wx, wy = a['water']; ax, ay = a['acid'][1]; xe = max(r['pipe_end'][0] for r in R) + 1; yl = max(r['pipe_end'][1] for r in R)
    p = lambda x, y: b.at('pipe', x, y); u = lambda x, y, d: b.at('pipe-to-ground', x, y, d=d)
    # water: under the port and the station's belts, under the lanes, down to the plant
    u(6, 15, W); u(14, 15, E); u(15, 15, W); u(23, 15, E); u(24, 15, W); u(wx-1, 15, E)
    for y in range(15, wy): p(wx, y)
    b.inlet = b.c(5, 15); p(5, 15)
    # acid: along the row's foot and down the rows' ends
    for x in range(ax+1, xe+1): p(x, ay)
    for y in range(ay+1, yl+1): p(xe, y)
    return b
def yellow(bi, bj):
    """light structures and utility packs; the robot frames come by robot into requester chests beside their lane"""
    b = Block(bi, bj); b.station_in('W', ['copper-plate']); b.station_in('N', ['steel-plate', 'plastic-bar']); b.station_in('E', ['processing-unit'])
    x = b.lane('flying-robot-frame'); b.at('requester-chest', x, 16, request_filters=dict(sections=[dict(index=1, filters=[dict(index=1, name='flying-robot-frame', quality='normal', comparator='=', count=20)])])); b.at('fast-inserter', x, 17, d=N)
    b.row('low-density-structure', 14, ['steel-plate', 'plastic-bar', 'copper-plate'], inserter='fast-inserter')
    b.row('utility-science-pack', 8, ['low-density-structure', 'processing-unit', 'flying-robot-frame'], inserter='fast-inserter')
    b.build(['utility-science-pack'])
    X = b.h + 3*14; b.at('fast-inserter', X-1, 28, d=N); b.at('passive-provider-chest', X-1, 29, bar=6)      # the last machine's light structures are the robots' (for the rocket)
    for k in range(1, 8): b.at('fast-inserter', X-1-4*k, 28, d=N); b.at('passive-provider-chest', X-1-4*k, 29, bar=4)
    return b
