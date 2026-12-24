"""East of the bus: processing units and low-density structure; the acid line; bricks and concrete; the silo with its hands."""
from make_oil import *
from make_blue import cross_w
from make_boot import limit
def cross_e(L, y, x=-71):
    for a in range(5): L.ug((x + 6 * a, y), (x + 6 * a + 5, y))
    return x + 30
def works():
    L = Lay("works")
    # advanced circuits: a splitter in the blue block's own belt sends half E along row 31
    L.put("splitter", -78, 30, "S"); L.belt((-77, 31), (-72, 31)); x = cross_e(L, 31)
    L.ug((-40, 31), (-36, 31)); L.put("transport-belt", x, 31, "E") if x < -40 else None
    L.belt((-35, 31), (-33, 31), (-33, 21))
    # circuits: E along row 13, down to the head at -33,20: circuits on the N lane, advanced ones on the S lane
    x = tap_e(L, "circuit", 12); L.belt((x, 13), (-33, 13), (-33, 19)); L.belt((-33, 20), (-14, 20))
    for i, u in enumerate((-31, -25, -19)):
        L.ins(u, 19, "S", kind=FI); L.put(AM2, u, 16, recipe="processing-unit"); L.ins(u + 3, 17, "W", **limit("processing-unit", 260)); L.put("passive-provider-chest", u + 4, 17); L.pipe((u + 1, 15), (u + 1, 14))
    L.pipe((-30, 14), (-15, 14)); far(L, [(-15, 15), (-15, 59)])
    # low-density structure: belt 44 copper, belt 45 plastic | steel
    x = tap_e(L, "steel", 42); L.belt((x, 43), (-41, 43)) if x < -41 else L.put("transport-belt", -41, 43, "E"); L.ug((-40, 43), (-36, 43)); L.belt((-35, 43), (-35, 44))
    x = tap_e(L, "copper2", 40); L.put("transport-belt", -41, 41, "E"); L.ug((-40, 41), (-36, 41)); L.belt((-35, 41), (-33, 41), (-33, 44), (-22, 44))
    L.put("splitter", -39, 47, "N"); L.belt((-38, 46), (-35, 46), last="N"); L.belt((-35, 45), (-22, 45))
    for i in range(3):
        u = -32 + 4 * i; L.ins(u, 46, "N"); L.ins(u + 1, 46, "N", kind=LI); L.ins(u + 2, 46, "N", kind=LI); L.put(AM2, u, 47, recipe="low-density-structure"); L.ins(u + 1, 50, "N", **limit("low-density-structure", 160)); L.put("passive-provider-chest", u + 1, 51)
    L.ins(-13, 20, "W", use_filters=True, filters=[{"index": 1, "name": "advanced-circuit", "quality": "normal", "comparator": "="}], **limit("advanced-circuit", 400)); L.put("storage-chest", -12, 20)
    return L
def lanes():
    """the pieces of the lanes the works take, and the sulfur column's dive"""
    F = Lay("bus3"); F.belt((-67, 15), (-67, 42)); F.drop((-67, 40)); return F
def kiln():
    L = Lay("kiln"); x, y = 14, 40
    L.put("iron-chest", x, y)
    for d, (dx, dy) in (("W", (-1, 0)), ("E", (1, 0))):
        L.ins(x + dx, y, BACK[d]); L.put("stone-furnace", x + 2 if dx > 0 else x - 3, y); L.ins(x + 4 * dx, y, BACK[d]); L.put("storage-chest" if dx > 0 else "passive-provider-chest", x + 5 * dx, y)
    return L
def concrete():
    L = Lay("concrete"); L.put(AM2, 19, 62, "S", recipe="concrete"); L.pipe((20, 65), (20, 65)); L.put("iron-chest", 20, 60); L.ins(20, 61, "N"); L.ins(22, 63, "W"); L.put("passive-provider-chest", 23, 63); return L
def silo(x=8, y=30):
    """the silo's bench and the silo with a hand from a chest that asks for its parts"""
    B = Lay("bench")                                             # the workbench: `recipe` sets what it makes, `carry` brings it; five plain chests in, one out
    B.put("roboport", 2, 47); B.put(AM2, 16, 45, recipe="iron-chest")
    for k in range(3): B.ins(15, 45 + k, "W"); B.put("iron-chest", 14, 45 + k)
    for k in range(2): B.ins(19, 45 + k, "E"); B.put("iron-chest", 20, 45 + k)
    B.ins(19, 47, "W"); B.put("storage-chest", 20, 47)
    B2 = Lay("bench2"); B2.put(AM2, 16, 52, recipe="iron-chest")
    for k in range(3): B2.ins(15, 52 + k, "W"); B2.put("iron-chest", 14, 52 + k)
    for k in range(2): B2.ins(19, 52 + k, "E"); B2.put("iron-chest", 20, 52 + k)
    B2.ins(19, 54, "W"); B2.put("passive-provider-chest", 20, 54)
    B2.save(pole=MED, stand=[(MED, -8, 52)], off=cells_of("chem_all", "wells") | B.at.keys() | {(x, y) for x in range(2, 6) for y in range(46, 52)})
    # the pad stands beside the blue packs' belt: one hand puts the white packs on its free lane, so they need no robot and no chest that asks
    PAD = Lay("pad"); PAD.put("cargo-landing-pad", -122, 41); PAD.ins(-118, 40, "S", kind="fast-inserter", use_filters=True, filters=[{"index": 1, "name": "space-science-pack", "quality": "normal", "comparator": "="}])
    H = Lay("padhand"); H.ins(-118, 41, "S", kind="long-handed-inserter", use_filters=True, filters=[{"index": 1, "name": "space-science-pack", "quality": "normal", "comparator": "="}])          # the pad stands on even ground, a tile lower than drawn: a long hand reaches it
    H.save()
    PAD.save(pole=MED, stand=[p for p in poles_of("blue") if p[1] < -100 and p[2] > 36], off=cells_of("blue", "bus2") | {(x, y) for x in range(-112, -108) for y in range(43, 47)})
    S = Lay("silo"); S.put("rocket-silo", 2, 30, recipe="rocket-part", use_transitional_requests=True); S.ask(12, 34, {"processing-unit": 20, "low-density-structure": 20, "rocket-fuel": 20}); S.ins(11, 34, "E", kind=FI)
    return S, B
if __name__ == "__main__":
    W = works(); F = lanes(); F.drop(*[c for c in F.at if c in W.at])
    A = lay_ = None
    K, C = kiln(), concrete()
    ch = read_layout("out/chem_all.fkp")
    st = [p for p in poles_of("chem_all", "port3", "boot_frame") if -45 < p[1] < 30]
    off = cells_of("bus2", "chem_all", "port3", "wells", "blue", "bus1") | F.at.keys() | C.at.keys() | K.at.keys()
    site_, _, _ = site(); supply(site_); nets(site_, W, C)
    W.save(pole=MED, stand=[p for p in st if (p[1], p[2]) in ((-31, 5), (-36, 5))], off=off)
    F.save()
    K.save(pole=MED, stand=[(MED, 15, 29)], off=off | W.at.keys())
    C.save(pole=MED, stand=[p for p in poles_of("chem_all") if p[1] > 10 and p[2] < 66], off=off)
    S, B = silo(); S.save(pole=MED, stand=[(MED, 15, 29)], off=off | K.at.keys()); B.save(pole=MED, stand=[(MED, 11, 26), (MED, -8, 44)], off=off | K.at.keys() | S.at.keys())
    a = {n: cells_of(n) for n in ("works", "bus3", "kiln", "concrete", "silo", "bus2", "chem_all", "port3", "port6", "wells", "blue", "bus1", "boot_frame")}; N = list(a)
    for i, n in enumerate(N):
        for m in N[i + 1:]:
            if i < 5 and a[n] & a[m]: print("both", n, m, sorted(a[n] & a[m])[:10])
P7 = Lay("port7"); P7.put("roboport", -36, 53)              # the low-density works stood outside every robot's reach
P7.save(pole=MED, stand=[p for p in poles_of("works") if abs(p[1] + 28) < 8 and abs(p[2] - 47) < 5], off=cells_of("works", "bus1", "bus2", "bus3", "chem_all", "chem2", "blue"))
