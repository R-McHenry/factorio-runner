"""After the first line: the taps for the pits, the third roboport, the west half of the mall, coal and stone."""
from base import *
from make_boot import limit
def out_chest(L, x, yh, yc, item, n, frm, chest="passive-provider-chest"):
    L.ins(x, yh, frm, **limit(item, n))
    if chest != "belt": L.put(chest, x, yc)
YA, YB = -9, -8                 # the mall's two belts, running E: A iron | gears, B circuits | steel
def up(L, x, recipe, n, far=False, kind="assembling-machine-1", hand="inserter", out=True, col=1, chest="passive-provider-chest"):
    """a machine above the belts: near hand from A, `far`: a long hand from B"""
    L.put(kind, x, YA - 4, recipe=recipe); L.ins(x, YA - 1, "S", kind=hand)
    if far: L.ins(x + 1, YA - 1, "S", kind="long-handed-inserter")
    if out: out_chest(L, x + col, YA - 5, YA - 6, recipe, n, "S", chest)
def low(L, x, recipe, n, near=True, kind="assembling-machine-1", far=True, out=True, col=1, chest="passive-provider-chest"):
    """a machine below the belts: near hand from B, a long hand from A"""
    L.put(kind, x, YB + 2, recipe=recipe)
    if far: L.ins(x + 1, YB + 1, "N", kind="long-handed-inserter")
    if near: L.ins(x, YB + 1, "N")
    if out: out_chest(L, x + col, YB + 5, YB + 6, recipe, n, "N", chest)
def pair(L, x, r1, n1, r2, n2, aux, near1=False, near2=True, chest="storage-chest"):
    """two machines and the requester chest between them, whose items neither belt carries"""
    low(L, x, r1, n1, near=near1, chest=chest); low(L, x + 6, r2, n2, near=near2, chest=chest)
    L.ask(x + 4, YB + 3, aux); L.ins(x + 3, YB + 3, "E"); L.ins(x + 5, YB + 3, "W")
def mall_w():
    L = Lay("mall_w")
    L.belt((-38, YA), (-10, YA)); L.belt((-33, YB), (-10, YB))
    L.ins(-9, YA, "W", kind="fast-inserter"); L.put("passive-provider-chest", -8, YA)      # what the mall leaves of the iron goes to the network
    for x in (-33, -30):                                          # gears onto A's south lane
        L.put("assembling-machine-1", x, YA - 4, recipe="iron-gear-wheel"); L.ins(x, YA - 1, "S", kind="fast-inserter"); L.ins(x + 2, YA - 1, "N")
    for x, r, n, far in ((-27, "transport-belt", 500, 0), (-24, "inserter", 150, 1), (-21, "assembling-machine-1", 24, 1), (-18, "electric-mining-drill", 44, 1), (-15, "pipe", 100, 0)): up(L, x, r, n, far)
    for x in (-33, -30):                                          # circuits onto B's north lane
        L.put("assembling-machine-1", x, YB + 2, recipe="electronic-circuit"); L.ins(x, YB + 1, "S"); L.ins(x + 1, YB + 1, "N", kind="long-handed-inserter")
        L.put("assembling-machine-1", x, YB + 6, recipe="copper-cable")
        for k in (0, 1): L.ins(x + k, YB + 5, "S", kind="inserter")
        L.ins(x + 1, YB + 9, "S")
    L.ask(-32, YB + 10, {"copper-plate": 50}); L.ask(-29, YB + 10, {"copper-plate": 50})
    pair(L, -27, "underground-belt", 40, "splitter", 20, {"transport-belt": 40})
    pair(L, -18, "long-handed-inserter", 30, "fast-inserter", 40, {"inserter": 20})
    return L
def taps():
    L = Lay("taps")                                                # ore, coal and stone for the pits, taken off the lines' ends
    for x, s in ((-4, "W"), (-6, "E")): L.ins(x, -46, s, kind="fast-inserter"); L.put("passive-provider-chest", x + (1 if s == "W" else -1), -46)
    for p in ((1, -47), (-7, -45)): L.put(MED, *p)
    L.wire_poles([(MED, 5, -40)]).save()
    C = Lay("taps_coal"); C.ins(-3, -44, "E"); C.put("storage-chest", -4, -44); C.ins(0, -44, "W"); C.put("storage-chest", 1, -44)
    C.save(pole=[SML], stand=[(MED, 5, -40)], off=cells_of("line_iron", "port2", "smelt_i0", "taps", "line_north"))
def line_north():
    L = Lay("line_north"); x0, y0 = 40, -440
    y = y0; poles = []
    n = 6
    for i in range(n):                                             # coal: drills on the W side only, so that it takes the west lane
        if i % 2 == 0: L.put(SML, x0 - 1, y); poles.append((x0 - 1, y)); y += 1
        L.put("electric-mining-drill", x0 - 3, y, "E"); y += 3
    L.belt((x0, y0 + 1), (x0, -380), (XC, -380), (XC, -104))
    # stone comes in on the east lane, and leaves again by a filter before the smelters
    x = 118; sp = []
    for i in range(4):
        if i % 2 == 0: L.put(SML, x, -341); sp.append((x, -341)); x += 1
        L.put("electric-mining-drill", x, -343, "S"); L.put("electric-mining-drill", x, -339, "N"); x += 3
    L.put(SML, x, -341); sp.append((x, -341))
    L.belt((x - 1, -340), (XC + 1, -340))
    L.put("splitter", XC, -103, "S", filter={"name": "stone", "quality": "normal", "comparator": "="}, output_priority="left")
    L.belt((XC, -102), (XC, -44)); L.belt((XC + 1, -102), (XC + 1, -44))
    # poles, seven cells apart
    y = -46; pts = []
    while y > -379:
        if (1, y) in L.at: y += 1                                  # the stone belt crosses here
        pts.append((1, y)); y -= 7 if (1, y - 7) not in L.at else 6
    x = 1
    while x < x0 - 2: pts.append((x, -379)); x += 7
    pts.append((x0 - 1, -379)); yy = -386
    while yy > -419: pts.append((x0 - 1, yy)); yy -= 7
    pts.append((x0 - 1, -419))
    for p in pts:
        if p not in L.at: L.put(SML, *p)
    st = [(x_, -341) for x_ in range(1 + 7, 118, 7)] + [p for p in sp if p not in L.at]
    for p in st: L.put(SML, *p)
    allp = {(e[1], e[2]): k for k, e in L.e.items() if e[0] == SML}
    # a tree over them: each joins its nearest that is joined already
    cs = list(allp); joined = [cs[0] if (1, -46) not in allp else (1, -46)]; rest = set(cs) - set(joined)
    while rest:
        a, b = min(((p, q) for p in rest for q in joined), key=lambda t: (t[0][0] - t[1][0]) ** 2 + (t[0][1] - t[1][1]) ** 2)
        d = ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** .5
        assert d <= 7.5, (a, b, d)
        L.w.append(("copper", allp[a], allp[b])); joined.append(a); rest.discard(a)
    L.put(MED, 5, -40); L.w.append(("copper", f"m/e{L.n}", allp[(1, -46)])); L.save()
if __name__ == "__main__":
    P = Lay("port3"); P.put("roboport", -40, 6)
    for x, y in ((-8, 10), (-8, 3), (-15, 5), (-23, 5), (-31, 5), (-36, 5)): P.put(MED, x, y)
    ks = [k for k, e in P.e.items() if e[0] == MED]; chain(P, ks); P.save()
    M = mall_w()
    M.save(pole=[SML, MED], stand=[(MED, -31, 5)] + [p for p in poles_of("line_copper") if p[1] > -39], off={(x, y) for x in range(-40, -6) for y in (3, 4, 5)} | cells_of("smelt_i0", "port3", "line_copper") | cells_of("pit2") | {(-34, y) for y in range(-8, 0)} | {(-8, y) for y in range(-9, 3)})
    line_north(); taps()
    T = Lay("tap_cu"); T.ins(-71, -31, "E", kind="fast-inserter"); T.put("storage-chest", -72, -31); T.belt((-70, -31), (-70, -30))
    T.put(MED, -74, -32); T.wire_poles([p for p in poles_of('line_copper') if p[1:] == (-75, -25)]).save()
