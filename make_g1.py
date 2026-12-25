"""g1: the foothold on Gleba: fruit by the spidertron, two processors, nutrients out of spoilage and mash, eggs bred by the water, bioflux, agricultural science. Everything by robots from chest to chest: what spoils goes round again as spoilage."""
import json, lib, collections
from lib import *
from make_s19 import ask as eff
BC, SP = "biochamber", "solar-panel"
def unit(L, cx, cy, kind, rec, ask, item, lim, d=None, bar=8):
    L.add(kind, cx, cy, *([d] if d else []), recipe=rec, **(dict(items=eff(A2)) if kind == A2 else {})); L.ins(cx - 1, cy - 2, "N")
    j = json.loads(reqs(**{k.replace("-", "_"): v for k, v in ask.items()})["request_filters"]); j["trash_not_requested"] = True
    L.add(REQ, cx - 1, cy - 3, request_filters=json.dumps(j, separators=(",", ":")))
    L.ins(cx + 1, cy - 2, "S", **limit(item, lim)); L.add(PASS, cx + 1, cy - 3, bar=bar); (cx, cy) == (108, 14) or L.pole((cx, cy - 2))
if __name__ == "__main__":
    keep = dict(lib.POLES); lib.POLES.clear()
    L = Lay("g0_seed"); L.tl("cargo-landing-pad", 94, -12); L.pole((109, -3), kind=BIG); L.tl("roboport", 110, -5)
    for x, y in ((114, -6), (114, -5), (114, -4), (109, -6)): L.add(STORE, x, y)
    L.pole((109, -8), (109, -12), (112, -17), (105, -17))
    for x, y in ((110, -15), (107, -15), (110, -18), (107, -18)): L.add(SP, x, y)
    L.write()
    W = Lay("g6_power")
    for px in (94, 102, 110, 118, 126):
        for y in (-39, -42, -45): W.add(SP, px - 2, y); W.add(SP, px + 2, y)
        W.pole((px, -33), (px, -39), (px, -45))
    for x in (116, 118, 121, 123):
        for y in (-11, -9, -7, -5): W.tl("accumulator", x, y)
    W.pole((119, -17), (120, -10), (120, -4)); W.write(); lib.POLES.clear(); lib.POLES.update({f"P_{x}_{y}": [x, y, k] for x, y, k in [(109, -3, BIG)] + [(a, b, POLE) for a, b in ((109, -8), (109, -12), (112, -17), (105, -17))]})
    N = Lay("g1_power"); N.used.update(L.used)
    for px in (94, 102, 110, 118, 126):
        for y in (-24, -27, -30, -33, -36): N.add(SP, px - 2, y); N.add(SP, px + 2, y)
        N.pole((px, -27), (px, -33))
    N.pole((110, -22), (119, -17))
    for x in (116, 118, 120, 122): N.tl("accumulator", x, -16 + 1); N.tl("accumulator", x, -13)
    N.write(); N.wires = []; N.name = "g2_plant"
    unit(N, 96, 6, A2, "yumako-processing", {"yumako": 60}, "yumako-mash", 90)
    unit(N, 100, 6, A2, "jellynut-processing", {"jellynut": 40}, "jelly", 120)
    unit(N, 104, 6, A2, "nutrients-from-spoilage", {"spoilage": 4000}, "nutrients", 60)
    for x in (103, 104, 105): N.ins(x, 8, "S"); N.add(REQ, x, 9, **reqs(spoilage=1000))  # ten spoilage a nutrient: one hand is too slow
    N.pole((106, 9))
    # N.add(REQ, 91, 3, **reqs(yumako_seed=400)); N.add(REQ, 92, 3, **reqs(jellynut_seed=400)): the flux and pack chambers need these two chests  # seeds stack by ten and would fill the shelves
    unit(N, 108, 6, A2, "biochamber", {"iron-plate": 40, "electronic-circuit": 10, "nutrients": 10, "pentapod-egg": 1, "landfill": 2}, "biochamber", 1)
    N.write(); N.wires = []; N.name = "g3_chambers"
    unit(N, 120, 14, BC, "pentapod-egg", {"pentapod-egg": 1, "nutrients": 100}, "pentapod-egg", 8, d="S"); N.ins(120, 11, "E", filters='[{"comparator":"=","index":1,"name":"pentapod-egg","quality":"normal"}]', use_filters="true")  # one egg asked for: the maker of chambers must get the others
    N.pole((112, 11), (116, 12), (108, 12))
    N.add("offshore-pump", 126, 15, "E"); N.pipe((125, 15), (125, 16)); N.pipe((124, 16), (121, 16))
    N.write(); N.wires = []; N.name = "g3b_mash"
    unit(N, 100, 14, BC, "nutrients-from-yumako-mash", {"yumako-mash": 40, "nutrients": 10}, "nutrients", 200)
    N.write(); N.wires = []; N.name = "g4_flux"
    unit(N, 104, 14, BC, "bioflux", {"yumako-mash": 45, "jelly": 36, "nutrients": 20}, "bioflux", 200)
    N.write(); N.wires = []; N.name = "g5_science"
    unit(N, 108, 14, BC, "agricultural-science-pack", {"bioflux": 20, "pentapod-egg": 3, "nutrients": 20}, "agricultural-science-pack", 2000)
    N.write()
    P = Lay("g2b_pipe"); P.add(A2, 108, 6, recipe="pipe"); P.add(REQ, 107, 3, **reqs(iron_plate=12)); P.ins(109, 4, "S", **limit("pipe", 8)); P.write()  # the maker of chambers first makes the pipes for the pump; then g2_plant is laid again
    U = Lay("g7_guard")
    for x, y in ((117, 8), (123, 9), (116, 17), (110, 9)): U.tl("gun-turret", x, y)
    U.write()  # the raid's four turrets, afterwards, against what hatches
    G = Lay("g8_labs")  # three labs in a row, each hands the packs on to the next
    G.add(REQ, 112, -19, **reqs(automation_science_pack=50, logistic_science_pack=50, chemical_science_pack=50, space_science_pack=50, agricultural_science_pack=50, utility_science_pack=20, military_science_pack=30))
    for x in (113, 117, 121): G.ins(x, -19, "W"); G.tl("lab", x + 1, -20)
    G.write()
    F = Lay("g9_farm")  # a tower on natural yumako soil, its own light, a chest of seeds and one of fruit; the spidertron comes and goes
    F.tl("agricultural-tower", -20, 220); F.add(STORE, -22, 220); F.ins(-21, 220, "W"); F.add(STORE, -22, 221); F.ins(-21, 221, "E")
    F.pole((-21, 222), (-19, 214), (-26, 214), (-12, 214))
    for x in (-29, -26, -23, -20, -17, -14): F.tl(SP, x, 211); F.tl(SP, x, 215)
    for y in (211, 215, 217): F.tl("accumulator", -11, y)
    F.write()
    T = Lay("g10_tower"); unit(T, 108, 6, A2, "agricultural-tower", {"steel-plate": 10, "electronic-circuit": 3, "spoilage": 20, "landfill": 1}, "agricultural-tower", 2); T.write()
    H = Lay("g11_guard2")
    for x, y in ((117, -23), (106, -21), (127, 3), (127, 10), (90, 10), (88, -3), (98, 18), (126, -20)): H.tl("gun-turret", x, y)
    H.write()
    M = Lay("g12_mash")  # two more mills for the farm's fruit
    for x in (92, 112): unit(M, x, 6, A2, "yumako-processing", {"yumako": 60}, "yumako-mash", 90)
    M.write()
    R = Lay("g_raid")
    for x in range(3):
        for y in range(3): R.tl("gun-turret", 2 * x, 2 * y)
    R.write()
    n0 = collections.Counter(e[1] for e in L.ents); n1 = collections.Counter(e[1] for e in N.ents); print("seed", dict(n0)); print("all", dict(n1))
    json.dump(dict(all={**n1}), open(os.path.join(OUT, "gleba_bill.json"), "w")); lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
