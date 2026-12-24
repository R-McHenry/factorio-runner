"""blue.py: the second loop, for chemical science: red circuits, engines, packs. Iron, copper, circuits, steel, plastic and sulfur come by belt, each through a gate of its own."""
from oilworks import *

def ring2(w):
    r = Ring(w, 24, "ring2", n=14, st="ring2_a", x0=44); w.r2 = r; st = "ring2_a"
    with w.stage(st):
        w.pole(43, 38, "main")
        # copper: off the eastern trunk before it goes under
        for c in ((34, 21),): e = w.at.pop(c); del w.ents[e.key]
        w.put("splitter", 34, 22, "E"); b = w.belt([(35, 22), (35, 26), (36, 26)]); w.ug(37, 26, "E", 4); w.put("transport-belt", 42, 26, "E")
        # iron: off the eastern trunk beside the port
        e = w.at.pop((40, 34)); del w.ents[e.key]
        w.put("splitter", 41, 34, "N"); w.belt([(41, 33), (41, 32), (42, 32)])
        # circuits: the other half of the works' belt
        w.belt([(44, 16), (44, 21), (45, 21), (45, 22)]); w.ug(45, 23, "S", 2)          # under the loop: they join from inside, on the lane that has room
        # steel: a hand takes it off the first loop
        w.put("fast-inserter", 35, 33, "W", use_filters=True, filters=[{"index": 1, "name": "steel-plate", "quality": "normal", "comparator": "="}], on=("steel-plate", ">", 10), wire="red:ring")
        w.belt([(36, 33), (38, 33)]); w.ug(39, 33, "E", 3)
        # plastic and sulfur, from the north round the east
        w.put("fast-inserter", 21, -39, "S", on=("petroleum-gas", ">", 100), wire="red:oil"); w.put("long-handed-inserter", 27, -39, "S", on=("petroleum-gas", ">", 100), wire="red:oil")
        pb = w.belt([(21, -40), (91, -40), (91, 28)]); pb[-1].d = "W"; read_belt(pb[3]); w.hang(pb[3], "red", "oil")
        sb = w.belt([(27, -41), (93, -41), (93, 32), (91, 32)]); read_belt(sb[3]); w.hang(sb[3], "red", "oil")
    r.gate(43, 26, "E", "copper-plate", 80, st); r.gate(43, 32, "E", "iron-plate", 120, st); r.gate(45, 26, "W", "electronic-circuit", 90, st); r.gate(43, 33, "E", "steel-plate", 30, st)
    r.gate(90, 28, "W", "plastic-bar", 50, st); r.gate(90, 32, "W", "sulfur", 20, st)
    F = dict(inp="fast-inserter", out="fast-inserter"); A = dict(am="assembling-machine-2")
    r.outer("T", 0, "iron-gear-wheel", 40, "ring2_b", **F, **A); r.outer("T", 1, "pipe", 50, "ring2_b", **F, **A)
    for k in (2, 3, 4): r.outer("T", k, "copper-cable", 110, "ring2_b", **F, **A)
    for k in range(5, 14): r.outer("T", k, "advanced-circuit", 50, "ring2_b", inp="fast-inserter", **A)
    for k in range(0, 10): r.back("U", k, "engine-unit", 25, "ring2_c", **A)
    for k in range(0, 12): r.outer("B", k, "chemical-science-pack", 30, "ring2_d", **A)
    for k in range(0, 12):                       # blue packs leave the last few red circuits to the makers further on
        h = w.at[r.xc(k) - 1, 37]; h.attrs.update(circuit_enabled=True, circuit_condition=cond(("advanced-circuit", ">", 8))); w.hang(h, "red", "ring2")
    r.tap(0, "chemical-science-pack", 100, "ring2_d", chest="passive-provider-chest")
    w.autopoles(st, "oil", [w.at[21, -39], w.at[27, -39]])
    return r

def labs2(w):
    """A second row of labs behind the first: a hand passes the packs on from lab to lab."""
    with w.stage("labs_c"):
        for x, y in ((-12, 46), (-4, 46), (4, 46)): e = w.at.pop((x, y)); w.nets["main"].remove(e); del w.ents[e.key]
        for x in (-15, -9, -3, 3): w.pole(x, 43, "main")
        for k in range(8): x = w.r1.xc(k); w.put("inserter", x, 43, "N", logi=("coal", ">", 50)); w.put("lab", x, 45)

def all_blue():
    w = all_oil(); ring2(w); labs2(w); return w

if __name__ == "__main__":
    w = all_blue(); w.write(); recap(w); fasthands(w)
    for s in ("ring2_a", "ring2_b", "ring2_c", "ring2_d", "labs_c"): print(s, w.bill(s))
