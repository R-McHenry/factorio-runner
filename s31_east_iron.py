"""Stage 31: the Line goes on east to x 430 (teardrop to 478). A north stub at c 447 loads the 11 M iron field at (545,-70); a second iron smelter stands south of the new stretch (c 341 in, c 373 out)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s30_more_ore import *
XE = 430
FE2 = dict(c=447, side="n", end=-62, name="Fe mine 2"); IN2 = dict(c=341, side="s", end=98, name="Fe smelter 2"); OUT2 = dict(c=373, side="s", end=98, name="Iron")
def east_track():
    p = Plan("line east"); main(p, X1, XE); east_end(p, XE)
    for x in (298, 330, 362, 394, 426): p.signal((x, YE, 4)); p.signal((x, YW, 12))
    return p
def old_east_end():
    """what the old teardrop laid and the new line does not use"""
    p = Plan("old end"); east_end(p, X1)
    q = Plan("stay"); main(q, X1, XE); stay = {(e_["name"], e_["position"]["x"], e_["position"]["y"], e_.get("direction", 0)) for e_ in q.ents}
    stay |= {(e_["name"], e_["position"]["x"], e_["position"]["y"], e_.get("direction", 0)) for e_ in stubs31().ents}
    p.ents = [e_ for e_ in p.ents if (e_["name"], e_["position"]["x"], e_["position"]["y"], e_.get("direction", 0)) not in stay]
    return p
def stubs31(which=(FE2, IN2, OUT2)):
    p = Plan("stubs 31")
    for s in which:
        r = stub(p, s["c"], s["side"], s["name"], n=15 if s["side"] == "s" else 50); assert r["end"] == s["end"], (r, s)
    return p
def power31():
    p = Plan("power 31"); big(p, [(x, 52) for x in (312, 341, 370, 399, 428)]+[(452, y) for y in (36, 8, -20, -44)]+[(481, -56), (508, -64)]); return p
XF = list(range(530, 560, 3))
def mine2(n=10, rows=(-74, -62)):
    """two belts of drills over the field, running west to both sides of the stub"""
    p = Plan("iron mine 2"); c, end = FE2["c"], FE2["end"]; xs = XF[:n]
    for b, bx in zip(rows, (c-5, c+4)):
        for x in xs: p.add(DR, x, b-3, S); p.add(DR, x, b+1, N)
        for x in range(xs[0]-1, xs[-1]+3, 7): p.add("medium-electric-pole", x-1 if x == xs[0]-1 else x, b-4 if b == rows[0] else b+4)
    X = xs[-1]+2
    p.belt([(X, rows[0]), (c-5, rows[0]), (c-5, end+21)]); p.belt([(X, rows[1]), (c+8, rows[1]), (c+8, end+1), (c+4, end+1), (c+4, end+21)] if rows[1] != end else [(X, rows[1]), (c+4, rows[1]), (c+4, end+21)])
    load(p, FE2, True, hand="fast-inserter", hand2="fast-inserter", chest="iron-chest"); load(p, FE2, False, hand="fast-inserter", hand2="fast-inserter", chest="iron-chest"); return p
def smelter2(sides=("w",)):
    p = smelt_pair(IN2, OUT2, "iron-ore", sides, "iron smelter 2", hand="fast-inserter", furnace="steel-furnace")
    for e in p.ents:
        if e["name"] == "inserter": e["name"] = "fast-inserter"
        if e["name"] == "wooden-chest": e["name"] = "iron-chest"
    return p
def wire(x0, y0, x1, y1):
    """a copper wire between two standing poles, the way a player drags one"""
    return lua(f"local W=defines.wire_connector_id.pole_copper local a=S.find_entities_filtered{{type='electric-pole',position={{{x0},{y0}}},radius=.6}}[1] local b=S.find_entities_filtered{{type='electric-pole',position={{{x1},{y1}}},radius=.6}}[1] if not a or not b then P('no pole') return end P(a.get_wire_connector(W,true).connect_to(b.get_wire_connector(W,true)))")
def count(p):
    n = {}
    for e in p.ents: n[e["name"]] = n.get(e["name"], 0)+1
    return n
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
