"""Stage 8: the line goes on west to x -340, with a stub south to the great copper field (8.6 M) at -410,215."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s7_depot import *
XW2 = -340
CU_FAR = dict(c=-325, side="s", end=190, name="Cu mine")
def old_west_end2():
    """the teardrop at x -50 and its signals are ordered out"""
    p = Plan("old end"); e = p.track(XW, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    q = Plan("stay"); main(q, XW, X0); stay = {(e_["name"], e_["position"]["x"], e_["position"]["y"]) for e_ in q.ents}
    p.ents = [e_ for e_ in p.ents if (e_["name"], e_["position"]["x"], e_["position"]["y"]) not in stay]
    return take_plan(p)
def track8():
    p = Plan("line far west"); main(p, XW2, XW)
    e = p.track(XW2, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    p.track(e[-1][0], YE, 4, f"S{(XW2-e[-1][0])//2}")
    for x in range(-300, -50, 40): p.signal((x, YE, 4)); p.signal((x, YW, 12))
    r = stub(p, CU_FAR["c"], "s", CU_FAR["name"], n=61, limit=2); assert r["end"] == CU_FAR["end"], r
    # a second signal pair is not needed: the stub holds one train, the next waits in a depot
    p.ents[-1]["manual_trains_limit"] = 1
    for e_ in p.ents:
        if e_["name"] == "train-stop": e_["manual_trains_limit"] = 1
    return p
XD = [-427, -424, -420, -417, -413, -410, -406, -403, -399, -396]
def mine_far(rows=(216, 224), xs=XD):
    p = Plan("far copper"); c, end = CU_FAR["c"], CU_FAR["end"]
    for b, bx in zip(rows, (c-5, c+4)):
        for x in xs: p.add(DR, x, b-3, S); p.add(DR, x, b+1, N)
        p.belt([(xs[0], b), (bx, b), (bx, end-21)])
        for x in range(xs[0]+6, -330, 7): p.add("medium-electric-pole", x, b-1) if x > xs[-1]+3 else None
        for x in (-421, -414, -407, -400, -393): p.add("medium-electric-pole", x, b+1) if x < xs[-1]+4 else None
    load(p, CU_FAR, True); load(p, CU_FAR, False)
    return p
def power8():
    p = Plan("far west power"); big(p, [(x, 52) for x in range(-76, -330, -29)]+[(-312, 80), (-312, 108), (-312, 136), (-312, 164)])
    return p
def links8():
    p = Plan("far west links"); big(p, [(-48, 52)])
    poles(p, [(-47, 45), (-48, 38), (-314, 167), (-320, 168), (-332, 185), (-332, 193), (-332, 201), (-332, 209), (-428, 217), (-428, 225)]); return p
def cu_east():
    """the east half of the copper smelter"""
    p = smelt_pair(CU_IN, CU_OUT, "copper-ore", ("w", "e"), "copper smelter")
    for e in p.ents:
        if e["name"] == "wooden-chest": e["name"] = "iron-chest"
    # what stands already is left out
    H = jl("R={} for _,e in pairs(S.find_entities_filtered{area={{150,70},{205,130}},force=F}) do R[#R+1]=e.position.x..','..e.position.y end"); H = set(H)
    p.ents = [e for e in p.ents if "%g,%g" % (e["position"]["x"], e["position"]["y"]) not in H]
    return p
def quick_unload(st, wests=(True,)):
    for w in wests:
        q = Plat(st, w)
        for t in W1+W2: x, y = q.at(1, t); fk("upgrade", f"@{x},{y}", "inserter", "fast-inserter")
def trains8():
    p = Plan("trains 8")
    train(p, CU_FAR, "copper-ore", "Cu mine", "Cu smelter", cond=cond_load(0), group="Copper ore")
    for q in p.sched: q["schedule"]["records"][1]["wait_conditions"] = UN
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
