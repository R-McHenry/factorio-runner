"""One block of the city: stations on its sides, a small bus down its left part, rows of machines to the right of it.

Local cells 0..95 from the block's north-west node (the middle of the street tracks is 0).  In: the N, E and W sides, one
item to a station or one to each wagon.  Out: the S side, likewise.  Lanes stand 3 apart from x=16 and run south; a row taps
the lanes it needs, crossing the others underground, and gives its product to a lane of its own that starts there."""
from grid import *
UG = {'transport-belt': 'underground-belt', 'fast-transport-belt': 'fast-underground-belt'}
SP = {'transport-belt': 'splitter', 'fast-transport-belt': 'fast-splitter'}
YELLOW, RED = 'transport-belt', 'fast-transport-belt'
PADS = [(10, 13), (58, 13), (10, 61)]
class Block:
    def __init__(s, bi, bj, tier=YELLOW, hand='fast-inserter', am='assembling-machine-2', row_x=None, chest='iron-chest'):
        s.bi, s.bj, s.tier, s.hand, s.am, s.chest = bi, bj, tier, hand, am, chest
        s.ox, s.oy = vx(bi), hy(bj); s.sides = block(bi, bj)
        s.L = Layout(); s.st = []; s.lanes = {}; s.order = []; s.y = 19; s.notes = []; s.rows = []
        s.x0 = 16; s.used = {}; s.fin = []
    # -- places
    def c(s, x, y): return x + s.ox, y + s.oy
    def at(s, name, x, y, *a, **k): return s.L.at(name, *s.c(x, y), *a, **k)
    def path(s, pts, last=None, tier=None): s.L.path([s.c(*p) for p in pts], tier or s.tier, last)
    def frame(s, side):
        k, a, b, sd = s.sides[side]; return Station(Seg(k, a, b), sd, '')
    def cells(s, side):
        """for each wagon its six (x, y) local cells of the hand row, and the way into the block"""
        f = s.frame(side); r = []
        for w in f.wagons(): r.append([tuple(v-o for v, o in zip(f.cell(a, 0), (s.ox, s.oy))) for a in w])
        return r, f.inward
    # -- stations
    def station_in(s, side, items, names=None, tier=None):
        """items: one name (both wagons) or two (a wagon each; the train's front wagon carries the first)"""
        t = tier or s.tier
        w, inn = s.cells(side); s.st.append((side, 'U', items))
        dx, dy = VEC[inn]
        for k, cs in enumerate(w):
            for x, y in cs:
                s.at(s.hand, x, y, d=(inn+8) % 16); s.at(s.chest, x+dx, y+dy); s.at(s.hand, x+2*dx, y+2*dy, d=(inn+8) % 16)
        belt = [[(x+3*dx, y+3*dy) for x, y in cs] for cs in w]
        one = len(items) == 1                 # one item: a belt from each wagon, and the two fill a lane each of the bus lane
        if one: groups = [(items[0], belt[0]), (items[0], belt[1])]
        else: groups = [(items[0], belt[0]), (items[1], belt[1])]
        if side == 'N':
            groups.sort(key=lambda q: min(q[1])[0])                  # the wagon nearest the bus first, on the outer row
            if one:
                x = s.lane(items[0], t); A, B = (sorted(c[0] for c in q[1]) for q in groups); y = groups[0][1][0][1]; l = A[-1]+1
                s.path([(A[-1], y), (x-1, y), (x-1, y+2)], last=E, tier=t); s.path([(B[-1], y), (l, y), (l, y+1), (x+1, y+1), (x+1, y+2)], last=W, tier=t)
                s.path([(x, y+2), (x, 17)], tier=t); return
            for k, (it, cs) in enumerate(groups):
                x = s.lane(it, t); xs = sorted(c[0] for c in cs); y = cs[0][1]
                if k == 0: s.path([(xs[-1], y), (x, y), (x, 17)], tier=t)
                else:
                    l = max(c[0] for c in groups[0][1]) + 1
                    s.path([(xs[-1], y), (l, y), (l, y+1), (x, y+1), (x, 17)], tier=t)
        elif side == 'E':
            groups.sort(key=lambda q: min(c[1] for c in q[1]))
            if one:
                x = s.lane(items[0], t); A, B = (sorted(c[1] for c in q[1]) for q in groups); cx = groups[0][1][0][0]; l = A[-1]+1
                s.path([(cx, A[-1]), (cx, 10), (x-1, 10), (x-1, 12)], last=E, tier=t)
                s.path([(cx, B[-1]), (cx, l), (cx-1, l), (cx-1, 11), (x+1, 11), (x+1, 12)], last=W, tier=t); s.path([(x, 12), (x, 17)], tier=t); return
            for k, (it, cs) in enumerate(groups):
                x = s.lane(it, t); ys = sorted(c[1] for c in cs); cx = cs[0][0]
                if k == 0: s.path([(cx, ys[-1]), (cx, 10), (x, 10), (x, 17)], tier=t)
                else:
                    l = max(c[1] for c in groups[0][1]) + 1
                    s.path([(cx, ys[-1]), (cx, l), (cx-1, l), (cx-1, 11), (x, 11), (x, 17)], tier=t)
        elif side == 'W':
            groups.sort(key=lambda q: min(c[1] for c in q[1]))
            if one:
                x = s.lane(items[0], t); A, B = (sorted(c[1] for c in q[1]) for q in groups); cx = groups[0][1][0][0]; l = A[-1]+1
                s.path([(cx, A[-1]), (cx, 11), (x+1, 11), (x+1, 13)], last=W, tier=t)
                s.path([(cx, B[-1]), (cx, l), (cx+1, l), (cx+1, 12), (x-1, 12), (x-1, 13)], last=E, tier=t); s.path([(x, 13), (x, 17)], tier=t); return
            xs = {}
            for it, _ in reversed(groups): xs[it] = s.lane(it, t)       # the lower wagon's lane is the inner (left) one
            for k, (it, cs) in enumerate(groups):
                x = xs[it]; ys = sorted(c[1] for c in cs); cx = cs[0][0]
                if k == 0: s.path([(cx, ys[-1]), (cx, 11), (x, 11), (x, 17)], tier=t)
                else:
                    l = max(c[1] for c in groups[0][1]) + 1
                    s.path([(cx, ys[-1]), (cx, l), (cx+1, l), (cx+1, 12), (x, 12), (x, 17)], tier=t)
    def lane(s, item, tier=None):
        """call the W side first, then N, then E: lanes stand in that order from the left"""
        x = s.x0 + 3*len(s.order); s.order.append(item); s.lanes[item] = dict(x=x, y=18, taps=[], tier=tier or s.tier); return x
    # -- rows
    def tap(s, item, y): s.lanes[item]['taps'].append(y)
    def out_to(s, item, y, x_from, tier=None):
        """a row's product goes west on row y into its lane (which starts here if it is new)"""
        new = item not in s.lanes
        if new:
            x = s.lane(item, tier); s.lanes[item]['y'] = y; s.lanes[item]['start'] = 'turn'
        x = s.lanes[item]['x']
        s.pend.append((item, y, x_from, new))
    def row(s, recipe, n, ins, out=None, machine=None, x=None, out_tier=None, hands=2, w=3, inserter='inserter', outhand=None, gap=None, limit_note=None, fluid=False):
        """ins: up to four items; one or two on the belt above the machines, the rest on the belt below"""
        s.rows.append(dict(recipe=recipe, n=n, ins=list(ins), out=out or recipe, machine=machine or s.am, y=s.y, hands=hands, inserter=inserter, outhand=outhand, x=x, out_tier=out_tier))
        k = len(ins); r = s.rows[-1]
        r['h'] = {1: 8, 2: 9, 3: 10, 4: 11}[k] + (1 if fluid else 0); r['fluid'] = fluid; s.y += r['h']
        return r
    def furnaces(s, item_ore, fuel, out, n=24, furnace='steel-furnace'):
        """two rows of furnaces round one belt that takes from both"""
        s.rows.append(dict(kind='f', recipe=out, n=n, ins=[item_ore, fuel], out=out, furnace=furnace, y=s.y)); s.rows[-1]['h'] = 15; s.y += 15
    def circuits(s, n, out='electronic-circuit', out_tier=None):
        """cable machines handing straight to circuit machines, a pair makes one circuit a second"""
        s.rows.append(dict(kind='c', recipe='electronic-circuit', n=n, ins=['copper-plate', 'iron-plate'], out=out, out_tier=out_tier, y=s.y, h=13)); s.y += 13
    def acid(s, iron='iron-plate', sulfur='sulfur'):
        s.rows.append(dict(kind='acid', recipe='sulfuric-acid', n=1, ins=[iron, sulfur], out=None, y=s.y, h=8)); s.y += 8
    def build(s, outs, x_row=None):
        """outs: one item or two for the S station (front wagon first)"""
        L = s.L; s.pend = []
        # the lanes' places: inputs stand, products follow in the order they are first made
        prod = []
        for r in s.rows:
            if r['out'] and r['out'] not in prod and r['out'] not in s.lanes: prod.append(r['out'])
        nl = len(s.order) + len(prod); xe = s.x0 + 3*nl - 1               # first free column after the bus
        h = x_row or xe + 1                                               # the rows' heads
        for r in s.rows:
            y = r['y']; T = s.tier
            if r.get('kind') == 'f':
                o, c = r['ins']; n = r['n']; X = h+2
                for t0, up in ((y, True), (y+13, False)):
                    # up: 0 ore tap, 1 belt, 2 coal tap/hands, 3-4 furnace, 5 hands, 6 out belt; the lower half mirrored
                    q = (lambda k, y=y: y+k) if up else (lambda k, y=y: y+12-k)
                    s.tap(o, q(0)); s.tap(c, q(2)); s.heads(h, q(0), o); s.heads(h, q(2), c)
                    s.path([(h, q(0)), (h, q(0))], last=S if up else N); s.path([(h, q(2)), (h, q(2))], last=N if up else S)
                    s.path([(h, q(1)), (X+2*n-1, q(1))])
                    for i in range(n):
                        fx = X+2*i; fy = q(3) if up else q(4)
                        s.at(r['furnace'], fx, fy, 2, 2)
                        s.at(s.fh, fx, q(2), d=N if up else S); s.at(s.fh, fx, q(5), d=N if up else S)
                s.path([(X+2*n-1, y+6), (h, y+6)], last=W); s.out_to(r['out'], y+6, h-1, T)
                continue
            if r.get('kind') == 'acid':
                a, c = r['ins']; X = h+1
                s.tap(a, y); s.heads(h, y, a); s.path([(h, y), (h, y)], last=S); s.tap(c, y+2); s.heads(h, y+2, c); s.path([(h, y+2), (h, y+2)], last=N)
                s.path([(h, y+1), (X+1, y+1)]); s.at('fast-inserter', X+1, y+2, d=N)
                s.at('chemical-plant', X, y+3, 3, 3, recipe='sulfuric-acid', mirror=True)
                r['water'] = (X+2, y+2); r['acid'] = [(X, y+6), (X+2, y+6)]; s.at('pipe', X+2, y+2)
                for q in range(3): s.at('pipe', X+q, y+6)
                continue
            if r.get('kind') == 'c':
                cu, fe = r['ins']; n = r['n']; X = h+1; last = X+3*n-1
                s.tap(cu, y); s.heads(h, y, cu); s.path([(h, y), (last, y)], tier=s.lanes[cu]['tier'])
                s.tap(fe, y+10); s.heads(h, y+10, fe); s.path([(h, y+10), (last, y+10)])
                for i in range(n):
                    x = X+3*i
                    s.at(s.am, x, y+2, 3, 3, recipe='copper-cable'); s.at(s.am, x, y+6, 3, 3, recipe='electronic-circuit')
                    s.at('fast-inserter', x, y+1, d=N)
                    for q in (0, 1): s.at('fast-inserter', x+q, y+5, d=N)
                    s.at('fast-inserter', x, y+9, d=S); s.at('long-handed-inserter', x+1, y+9, d=N)
                s.path([(last, y+11), (h, y+11)], last=W, tier=r['out_tier']); s.out_to(r['out'], y+11, h-1, r['out_tier']); continue
            n, k, ins = r['n'], len(r['ins']), r['ins']; X = r['x'] or h+1; m = r['machine']; last = X+3*n-1
            oh = r['outhand'] or ('long-handed-inserter' if k > 2 else r['inserter'])
            if k == 1:
                s.tap(ins[0], y); s.heads(h, y, ins[0]); s.path([(h, y), (last, y)]); yh, ym, yo, yb = y+1, y+2, y+5, y+6
            else:
                a, b = ins[0], ins[1]
                s.tap(a, y); s.heads(h, y, a); s.path([(h, y), (h, y)], last=S)
                s.tap(b, y+2); s.heads(h, y+2, b); s.path([(h, y+2), (h, y+2)], last=N)
                s.path([(h, y+1), (last, y+1)]); yh, ym, yo, yb = y+2, y+3, y+6, y+7
            for i in range(n):
                x = X+3*i
                s.at(m, x, ym, 3, 3, recipe=r['recipe'], **(dict(d=S) if r.get('fluid') else {}))
                for q in range(r['hands']): s.at(r['inserter'], x+q, yh, d=N)
            if k == 2 and r.get('fluid'):
                # the fluid comes in at the machines' south side: a pipe line behind the hands, the product's belt behind that
                for i in range(n): s.at('long-handed-inserter', X+3*i, yo, d=N); s.at('pipe', X+3*i+1, yo)
                for q in range(X+1, last+2): s.at('pipe', q, yb)
                r['pipe_end'] = (last+1, yb); yb += 1
                s.path([(last, yb), (h, yb)], last=W, tier=r['out_tier']); s.out_to(r['out'], yb, h-1, r['out_tier'])
            elif k <= 2:
                for i in range(n): s.at(oh, X+3*i+1, yo, d=N)
                s.path([(last, yb), (h, yb)], last=W, tier=r['out_tier']); s.out_to(r['out'], yb, h-1, r['out_tier'])
            else:
                c = ins[2]
                if k == 3: s.tap(c, y+7); s.heads(h, y+7, c); s.path([(h, y+7), (last, y+7)])
                else:
                    e = ins[3]; s.tap(c, y+6); s.heads(h, y+6, c); s.path([(h, y+6), (h, y+6)], last=S)
                    s.tap(e, y+8); s.heads(h, y+8, e); s.path([(h, y+8), (h, y+8)], last=N); s.path([(h, y+7), (last, y+7)])
                for i in range(n):
                    s.at(r['inserter'], X+3*i, yo, d=S); s.at('long-handed-inserter', X+3*i+1, yo, d=N)
                if k == 3: s.path([(last, y+8), (h, y+8)], last=W, tier=r['out_tier']); s.out_to(r['out'], y+8, h-1, r['out_tier'])
                else: s.path([(last, y+8), (h+1, y+8), (h+1, y+9), (h, y+9)], last=W, tier=r['out_tier']); s.out_to(r['out'], y+9, h-1, r['out_tier'])
        s.h = h
        for it in outs: s.lanes[it]['fin'] = True
        # returns
        for item, y, xf, new in s.pend:
            x = s.lanes[item]['x']
            if new: s.path([(xf, y), (x, y)], last=S, tier=s.lanes[item]['tier']); s.lanes[item]['y'] = y+1
            else: s.path([(xf, y), (x+1, y)], last=W, tier=s.lanes[item]['tier'])
        # the station on the south side
        w, inn = s.cells('S'); dx, dy = VEC[inn]; s.st.append(('S', 'L', outs))
        for cs in w:
            for x, y in cs:
                s.at(s.hand, x, y, d=inn); s.at(s.chest, x+dx, y+dy); s.at(s.hand, x+2*dx, y+2*dy, d=inn)
        belt = [[(x+3*dx, y+3*dy) for x, y in cs] for cs in w]; end = {}
        g = [(outs[0], belt[0]+belt[1])] if len(outs) == 1 else [(outs[0], belt[0]), (outs[1], belt[1])]
        g.sort(key=lambda q: min(q[1])[0])
        cross = len(g) == 2 and s.lanes[g[0][0]]['x'] > s.lanes[g[1][0]]['x']
        for k, (it, cs) in enumerate(g):
            xs = sorted(c[0] for c in cs); yb = cs[0][1]; x = s.lanes[it]['x']
            if k == 0 and cross:                                       # the west wagon's lane stands east of the other: it dives under
                s.at(UG[s.lanes[it]['tier']], x, yb-3, d=S, type='input'); s.at(UG[s.lanes[it]['tier']], x, yb-1, d=S, type='output')
                s.path([(x, yb), (xs[-1], yb)], tier=s.lanes[it]['tier']); end[it] = [(x, yb-4)]
            elif cross: l = max(c[0] for c in g[0][1]) + 1; end[it] = [(x, yb-2), (l, yb-2), (l, yb), (xs[-1], yb)]
            elif k == 0: end[it] = [(x, yb), (xs[-1], yb)]
            else:
                l = max(c[0] for c in g[0][1]) + 1; end[it] = [(x, yb-1), (l, yb-1), (l, yb), (xs[-1], yb)]
        # lanes with their taps
        for it, ln in s.lanes.items():
            x, y = ln['x'], ln['y']; taps = sorted(ln['taps']); T = ln['tier']
            stay = it in end
            for i, t in enumerate(taps):
                lastone = i == len(taps)-1 and not stay
                if lastone:
                    if y <= t: s.path([(x, y), (x, t), (x+1, t)], tier=T)
                    y = t+1
                else:
                    if y <= t-2: s.path([(x, y), (x, t-2)], last=S, tier=T)
                    s.at(SP[T], x, t-1, 2, 1, S); s.path([(x+1, t), (x+1, t)], last=E, tier=T); y = t
                s.across(x, t, T, it)
            if stay: s.path([(x, y)] + end[it], tier=T, last=S if len(end[it]) == 1 else None)
        for (px, py) in PADS: s.at('roboport', px, py, 4, 4)
        return s
    fh = 'inserter'
    def heads(s, h, y, item): s.used.setdefault((item, y), []).append(h)
    def across(s, x, t, T, it):
        """from the gap beside lane x along row t to the row's head, under every lane that stands there"""
        h = s.used[it, t].pop(0); c = x+2
        blocked = sorted(l['x'] for k, l in s.lanes.items() if l['x'] > x and s.alive(l, t))
        while c < h:
            nxt = [b for b in blocked if b > c]
            if not nxt: s.path([(c, t), (h-1, t)], tier=T, last=E); return
            if nxt[0] > c+1: s.path([(c, t), (nxt[0]-2, t)], tier=T, last=E); c = nxt[0]-1
            # hop over one or two lanes
            e = nxt[0]+1
            if len(nxt) > 1 and nxt[1] == nxt[0]+3: e = nxt[1]+1
            s.at(UG[T], c, t, d=E, type='input'); s.at(UG[T], e, t, d=E, type='output'); c = e+1
    def alive(s, l, t):
        top = l['y'] - 1; bot = max(l['taps'] or [0]) if not l.get('fin') else 99
        return top <= t <= max(bot, top)
