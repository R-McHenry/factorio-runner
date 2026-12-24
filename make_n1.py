"""n1: the outpost on Nauvis: coal, iron, copper and stone by drills into chests, everything else by robots; steam power by the lake; military science and six labs."""
import json, lib, collections
from lib import *
from make_s21 import need
from make_s19 import ask as eff
DR, EF, SP = "electric-mining-drill", "electric-furnace", "solar-panel"
def rows(L, units):
    """a unit: machine, hand and request chest, hand and network chest; two efficiency modules"""
    for cx, cy, kind, rec, ask, lim in units:
        at = dict(recipe=rec, items=eff(A2)) if kind == A2 else {}
        L.add(kind, cx, cy, **at); L.ins(cx - 1, cy - 2, "N")
        r = ask or {k: v * 3 for k, v in need(rec).items()}
        L.add(REQ, cx - 1, cy - 3, **reqs(**{k.replace("-", "_"): v for k, v in r.items()}))
        if lim: L.ins(cx + 1, cy - 2, "S", **limit(rec, lim)); L.add(PASS, cx + 1, cy - 3, bar=6)
        L.pole((cx, cy - 2))
if __name__ == "__main__":
    keep = dict(lib.POLES); lib.POLES.clear()
    # what the spider builds first
    L = Lay("n0_seed"); L.tl("cargo-landing-pad", 18, 41); L.pole((7, 45), kind=BIG); L.tl("roboport", 8, 43)
    for i in range(4): L.add(STORE, 12, 43 + i)
    L.pole((7, 41), (7, 47)); 
    for x in (-1, 3):
        for y in (40, 43, 46, 49): L.add(SP, x, y)
    L.pole((1, 42), (1, 47)); L.write()
    N = Lay("n1_nauvis"); N.used.update(L.used)
    for x, y in ((33, 42), (55, 38), (55, 7), (-12, 60), (-36, 46), (-30, 16), (-30, -3)): N.pole((x, y), kind=BIG)
    for x, y in ((56, 37), (56, 6), (-11, 59), (-35, 45), (-29, -4)): N.tl("roboport", x, y)
    # steam
    N.add("offshore-pump", -42, -29); N.pipe((-42, -28), (-42, -24), (-40, -24)); N.pipe((-36, -24), (-36, -24)); N.pipe((-32, -24), (-32, -24))
    for x in (-38, -34, -30):
        N.add("boiler", x, -24, "S"); N.ins(x, -25, "N"); N.add(REQ, x, -26, **reqs(coal=50)); N.add("steam-engine", x, -20); N.add("steam-engine", x, -15)
    N.pole((-36, -25), (-32, -25), (-36, -17), (-32, -17), (-32, -9))
    N.name = "n1a_steam"; N.write(); first = len(N.ents); N.wires = []; ents0 = list(N.ents); N.name = "n1b_mines"
    def mine(x1, x2, ys):
        for y in ys: N.add(DR, x1, y, "E", items=eff(DR)); N.add(PASS, x1 + 2, y, bar=20); N.add(DR, x2, y, "W", items=eff(DR)); N.add(PASS, x2 - 2, y, bar=20)
    mine(-12, -6, (68, 72, 76)); N.pole((-9, 66), (-9, 70), (-9, 74))
    mine(44, 50, (49, 53, 57)); N.pole((47, 51), (47, 47), (52, 42), (47, 55))
    mine(-44, -38, (29, 33)); N.pole((-41, 31), (-41, 36), (-38, 42))
    mine(59, 65, (-14, -10)); N.pole((62, -12), (62, -5), (58, 1))
    # guns
    for x, y in ((-27, -20), (-50, -20), (64, -5), (51, -5)):
        N.tl("gun-turret", x, y); N.ins(x + 2, y, "E"); N.add(REQ, x + 3, y, **reqs(firearm_magazine=30)); N.ins(x + 4, y, "W"); N.tl("gun-turret", x + 5, y); N.pole((x + 3, y - 1))
    N.pole((-42, -21))
    N.write(); N.wires = []; N.name = "n1c_works"
    # the works
    rows(N, [(0, 56, EF, "iron-plate", {"iron-ore": 100}, 1000), (4, 56, EF, "iron-plate", {"iron-ore": 100}, 1000), (8, 56, EF, "copper-plate", {"copper-ore": 50}, 400), (12, 56, EF, "steel-plate", {"iron-plate": 50}, 300), (16, 56, EF, "stone-brick", {"stone": 50}, 300),
             (20, 56, A2, "stone-wall", None, 200), (24, 56, A2, "firearm-magazine", None, 400), (28, 56, A2, "piercing-rounds-magazine", None, 200),
             (0, 36, A2, "grenade", None, 100), (4, 36, A2, "military-science-pack", None, 1000)]
         + [(x, 36, "lab", None, {"automation-science-pack": 12, "logistic-science-pack": 12, "military-science-pack": 12, "chemical-science-pack": 12, "space-science-pack": 12, "utility-science-pack": 12}, 0) for x in (8, 12, 16, 20, 24, 28)])
    N.write(); n0 = collections.Counter(e[1] for e in L.ents); seen = {(e[1], e[2], e[3]): e for e in N.ents}; N.ents = list(seen.values()); n1 = collections.Counter(e[1] for e in N.ents); pol0 = {(e[2], e[3]) for e in L.ents if e[1] in (POLE, BIG)}
    for e in N.ents:
        if (e[2], e[3]) in pol0 and e[1] in (POLE, BIG): n1[e[1]] -= 1
    print("seed", dict(n0)); print("rest", dict(n1)); json.dump(dict(seed=n0, rest=n1), open(os.path.join(OUT, "nauvis_bill.json"), "w"))
    keep_n = dict(lib.POLES); lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
    # the silo that lifts the spidertron on: made here out of Nauvis' own steel, the rest comes with Wren
    keep = dict(lib.POLES); lib.POLES.clear(); lib.POLES.update({k: v for k, v in keep_n.items()})
    S = Lay("_n2_silo"); rows(S, [(-4, 36, A2, "rocket-silo", {k: v for k, v in need("rocket-silo").items()}, 1), (-8, 36, A2, "pipe", None, 120), (32, 56, EF, "iron-plate", {"iron-ore": 100}, 1500), (36, 56, EF, "iron-plate", {"iron-ore": 100}, 1500), (-4, 56, EF, "steel-plate", {"iron-plate": 50}, 1200), (-8, 56, EF, "steel-plate", {"iron-plate": 50}, 1200)]); S.write()
    C = Lay("n3_concrete"); C.add(A2, -44, -27, "E", recipe="concrete"); C.ins(-45, -25, "S"); C.add(REQ, -45, -24, **reqs(iron_ore=10, stone_brick=40)); C.ins(-43, -25, "N", **limit("concrete", 1000)); C.add(PASS, -43, -24); C.pole((-46, -27)); C.write()
    K = Lay("n4_bricks"); rows(K, [(-12, 56, EF, "stone-brick", {"stone": 100}, 1000), (-16, 56, EF, "stone-brick", {"stone": 100}, 1000)]); K.write()
    T = Lay("n2b_silo"); T.add("rocket-silo", 10, 15, recipe="rocket-part", use_transitional_requests="true"); T.ins(7, 20, "S"); T.add(REQ, 7, 21, **reqs(low_density_structure=60, processing_unit=60, rocket_fuel=60)); T.pole((8, 27), (5, 21), (5, 13)); T.write()
    U = Lay("n5_store"); [U.add(REQ, 33 + i, 16, **reqs(**{k: n})) for i, (k, n) in enumerate([("iron_ore", 2000), ("carbon", 1000), ("space_science_pack", 4000), ("electronic_circuit", 1000)])]; U.write()  # what the ships let down goes on into these chests, so the pad has room
    lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
