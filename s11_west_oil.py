"""Stage 11: the west works. More depots; the southern oil field's crude goes by tank train to a second oil works in the west, by the lake."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s10_home import *
DEPOTS_W = [(-81, "n"), (-113, "n"), (-145, "n"), (-177, "n")]
W_OIL = dict(c=-81, side="s", end=98, name="West oil"); W_METAL = dict(c=-113, side="s", end=98, name="West metals")
CRUDE = dict(c=291, side="s", end=234, name="Crude oil")
def stubs11():
    p = Plan("west stubs")
    for s in (W_OIL, W_METAL): r = stub(p, s["c"], s["side"], s["name"]); assert r["end"] == s["end"], (r, s)
    return p
def crude_stub():
    """the depot at c 291 grows into a long stub down to the southern oil field"""
    p = Plan("crude stub"); r = stub(p, 291, "s", "Crude oil", n=83); assert r["end"] == 234, r
    big(p, [(298, y) for y in range(80, 230, 29)]); return p
def two_lane(p, st, near, far, hand="inserter", chest="iron-chest"):
    """a south stub's west side: `near` from the slots by the dead end, `far` from the outer ones, one lane each of belt c-5 (near on its east lane)"""
    q = Plat(st, True)
    for slots, pole, it in ((W1, 11, near), (W2, 18, far)):
        for t in slots: p.ins(*q.at(1, t), W, hand, **fl(it)); p.chest(*q.at(2, t), chest); p.ins(*q.at(3, t), W)
        p.add("medium-electric-pole", *q.at(2, pole))
    P4, P5, P3 = (lambda t: q.at(4, t)), (lambda t: q.at(5, t)), (lambda t: q.at(3, t))
    p.belt([P4(21), P4(14), P5(14), P5(0)]); p.add("transport-belt", *P5(-1), E)
    p.belt([P4(13), P4(1), P3(1), P3(0)]); p.add("transport-belt", *P3(-1), W)
    p.belt([P4(-1), P4(-2)])
def west_plats():
    p = Plan("west platforms"); two_lane(p, W_OIL, "coal", "steel-plate")
    unload(p, W_METAL, True, "iron-plate", belt_to=-1, chest="iron-chest"); unload(p, W_METAL, False, "copper-plate", belt_to=-1, chest="iron-chest"); return p
def all_track():
    """every track plan as it should stand now"""
    a = Plan("the Line"); main(a, XW2, X0); L = [a]
    q = track1(); old = Plan("o"); e = old.track(X0, YW, 12, "L2S11R10"); old.signal(e[0]); old.signal(e[14]); O = {(k["name"], k["position"]["x"], k["position"]["y"]) for k in old.ents}
    q.ents = [k for k in q.ents if (k["name"], k["position"]["x"], k["position"]["y"]) not in O or k["position"]["y"] in (YE, YW)]; L.append(q)
    L += [stubs1(), stubs3(), stubs5(), stubs6(), track8(), depots([d for d in DEPOTS if d[0] != 291]), depots(DEPOTS_W), stubs11(), rg_all()]
    return L
def all_works():
    return [fe_in(("w", "e")), fe_out(), coal_far(), coal_more(), mine_fe(), power_line(), mine_cu(), smelt_pair(CU_IN, CU_OUT, "copper-ore", ("w", "e")), power3(), rg_block(), rg_labs(), plats5(), blue_plats(),
            steel_works(), coal_south(), power8(), links8(), mine_far(), west_plats(), oil_taps(), home_in()]
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
