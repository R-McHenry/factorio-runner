"""Blue science west of the bus, under the labs: a row of advanced circuits, a row of packs, a row of engines; and the bus lanes that feed them."""
from base import *
from fluids import nets
AM2 = "assembling-machine-2"; FI = "fast-inserter"; LI = "long-handed-inserter"
X0, Y0 = -78, 22
def cross_w(L, y, x=-42):
    """under all ten lanes from x -42 to -71, W; gives the next free x"""
    for a in range(5): L.ug((x - 6 * a, y), (x - 6 * a - 5, y))
    return x - 30
def blue():
    L = Lay("blue"); M = Mirror(L, X0, Y0); U = 25
    # --- advanced circuits: belts v 0 (cable) and 1 (plastic | circuit), machines below, out E on v 7
    x = tap_w(L, "copper", Y0 - 7); L.belt((x, Y0 - 6), (X0 - 5, Y0 - 6))
    x = tap_w(L, "circuit", Y0 - 2); L.belt((x, Y0 - 1), (X0, Y0 - 1), (X0, Y0), last="S")
    L.belt((-41, Y0 + 3), (-41, Y0 + 3), last="W") if False else None
    x = cross_w(L, Y0 + 3); L.belt((x, Y0 + 3), (X0, Y0 + 3), (X0, Y0 + 2))
    M.belt((0, 1), (U - 1, 1)); M.belt((1, 0), (U - 1, 0))
    for u in (1, 4):
        M.ins(u, -5, "N", kind=FI); M.put(AM2, u, -4, recipe="copper-cable"); M.ins(u, -1, "N", kind=FI); M.ins(u + 1, -1, "N", kind=FI)
    for i in range(8):
        u = 1 + 3 * i; M.ins(u, 2, "N"); M.ins(u + 1, 2, "N", kind=LI); M.put(AM2, u, 3, recipe="advanced-circuit"); M.ins(u, 6, "N")
    M.belt((U - 1, 7), (0, 7), (0, 9))
    # --- packs: belts v 10 (advanced circuit | sulfur) and 11 (engines)
    x = cross_w(L, Y0 + 10); L.belt((x, Y0 + 10), (X0 - U + 1, Y0 + 10))
    for i in range(8):
        u = 1 + 3 * i; M.ins(u, 12, "N"); M.ins(u + 1, 12, "N", kind=LI); M.put(AM2, u, 13, recipe="chemical-science-pack"); M.ins(u, 16, "N")
    # --- engines: belts v 25 (pipe | gear) and 26 (steel | iron), machines above, out E on v 19, up to v 11
    x = tap_w(L, "steel", Y0 + 23); L.belt((x, Y0 + 24), (X0, Y0 + 24), (X0, Y0 + 25), last="S")
    x = tap_w(L, "iron2", Y0 + 27); L.belt((x, Y0 + 28), (X0, Y0 + 28), (X0, Y0 + 27))
    E = 28; M.belt((0, 26), (E - 1, 26)); M.belt((1, 25), (E - 1, 25))
    M.put(AM2, 1, 21, recipe="pipe"); M.ins(1, 24, "S", kind=LI); M.ins(2, 24, "N", kind=FI)
    M.put(AM2, 1, 28, recipe="iron-gear-wheel"); M.ins(1, 27, "N", kind=FI); M.ins(2, 27, "S", kind=LI)
    for i in range(8):
        u = 4 + 3 * i; M.ins(u, 24, "S"); M.ins(u + 1, 24, "S", kind=LI); M.put(AM2, u, 21, recipe="engine-unit"); M.ins(u, 20, "S")
    M.belt((E - 1, 19), (-1, 19), (-1, 11), (U - 1, 11))
    # --- the packs go round the labs' W end and in on their second belt
    M.belt((1, 17), (61, 17), (61, -22), (35, -22))                  # it ends one cell short: its head would push blue packs on to the red lane
    return L
def feeds():
    """plastic and sulfur from the chemistry up to the rows; coal down the bus to it; the lanes' lower ends"""
    F = Lay("bus2")
    F.belt((-39, 58), (-39, Y0 + 3), (-41, Y0 + 3)); F.belt((-37, 57), (-37, 49)); F.ug((-37, 48), (-37, 44)); F.belt((-37, 43), (-37, Y0 + 10)); F.drop((-37, Y0 + 10)); F.put("transport-belt", -37, Y0 + 10, "W"); F.ug((-38, Y0 + 10), (-40, Y0 + 10)); F.put("transport-belt", -41, Y0 + 10, "W")
    F.belt((-62, -99), (-62, -98), (-61, -98), (-61, 59), (-40, 59))
    F.put("splitter", -61, -100, "W")
    for lane, a, b in (("iron2", 5, Y0 + 27), ("circuit", 5, Y0 - 1), ("steel", 5, Y0 + 23), ("copper", 5, Y0 - 7)): F.belt((LANE[lane], a), (LANE[lane], b))
    F.belt((-43, 5), (-43, 14)); F.belt((-67, 5), (-67, 14))
    return F
if __name__ == "__main__":
    B = blue(); F = feeds(); F.drop(*[c for c in F.at if c in B.at])
    F.save()
    B.save(pole=MED, stand=[p for p in poles_of("rg") if -137 < p[1] < -76 and p[2] > 4], off=cells_of("rg", "port5", "bus1", "steel", "smelt_c1") | F.at.keys() | {(x, y) for x in range(-74, -70) for y in range(4, 60)})
    names = ["blue", "bus2", "chem_all", "wells", "port6", "port5", "rg", "bus1", "steel", "smelt_c1", "smelt_i1", "smelt_c0", "smelt_i0", "circuits", "line_copper", "feed_c0", "port3", "port4", "mall_w", "boot_frame", "plant"]
    a = {n: cells_of(n) for n in names}
    for i, n in enumerate(names):
        for m in names[i + 1:]:
            if i < 5 and a[n] & a[m]: print("both", n, m, sorted(a[n] & a[m])[:10])
