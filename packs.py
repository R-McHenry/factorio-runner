"""packs.py: white, yellow and purple packs. White lands on the pad inside the labs' loop; yellow is made on ring 4 and travels by robot to ring 1's feeder; purple is made on ring 2."""
from arms import *
W, Y, P, M = "space-science-pack", "utility-science-pack", "production-science-pack", "military-science-pack"
def pad(w):
    st = "pad"; lines = []; [w.clear(w.r3.xc(k) - 1, y, w.r3.xc(k) + 1, y + 4) for k in (5, 6, 7) for y in (47, 53)]      # six labs of the inner rows give the pad its ground
    e = w.at[72, 52]; w.nets["ring3"].remove(e); lines.append("decon 72,52,72,52"); w.at.pop((72, 52)); del w.ents[e.key]
    with w.stage(st):
        w.put("cargo-landing-pad", 74, 52, request_filters=request(space_science_pack=1000))
        for x in (71, 75): w.put("fast-inserter", x, 47, "S", use_filters=True, filters=[{"index": 1, "name": W, "quality": "normal", "comparator": "="}], on=(W, "<", 50), wire="red:ring3")
    return lines
def yellow(w):
    for row in "UL":
        for k in (8, 9): w.r4.inner(row, k, Y, 200, "yellow", am="assembling-machine-2", chest="passive-provider-chest", inp="fast-inserter")
def purple(w):
    r1, r2, st, A = w.r1, w.r2, "purple", dict(am="assembling-machine-2"); x = r1.xc(8)
    line = w.clear(x - 1, 27, x + 1, 31); r1.back("U", 8, "rail", 60, st, out="fast-inserter", **A)
    for k, i, n in ((10, "productivity-module", 8), (11, "electric-furnace", 6), (12, P, 40), (13, P, 40)): r2.back("U", k, i, n, st, **A)
    return [line]
def boards3(w):
    es = []
    def b(x, y, items, neg=False): k = w.at[x, y]; assert k.name == "constant-combinator"; k.attrs["sections"] = board({i: (-n if neg else n) for i, n in items.items()}); es.append(k)
    b(11, 22, {**FEED1, "coal": 40, "firearm-magazine": 10, "piercing-rounds-magazine": 10, "grenade": 10, "stone-wall": 20, Y: 30})
    b(10, 22, {**CEIL, "piercing-rounds-magazine": 40, "grenade": 40, "stone-wall": 50, "rail": 100}, True)
    b(42, 37, {"steel-plate": 40, PACKS[0]: 25, PACKS[1]: 25, "stone-brick": 25, M: 25, Y: 25, "rail": 60})
    b(85, 40, {**{p: 50 for p in PACKS}, M: 50, Y: 50, P: 50}); w.retune("boards3", es)
def all_packs():
    w = all_metal(); ironwest(w); guard2(w, "guardn", NORTH); guard2(w, "guardw", WEST); limits(w); arms(w); west_assault(w); padmaker(w)
    w.l_pad = pad(w); yellow(w); w.l_purple = purple(w); boards3(w); return w
if __name__ == "__main__":
    w = all_packs(); w.write(only=["arms", "arms4", "aw_port", "aw_guns", "pad", "yellow", "purple", "labs3_c"]); print(w.l_pad, w.l_purple)
    for s in ("pad", "yellow", "purple"): print(s, w.bill(s))
