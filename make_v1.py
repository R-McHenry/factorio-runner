"""v1: the foothold on Vulcanus: tungsten out of rocks, acid from one geyser, lava by one pump, four foundries, metallurgic science, five labs.
S is the seat by the lava (154,50), G the geyser (104,-35), M a port between them."""
import json, lib, collections
from lib import *
from make_s21 import need
from make_s19 import ask as eff
from make_n1 import rows
DR, SP, FO, EMP = "electric-mining-drill", "solar-panel", "foundry", None
if __name__ == "__main__":
    keep = dict(lib.POLES); lib.POLES.clear()
    L = Lay("v0_seed"); L.tl("cargo-landing-pad", 136, 41); L.pole((151, 50), kind=BIG); L.tl("roboport", 152, 48)
    for x, y in ((156, 47), (156, 48), (156, 49), (151, 47)): L.add(STORE, x, y)
    L.pole((151, 45), (151, 41), (154, 36), (147, 36))
    for x, y in ((152, 38), (149, 38), (152, 35), (149, 35)): L.add(SP, x, y)
    L.write()
    N = Lay("v1a_power"); N.used.update(L.used)
    for x, y in ((132, 33), (113, 16), (100, -4), (101, -27)): N.pole((x, y), kind=BIG)
    N.tl("roboport", 114, 14); N.tl("roboport", 102, -29)
    for x in (129, 133, 136, 140, 143):
        for y in (21, 24, 27, 30):
            if x < 143 or y < 27: N.add(SP, x, y)
    N.pole((131, 22), (131, 28), (138, 22), (138, 28), (145, 22))
    for x, y in ((160, 49), (160, 51), (162, 49), (162, 51), (164, 49), (164, 51)): N.tl("accumulator", x, y)
    N.pole((159, 48), (166, 50))
    N.write(); N.wires = []; N.name = "v1b_carbide"
    # the geyser: acid straight into the carbide maker
    N.add("pumpjack", 104, -35); N.add(A2, 105, -38, "S", recipe="tungsten-carbide"); N.ins(103, -38, "W"); N.add(REQ, 102, -38, **reqs(tungsten_ore=100, carbon=50))
    N.ins(107, -38, "W", **limit("tungsten-carbide", 400)); N.add(PASS, 108, -38, bar=10); N.pole((101, -33), (102, -36), (107, -36))
    # the foundry maker: a barrel emptied into it
    N.add(A2, 146, 45, recipe="foundry"); N.add(A2, 146, 41, recipe="empty-lubricant-barrel"); N.pipe((146, 43), (146, 43))
    N.ins(148, 45, "E"); N.add(REQ, 149, 45, **reqs(**{k.replace("-", "_"): v for k, v in need("foundry").items() if k != "lubricant"})); N.ins(148, 46, "W"); N.add(PASS, 149, 46)
    N.ins(148, 41, "E"); N.add(REQ, 149, 41, **reqs(lubricant_barrel=2)); N.ins(148, 40, "W"); N.add(PASS, 149, 40); N.pole((148, 43)); N.write(); N.wires = []; N.name = "v1c_foundries"
    # calcite
    N.add(DR, 163, 71, "E", items=eff(DR)); N.add(PASS, 165, 71, bar=10); N.add(DR, 169, 71, "W", items=eff(DR)); N.add(PASS, 167, 71, bar=10); N.pole((166, 69), (167, 64), (167, 57))
    # lava, iron and copper below, plate and science above: each pair kisses
    N.add("offshore-pump", 174, 46, "E"); N.pipe((173, 46), (157, 46))
    mod = json.dumps([{"id": {"name": "efficiency-module"}, "items": {"in_inventory": [{"inventory": 4, "stack": i} for i in range(4)]}}], separators=(",", ":"))
    for x, y, r in ((158, 43, "molten-iron-from-lava"), (158, 38, "tungsten-plate"), (166, 43, "molten-copper-from-lava"), (166, 38, "metallurgic-science-pack")): N.add(FO, x, y, recipe=r, items=mod)
    N.add(REQ, 162, 43, **reqs(calcite=20)); N.ins(161, 43, "E"); N.ins(163, 43, "W"); N.ins(155, 43, "E"); N.add(PASS, 154, 43); N.ins(169, 43, "W"); N.add(PASS, 170, 43)
    N.add(REQ, 162, 38, **reqs(tungsten_ore=40)); N.ins(161, 38, "E"); N.ins(161, 37, "W"); N.add("steel-chest", 162, 37, bar=2); N.ins(163, 37, "W"); N.add(REQ, 162, 39, **reqs(tungsten_carbide=30)); N.ins(163, 39, "W")
    N.ins(169, 38, "W"); N.add(PASS, 170, 38); N.pole((162, 40), (155, 41), (169, 41)); N.write(); N.wires = []; N.name = "v1d_labs"
    D = Lay("v2_drill"); D.add(FO, 158, 38, recipe="big-mining-drill"); D.add(REQ, 162, 38, **reqs(tungsten_carbide=20, advanced_circuit=10, electric_engine_unit=10, electric_mining_drill=1)); D.write()  # one big drill in the plate foundry opens the plate itself; then v2_plate gives it back its work
    D = Lay("v2_plate"); D.add(FO, 158, 38, recipe="tungsten-plate"); D.add(REQ, 162, 38, **reqs(tungsten_ore=40)); D.write()
    D = Lay("v2_steel"); D.add(FO, 158, 38, recipe="casting-steel"); D.add(PASS, 162, 37); D.write()  # the last steel for the silo, cast on the spot; then v2_plate again
    D = Lay("v3_maker"); D.add(A2, 146, 45, recipe="rocket-silo"); D.add(REQ, 149, 45, **reqs(steel_plate=1000, processing_unit=200, electric_engine_unit=200, pipe=100, concrete=1000)); D.write()  # the foundry maker makes one rocket silo
    D = Lay("v3_silo"); D.add("rocket-silo", 142, 58, recipe="rocket-part", use_transitional_requests="true"); D.ins(147, 55, "E"); D.add(REQ, 148, 55, **reqs(low_density_structure=50, processing_unit=50, rocket_fuel=50)); D.pole((147, 53)); D.write()
    rows(N, [(x, 38, "lab", None, {p + "-science-pack": 12 for p in ("automation", "logistic", "chemical", "space", "metallurgic", "utility", "production", "electromagnetic")}, 0) for x in (127, 131, 135, 139, 143)])
    N.write()
    n0 = collections.Counter(e[1] for e in L.ents); seen = {(e[1], e[2], e[3]): e for e in N.ents}; pol0 = {(e[2], e[3]) for e in L.ents if e[1] in (POLE, BIG)}
    n1 = collections.Counter(e[1] for e in seen.values() if not (e[1] in (POLE, BIG) and (e[2], e[3]) in pol0)); print("seed", dict(n0)); print("rest", dict(n1))
    json.dump(dict(seed=n0, rest=n1), open(os.path.join(OUT, "vulcanus_bill.json"), "w")); lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
