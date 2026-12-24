"""More ore, the second smelters, steel, and steel to the mall."""
from make_metal import *
from make_boot import mine_w
def mine(name, x0, y, cols, end, d=1):
    """`cols` more columns beyond the end of a mine line at x `end` (its last belt cell); d = +1: away to the E, belt runs W"""
    L = Lay(name); x = x0; ks = []
    for i in range(cols):
        if i % 2 == 0: ks.append(L.put(SML, x, y - 1)); x += d
        a = x if d > 0 else x - 2
        L.put("electric-mining-drill", a, y - 3, "S"); L.put("electric-mining-drill", a, y + 1, "N"); x += 3 * d
    ks.append(L.put(SML, x, y - 1)); L.belt((x - d, y), (end + d, y)); chain(L, ks); return L
if __name__ == "__main__":
    I = read_layout("out/line_iron.fkp"); C = read_layout("out/line_copper.fkp")
    xi = max(I.xy(e)[0] for e in I.entities.values()); xc = min(C.xy(e)[0] for e in C.entities.values()); print("ends", xi, xc)
    pi = max((p for p in poles_of("line_iron")), key=lambda p: p[1]); pc = min((p for p in poles_of("line_copper")), key=lambda p: p[1])
    bi = max(I.xy(e)[0] for e in I.entities.values() if e.name == "transport-belt"); bc = min(C.xy(e)[0] for e in C.entities.values() if e.name == "transport-belt"); print(pi, bi, pc, bc)
    m = mine("mine_iron2", pi[1] + 1, LINE_Y, 11, bi); k = m.put(pi[0], pi[1], pi[2]); m.w.append(("copper", k, "m/e1")); m.save()
    m = mine("mine_copper2", pc[1] - 1, LINE_Y, 9, bc, -1); k = m.put(pc[0], pc[1], pc[2]); m.w.append(("copper", k, "m/e1")); m.save()
    c0, c = CI[:2]
    M, f, belt = smelter("smelt_i1", c); M.belt((-36, c), (-46, c), (-46, -31))
    M.belt((XO, c0 + 2), (XO, c + 4)); M.put("splitter", XO - 1, c + 3, "N"); M.put("splitter", XC - 1, c - 3, "S")
    M.wire_poles([p for p in poles_of("smelt_i0") if p[2] < c0]).save()
    M, f, belt = smelter("smelt_c1", c, mirror=MX); M.belt((-77, c), (-67, c), (-67, 4))
    M.belt((MX - XO, c0 + 2), (MX - XO, c + 4)); M.put("splitter", MX - XO, c + 3, "N"); M.put("splitter", MX - XC, c - 3, "S")
    M.drop((-67, -20)); M.wire_poles([p for p in poles_of("smelt_c0") if p[2] < c0]).save()
    s = -35; M, f, belt = smelter("steel", s, mirror=MX)
    M.belt((-77, s), (-72, s)); join_from_w(M, "steel", s, -71); M.belt((-52, s + 1), (-52, -3)); M.belt((-52, -1), (-52, 4)); M.belt((-46, -29), (-46, 4))
    x = tap_w(M, "iron2", -30); M.belt((x, -29), (-107, -29), (-107, s + 3))
    M.belt((MX - XC, CI[0] - 2), (MX - XC, s - 2), last="E")
    x = tap_e(M, "steel", -2); M.belt((x, -1), (-34, -1), (-34, -7)); M.belt((-35, -8), (-34, -8))
    M.save(pole=None)
    M.wire_poles([p for p in poles_of("line_copper") if p[1:] == (-102, -39)]).save()
    names = ["mine_iron2", "mine_copper2", "smelt_i1", "smelt_c1", "steel", "line_iron", "line_north", "taps", "taps_coal", "tap_cu", "port2", "port3", "port4", "mall_w", "smelt_i0", "smelt_c0", "line_copper", "feed_i0", "feed_c0", "bus1", "circuits", "rg", "mall_tap"]
    a = {n: cells_of(n) for n in names}; pol = {(q[1], q[2]) for n in names for q in poles_of(n)}
    for i, n in enumerate(names):
        for m in names[i + 1:]:
            if n in names[:5] and a[n] & a[m]: print("both", n, m, sorted(a[n] & a[m])[:10])
