"""The mall's east half: what steel, stone, pipes and poles make. Then the bus as it stands after red and green science."""
from make_grow import *
from make_boot import limit
import make_rg as RG
def pair_up(L, x, r1, n1, r2, n2, aux, far1=True, far2=True, chest="storage-chest"):
    up(L, x, r1, n1, far=far1, chest=chest); up(L, x + 6, r2, n2, far=far2, chest=chest)
    L.ask(x + 4, YA - 3, aux); L.ins(x + 3, YA - 3, "E"); L.ins(x + 5, YA - 3, "W")
def mall_e():
    L = Lay("mall_e")
    L.belt((-9, YA), (18, YA)); L.belt((-9, YB), (18, YB))
    L.ins(19, YA, "W", kind="fast-inserter"); L.put("passive-provider-chest", 20, YA)
    up(L, -12, "iron-stick", 100, chest="active-provider-chest")
    pair_up(L, -9, "chemical-plant", 12, "pumpjack", 6, {"pipe": 20}, chest="belt"); pair_up(L, 0, "oil-refinery", 3, "assembling-machine-2", 40, {"pipe": 20, "stone-brick": 20, "assembling-machine-1": 4}, chest="belt")
    pair_up(L, 9, "pump", 4, "storage-tank", 3, {"pipe": 10, "engine-unit": 4}, chest="belt")
    pair(L, -9, "lab", 10, "pipe-to-ground", 100, {"transport-belt": 10, "pipe": 20}, near1=True, near2=False, chest="belt")
    pair(L, 0, "medium-electric-pole", 80, "engine-unit", 220, {"copper-cable": 20, "iron-stick": 20, "pipe": 20}, near1=True, chest="belt")
    for y, x1 in ((YA - 6, 16), (YB + 6, 7)):                    # one belt and one chest take what a whole row makes
        L.belt((-8, y), (x1, y)); L.ins(x1 + 1, y, "W"); L.put("passive-provider-chest", x1 + 2, y)
    return L
if __name__ == "__main__":
    kit = {(x, y) for x in range(2, 23) for y in range(2, 21)} | {(x, y) for x in range(24, 34) for y in range(-16, 28)}
    others = cells_of("mall_w", "port3", "boot_frame", "line_iron", "smelt_i0")
    E = mall_e(); E.save(pole=[SML], stand=[p for p in poles_of("mall_w") if p[1] < -9 and p[2] < 3], off=others | kit)
    N = Lay("ends"); only = lambda n: dict(use_filters=True, filters=[{"index": 1, "name": n, "quality": "normal", "comparator": "="}])
    N.ins(19, YB, "W", **only("steel-plate"), **limit("steel-plate", 1500)); N.put("storage-chest", 20, YB)          # steel and circuits for the network, off the end of B
    N.ins(17, YB + 1, "N", **only("electronic-circuit"), **limit("electronic-circuit", 1000)); N.put("storage-chest", 17, YB + 2)
    N.save(pole=[SML], stand=[p for p in poles_of("mall_e") if p[1] > 6], off=cells_of("mall_e", "boot_frame", "plant"))
    # two slots that have made what was wanted turn to arms: turrets where the labs were made, magazines where the tanks were
    V = Lay("arms_slots"); V.put("assembling-machine-1", -9, YB + 2, recipe="gun-turret"); V.ins(-8, YB + 5, "N", **limit("gun-turret", 40)); V.ask(-5, YB + 3, {"copper-plate": 40, "pipe": 20}); V.ins(-6, YB + 3, "E")
    V.put("assembling-machine-1", 15, YA - 4, recipe="firearm-magazine"); V.ins(16, YA - 5, "S", **limit("firearm-magazine", 600)); V.save()
    T = Lay("mall_tap"); T.put("splitter", -43, -12, "S"); T.belt((-43, -11), last="S"); T.save()
    C = RG.circuits(); C.save(pole=[MED], stand=[p for p in poles_of("smelt_i0", "taps") if p[2] >= -47 and p[1] < 0], off=cells_of("line_iron", "smelt_i0", "port2", "line_copper"))
    R = Lay("rg"); M, e = RG.spine_rg(R); u1 = RG.labs(M, e)
    F = Lay("bus1")
    F.belt((-43, -10), (-43, 4)); F.belt((-70, -29), (-70, 4)); F.belt((-49, -31), (-49, 4))
    F.drop(*(set(R.at) | set(C.at) | set(T.at))); F.save()
    P = Lay("port5"); P.put("roboport", -90, 6); P.save()
    a = {(x, y) for x in LANES for y in range(-30, 20)} | {(x + 1, y) for x in LANES for y in range(-30, 20)}
    R.save(pole=[SML], stand=[p for p in poles_of("line_copper") if -80 < p[1] < -60], off=a | {(x, 0) for x in range(-140, -110)} | set(P.at) | cells_of("line_copper"), file="rg")
    P5 = Lay("port5p"); P5.put("roboport", -90, 6); P5.save(pole=[SML], stand=[p for p in poles_of("rg") if -100 < p[1] < -78 and p[2] > -1], off=cells_of("rg") - {(p[1], p[2]) for p in poles_of("rg")})
    # the science block in two halves: what red needs, and the rest
    names = ["mall_e", "mall_tap", "circuits", "rg", "bus1", "port5", "line_copper", "port3", "mall_w", "line_iron", "smelt_i0", "smelt_c0", "tap_cu", "port4", "port2"]
    c = {n: cells_of(n) for n in names}
    for i, n in enumerate(names):
        for m in names[i + 1:]:
            both = c[n] & c[m] - {(q[1], q[2]) for q in poles_of(n)}
            if both: print("both", n, m, sorted(both)[:8])
