"""Stage 6: blue works. Metals come to c 207 N, plastic, sulfur and steel to c 239 N; a steel works at c 233 S (iron in) and c 265 S (steel out)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_oil import *
BL_METAL = dict(c=207, side="n", end=8, name="Blue works metals"); BL_GOODS = dict(c=239, side="n", end=8, name="Blue works goods")
ST_IN = dict(c=233, side="s", end=98, name="Steel works"); ST_OUT = dict(c=265, side="s", end=98, name="Steel")
def stubs6(which=(BL_METAL, BL_GOODS, ST_IN, ST_OUT)):
    p = Plan("stubs 6")
    for s in which: r = stub(p, s["c"], s["side"], s["name"]); assert r["end"] == s["end"], (r, s)
    return p
def blue_plats():
    p = Plan("blue platforms")
    unload(p, BL_METAL, True, "iron-plate", belt_to=-3); unload(p, BL_METAL, False, "copper-plate", belt_to=-3)
    # west side of the goods stub: sulfur from the far wagon's slots, plastic from the near one's; they meet on x 234, one lane each
    q = Plat(BL_GOODS, True)
    for slots, pole, it in ((W1, 11, "plastic-bar"), (W2, 18, "sulfur")):
        for t in slots: p.ins(*q.at(1, t), W, **fl(it)); p.chest(*q.at(2, t)); p.ins(*q.at(3, t), W)
        p.add("medium-electric-pole", *q.at(2, pole))
    p.belt([(234, 29), (234, 22), (233, 22), (233, 7)]); p.cells.pop((233, 7)); p.ents.pop(); p.add("transport-belt", 233, 7, E)
    p.belt([(234, 21), (234, 9), (235, 9), (235, 7)]); p.cells.pop((235, 7)); p.ents.pop(); p.add("transport-belt", 235, 7, W)
    p.belt([(234, 7), (234, 5)])
    unload(p, BL_GOODS, False, "steel-plate", belt_to=-3)
    return p
def steel_works():
    p = smelt_pair(ST_IN, ST_OUT, "iron-plate", ("w",), "steel works"); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
