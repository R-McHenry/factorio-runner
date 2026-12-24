"""Block (1,0): eight wells, eight refineries, cracking, plastic (S station) and sulfur (E station).  Coal comes in at the W station,
water by a main on local row 78 from the west."""
from busblock import *
WELLS = [(54,11,S),(48,17,E),(46,24,E),(41,25,E),(45,30,E),(38,32,S),(48,33,E),(59,36,W)]
def load(b, side, item, groups=(0, 1)):
    """chests and hands of a loading platform; -> the belt cells that feed it, wagon by wagon"""
    w, inn = b.cells(side); dx, dy = VEC[inn]; b.st.append((side, 'L', [item]))
    for k in groups:
        for x, y in w[k]: b.at(b.hand, x, y, d=inn); b.at(b.chest, x+dx, y+dy); b.at(b.hand, x+2*dx, y+2*dy, d=inn)
    return [[(x+3*dx, y+3*dy) for x, y in cs] for cs in w]
def unload(b, side, items):
    w, inn = b.cells(side); dx, dy = VEC[inn]; o = (inn+8) % 16; b.st.append((side, 'U', items))
    for cs in w:
        for x, y in cs: b.at(b.hand, x, y, d=o); b.at(b.chest, x+dx, y+dy); b.at(b.hand, x+2*dx, y+2*dy, d=o)
    return [[(x+3*dx, y+3*dy) for x, y in cs] for cs in w]
class Pipes:
    def __init__(s, b): s.b = b; s.cells = {}
    def p(s, x, y, net):
        if (x, y) in s.cells: assert s.cells[x, y] == net, (x, y, net, s.cells[x, y]); return
        s.cells[x, y] = net; s.b.at('pipe', x, y)
    def u(s, x, y, d, net): s.cells[x, y] = None; s.b.at('pipe-to-ground', x, y, d=d)
    def line(s, a, c, net):
        dx = (c[0]>a[0])-(c[0]<a[0]); dy = (c[1]>a[1])-(c[1]<a[1]); x, y = a; s.p(x, y, net)
        while (x, y) != c: x += dx; y += dy; s.p(x, y, net)
    def row(s, y, xs, net):
        """pipes at xs on row y, joined underground"""
        xs = sorted(xs)
        for x in xs: s.p(x, y, net)
        for a, c in zip(xs, xs[1:]):
            if c-a == 1: continue
            if c-a == 2: s.p(a+1, y, net); continue
            assert c-a <= 12, (y, a, c, net); s.u(a+1, y, W, net); s.u(c-1, y, E, net)
    def hop(s, x, y0, y1, net): s.u(x, y0, N, net); s.u(x, y1, S, net)
    def check(s):
        """no two nets side by side in the open"""
        bad = [((x, y), n, q) for (x, y), n in s.cells.items() if n for q in ((x+1, y), (x, y+1)) if s.cells.get(q) and s.cells[q] != n]
        return bad
def oil(bi, bj, wells=True, n=8, plastics=10):
    b = Block(bi, bj); q = Pipes(b); X = [22+6*i for i in range(n)]
    for x in X: b.at('oil-refinery', x-2, 48, 5, 5, recipe='advanced-oil-processing')
    # above: heavy 47, light 46, gas 45; below: water 53, crude 54
    for x in X:
        q.p(x, 47, 'light'); q.p(x+2, 47, 'gas'); q.p(x+2, 46, 'gas'); q.p(x+1, 53, 'crude')
    q.row(47, [17, 18, 19]+[x-2 for x in X], 'heavy'); q.row(46, X+[71], 'light'); q.row(45, [x+2 for x in X]+[73], 'gas')
    q.row(53, [15]+[x-1 for x in X], 'water'); q.row(54, [13]+[x+1 for x in X], 'crude')
    # cracking: two of heavy, six of light
    H, LC, SU = [21, 25], [31+4*i for i in range(6)], [78, 82]
    for x in H+LC+SU: b.at('chemical-plant', x-1, 60, 3, 3, N, recipe='heavy-oil-cracking' if x in H else 'sulfur' if x in SU else 'light-oil-cracking')
    q.line((17, 47), (17, 50), 'heavy'); q.hop(17, 51, 55, 'heavy'); q.line((17, 56), (17, 58), 'heavy')
    # the PTG that opens north at 51 and the one that opens south at 55
    q.row(58, [17]+[x+1 for x in H], 'heavy'); q.row(58, [28]+[x+1 for x in LC]+[62, 71], 'light'); q.line((71, 46), (71, 58), 'light')
    q.line((73, 45), (73, 65), 'gas'); q.row(58, [73]+[x+1 for x in SU], 'gas')
    for x in H: q.p(x+1, 59, 'heavy')
    for x in LC: q.p(x+1, 59, 'light')
    for x in SU: q.p(x+1, 59, 'gas')
    q.row(59, [15]+[x-1 for x in H+LC]+[60, 69]+[x-1 for x in SU], 'water')
    q.line((28, 58), (28, 63), 'light'); q.line((20, 63), (28, 63), 'light'); q.line((30, 63), (73, 63), 'gas')
    # plastic
    P0 = [70-3*i for i in range(plastics)]; q.line((min(P0)-1, 65), (73, 65), 'gas')
    for x in P0:
        b.at('chemical-plant', x-1, 66, 3, 3, N, recipe='plastic-bar'); b.at('inserter', x-1, 69, d=S); b.at('long-handed-inserter', x, 69, d=N); b.at('long-handed-inserter', x+1, 69, d=N)
    c = [t for w in unload(b, 'W', ['coal']) for t in w]; ys = sorted(t[1] for t in c); cx = c[0][0]
    b.path([(cx, ys[0]), (cx, 70), (max(P0)+1, 70)])
    c = [t for w in load(b, 'S', 'plastic-bar') for t in w]; xs = sorted(t[0] for t in c); yb = c[0][1]; x0 = min(P0)-3
    b.path([(max(P0)+1, 71), (x0, 71), (x0, yb), (xs[-1], yb)], tier=RED)
    # sulfur
    for x in SU: b.at('inserter', x, 63, d=N)
    c = [t for w in load(b, 'E', 'sulfur') for t in w]; ys = sorted(t[1] for t in c); cx = c[0][0]
    b.path([(SU[0], 64), (cx, 64), (cx, ys[0])] if ys[0] < 64 else [(SU[0], 64), (cx, 64), (cx, ys[-1])])
    # water: the main comes in on row 78
    q.line((15, 53), (15, 68), 'water'); q.hop(15, 69, 71, 'water'); q.line((15, 72), (15, 78), 'water'); b.inlet = b.c(15, 78)
    if wells:
        for x, y, d in WELLS: b.at('pumpjack', x-1, y-1, 3, 3, d)
        for a, c in [((53,13),(51,13)),((50,18),(51,18)),((48,25),(51,25)),((43,26),(51,26)),((47,31),(51,31)),((37,34),(37,35)),((37,35),(51,35)),((50,34),(51,34)),((57,35),(51,35)),((51,13),(51,42)),((51,42),(13,42)),((13,42),(13,54))]: q.line(a, c, 'crude')
    for (px, py) in PADS: b.at('roboport', px, py, 4, 4)
    b.notes += [('PIPES TOUCH', v) for v in q.check()]; b.q = q; return b
