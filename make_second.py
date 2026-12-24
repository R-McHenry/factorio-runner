"""The second belt of iron and of copper: a row of drills at y -16 on each patch, 400 cells of belt round the first lines, two smelters each, and splitters
that make two lanes of 15 a second out of four smelters."""
from make_metal import *
def mine2(name, x0, d, cols, route, near):
    """drills in pairs from x0 on, away from home (d = +1 E); the belt runs home along `route` from the mine"""
    L = Lay(name); y = -16; x = x0; ks = []
    for i in range(cols):
        if i % 2 == 0: ks.append(L.put(MED, x, y - 1)); x += d
        a = x if d > 0 else x - 2
        L.put("electric-mining-drill", a, y - 3, "S"); L.put("electric-mining-drill", a, y + 1, "N"); x += 3 * d
    ks.append(L.put(MED, x, y - 1)); chain(L, ks)
    return L, x - d
def smelt2(name, i, mirror, ore_from):
    """smelter in middle row CI[i]; `ore_from`: the row its trunk starts in"""
    c = CI[i]; M, f, belt = smelter(name, c, mirror=mirror); g = (lambda x: x) if mirror is None else (lambda x: mirror - x)
    M.belt((g(XO), ore_from), (g(XO), c + 4)); M.put("splitter", (XO - 1) if mirror is None else g(XO), c + 3, "N"); M.put("splitter", XC - 1 if mirror is None else g(XC), c - 3, "S")
    return M, belt
if __name__ == "__main__":
    R = -69
    # iron: the row's W end is at 396; the belt goes W along -16, N at x 60 under the first line, W along -69
    L, end = mine2("line_iron2", 396, 1, 16, None, None)
    L.belt((end, -16), (60, -16), (60, -21)); L.ug((60, -22), (60, -27)); L.belt((60, -28), (60, R), (1, R)); L.ug((0, R), (-3, R)); L.belt((-4, R), (XO, R), last="N")
    k = L.put(MED, 403, -25); L.w.append(("copper", k, "m/e6")); print([e[:3] for q, e in L.e.items() if q == "m/e6"]); L.save()
    # copper: from x -390 W; the belt goes E along -16, N at x -150, E along -69
    L, end = mine2("line_copper2", -389, -1, 15, None, None)
    L.belt((end, -16), (-150, -16), (-150, -21)); L.ug((-150, -22), (-150, -27)); L.belt((-150, -28), (-150, R), (-113, R)); L.ug((-112, R), (-109, R)); L.put("transport-belt", MX - XO, R, "N")
    print("copper poles", [p for p in poles_of("line_copper") if p[1] < -385], [e[1:3] for e in L.e.values() if e[0] == MED][:3])
    p1 = [p for p in poles_of("line_copper") if p[1] < -385]; b = min(((e, p) for e in L.e.items() if e[1][0] == MED for p in p1), key=lambda t: (t[0][1][1] - t[1][1]) ** 2 + (t[0][1][2] - t[1][2]) ** 2)
    k = L.put(*b[1]); m = L.put(SML, b[1][1], -20); L.w += [("copper", k, m), ("copper", m, b[0][0])]; print("join", b[1], b[0][1][:3]); L.save()
    M, belt = smelt2("smelt_i2", 2, None, R - 1); c = CI[2]
    M.belt((-36, c), (-46, c), (-46, CI[1] + 1)); M.put("splitter", -46, CI[1] + 2, "S"); M.belt((-45, CI[1]), (-45, CI[1] + 1))
    M.wire_poles([p for p in poles_of("smelt_i1") if p[2] < CI[1]]).save()
    M, belt = smelt2("smelt_i3", 3, None, CI[2] + 2); c = CI[3]
    M.belt((-36, c), (-43, c), (-43, -78)); M.ug((-43, -77), (-43, -75)); M.belt((-43, -74), (-43, -65)); M.ug((-43, -64), (-43, -62)); M.belt((-43, -61), (-43, CI[0])); M.put("splitter", -43, CI[0] + 1, "S"); M.put("transport-belt", -42, CI[0], "S")
    M.wire_poles([p for p in poles_of("smelt_i2") if p[2] < CI[2]]).save()
    M, belt = smelt2("smelt_c2", 2, MX, R - 1); c = CI[2]
    M.belt((-77, c), (-67, c), (-67, CI[1] + 1)); M.put("splitter", -68, CI[1] + 2, "S"); M.belt((-68, CI[1]), (-68, CI[1] + 1))
    M.wire_poles([p for p in poles_of("smelt_c1") if p[2] < CI[1]]).save()
    M, belt = smelt2("smelt_c3", 3, MX, CI[2] + 2); c = CI[3]
    M.belt((-77, c), (-70, c), (-70, -78)); M.ug((-70, -77), (-70, -75)); M.belt((-70, -74), (-70, -65)); M.ug((-70, -64), (-70, -62)); M.belt((-70, -61), (-70, CI[0])); M.put("splitter", -71, CI[0] + 1, "S"); M.put("transport-belt", -71, CI[0], "S")
    M.wire_poles([p for p in poles_of("smelt_c2") if p[2] < CI[2]]).save()
    # more coal and stone: the drills on both sides of the coal belt's end go further
    names = ["line_iron2", "line_copper2", "smelt_i2", "smelt_i3", "smelt_c2", "smelt_c3", "line_iron", "line_copper", "mine_iron2", "mine_copper2", "line_north", "taps", "taps_coal", "feed_c0", "feed_i0", "smelt_i0", "smelt_i1", "smelt_c0", "smelt_c1", "bus2", "rg", "blue", "port4", "port2", "circuits", "steel", "plant"]
    a = {n: cells_of(n) for n in names}
    for i, n in enumerate(names[:6]):
        for m in names[i + 1:]:
            if a[n] & a[m]: print("both", n, m, sorted(a[n] & a[m])[:9])
    K = Lay("mine_coal2")                                           # eight more on the coal belt's W side, between the poles that stand there
    for p in (-393, -400, -407, -414):
        for y in (p + 1, p + 4): K.put("electric-mining-drill", 37, y, "E")
    print("coal", cells_of("line_north") & set(K.at)); K.save()
