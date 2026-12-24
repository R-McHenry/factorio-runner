"""Circuits east of the bus, steel west of it, red and green science and the first labs."""
from base import *
AM = "assembling-machine-1"; FI = "fast-inserter"; LI = "long-handed-inserter"
def circuits(name="circuits", n=8, X=-35, Y=-43):
    """pairs of a cable maker over a circuit maker; copper runs E above, iron E below, circuits come back W under it onto their lane"""
    L = Lay(name)
    x = tap_e(L, "copper", Y - 1); L.belt((x, Y), (X + 3 * n, Y))
    for i in range(n):
        a = X + 1 + 3 * i
        L.ins(a + 1, Y + 1, "N", kind=FI); L.put(AM, a, Y + 2, recipe="copper-cable")
        for k in (0, 1): L.ins(a + k, Y + 5, "N", kind=FI)
        L.put(AM, a, Y + 6, recipe="electronic-circuit"); L.ins(a, Y + 9, "S", kind=FI); L.ins(a + 1, Y + 9, "N", kind=LI)
    x = tap_e(L, "iron", Y + 9); L.belt((x, Y + 10), (X + 3 * n, Y + 10))
    join_from_e(L, "circuit", Y + 11, X + 3 * n)
    return L
def spine_rg(L, X0=-78, Y0=-4, reds=8, greens=8):
    M = Mirror(L, X0, Y0)
    # what comes off the bus
    x = tap_w(L, "iron", Y0 - 4); L.belt((x, Y0 - 3), (X0, Y0 - 3), (X0, Y0 - 1))
    x = tap_w(L, "circuit", Y0 - 2); L.belt((x, Y0 - 1), (X0 + 3, Y0 - 1), (X0 + 3, Y0))
    x = tap_w(L, "copper", Y0 + 2); L.belt((x, Y0 + 3), (X0 + 3, Y0 + 3), (X0 + 3, Y0 + 2))
    U = 1 + 3 * reds
    M.belt((-1, 0), (U, 0)); M.belt((-4, 1), (U, 1)) if False else M.belt((-3, 1), (U, 1))
    for i in range(3):
        u = 1 + 3 * i; M.put(AM, u, -4, recipe="iron-gear-wheel"); M.ins(u, -1, "S", kind=FI); M.ins(u + 2, -1, "N", kind=FI)
    M.put(AM, 10, -4, recipe="transport-belt"); M.ins(10, -1, "S", kind=FI); M.ins(11, -5, "S")
    M.put(AM, 13, -4, recipe="inserter"); M.ins(13, -1, "S", kind=FI); M.ins(14, -1, "S", kind=LI); M.ins(14, -5, "S", kind=FI)
    M.belt((14, -6), (17, -6), last="N"); M.belt((11, -6), (11, -8), (17, -8), last="S")
    g = (greens + 1) // 2; M.belt((17, -7), (19 + 3 * g, -7))
    for i in range(greens):
        u = 19 + 3 * (i // 2)
        if i % 2 == 0: M.ins(u, -8, "S"); M.ins(u + 1, -8, "S"); M.put(AM, u, -11, recipe="logistic-science-pack"); M.ins(u + 1, -12, "S")
        else: M.ins(u, -6, "N"); M.ins(u + 1, -6, "N"); M.put(AM, u, -5, recipe="logistic-science-pack"); M.ins(u + 1, -2, "N")
    e = 19 + 3 * g + 1
    M.belt((19, -13), (e + 1, -13), (e + 1, 2)); M.belt((19, -1), (e, -1))
    for i in range(reds):
        u = 1 + 3 * i; M.ins(u, 2, "N"); M.ins(u + 1, 2, "N", kind=LI); M.put(AM, u, 3, recipe="automation-science-pack"); M.ins(u + 1, 6, "N")
    M.belt((1, 7), (e + 1, 7), (e + 1, 4)); return M, e + 1
def labs(M, u0, cols=8, first=0):
    """labs on both sides of two belts; each inner lab hands on to the one behind it"""
    u1 = u0 + 2 + 3 * cols
    M.belt((u0, 3), (u1, 3))
    for i in range(cols):
        u = u0 + 2 + 3 * i
        M.put("lab", u, -1); M.ins(u, 2, "S"); M.ins(u + 1, 2, "S", kind=LI); M.ins(u + 1, -2, "S"); M.put("lab", u, -5)
        M.put("lab", u, 6); M.ins(u, 5, "N"); M.ins(u + 1, 5, "N", kind=LI); M.ins(u + 1, 9, "N"); M.put("lab", u, 10)
    return u1
def steel():
    M, f, belt = smelter("steel", -35, mirror=-113)
    M.belt((-77, -35), (-72, -35)); join_from_w(M, "steel", -35, -71)
    x = tap_w(M, "iron", -30); M.belt((x, -29), (-107, -29), (-107, -34))
    return M
if __name__ == "__main__":
    F = Lay("bus1")                                    # the lanes themselves, as far as they are needed now
    F.belt((-43, -12), (-43, 4)); F.belt((-70, -30), (-70, 4)); F.belt((-49, -31), (-49, 4)); F.belt((-52, -34), (-52, 4))
    T = Lay("mall_tap"); T.put("splitter", -43, -12, "S")
    C = circuits(); C.save(pole=[SML, MED], stand=[p for p in poles_of("taps") if p[1] < 0], off=cells_of("line_iron", "smelt_i0", "port2", "line_copper") | {(-39, y) for y in range(-50, 0)})
    R = Lay("rg"); M, e = spine_rg(R); u1 = labs(M, e); show(R)
