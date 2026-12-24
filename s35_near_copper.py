"""Stage 35: a second copper mine on the 3 M field at (540,-142), its ore by belt round the cliffs to a north stub at c 415."""
from s34_copper_fort import *
CU2 = dict(c=415, side="n", end=-14, name="Cu mine 2")
def cu2_stub():
    p = Plan("stub cu2"); r = stub(p, 415, "n", "Cu mine 2", n=26); assert r["end"] == -14; load(p, CU2, False, hand="fast-inserter", hand2="fast-inserter", chest="iron-chest"); return p
def cu2_belts(kind="transport-belt"):
    p = Plan("belts cu2"); p.belt([(544, -160), (544, -118), (529, -118), (529, -92), (434, -92), (434, -13), (419, -13), (419, 7)], kind); return p
def cu2_mine(xb, ys=range(-159, -130, 3), join=False):
    """drills on both sides of a belt that runs south at column xb"""
    p = Plan(f"mine cu2 {xb}")
    for y in ys: p.add(DR, xb-3, y, E); p.add(DR, xb+1, y, W)
    if join: p.belt([(xb, min(ys)-1), (xb, -119)])
    for y in list(ys)[::2]: p.add("medium-electric-pole", xb-4, y+1); p.add("medium-electric-pole", xb+4, y+1)
    return p
def cu2_power():
    p = Plan("power cu2"); big(p, [(524, -90), (524, -114), (533, -128)]); p.add("big-electric-pole", 424, 2); return p
def cu2_guard():
    a = post([(553, -165), (532, -166), (560, -150), (526, -150), (560, -132), (512, -96)], 15, "guns cu2", ammo="piercing-rounds-magazine"); b = laser_posts([(552, -160), (552, -145), (552, -132), (531, -163), (529, -145)], "lasers cu2"); b.place(); return count(a), count(b)
def engine_shop():
    """lubricant from the new heavy oil, and two machines for electric engines fed by robots"""
    p = Plan("engine shop"); q = lambda *t: [p.add("pipe", x, y) for x, y in t]
    q(*[(125, y) for y in range(-19, -13)], (126, -19), (127, -19)); p.add("chemical-plant", 127, -18, N, recipe="lubricant")
    q((127, -15), (128, -15), *[(x, -14) for x in range(128, 135)])
    for x in (127, 133): p.asm(x, -13, "electric-engine-unit", kind="assembling-machine-2")
    p.chest(131, -12, "requester-chest", req={"engine-unit": 20, "electronic-circuit": 40}); p.chest(131, -11, "passive-provider-chest")
    p.ins(130, -12, W, "fast-inserter"); p.ins(132, -12, E, "fast-inserter"); p.ins(130, -11, E, "inserter", **K("electric-engine-unit", 100)); p.ins(132, -11, W, "inserter", **K("electric-engine-unit", 100))
    poles(p, [(131, -13), (126, -12)]); return p
def high_pod(cx, cy):
    """three machines for yellow science and one for purple round one requester chest"""
    p = fast_pod(cx, cy, {"N": ("utility-science-pack", 300), "E": ("utility-science-pack", 300), "S": ("utility-science-pack", 300), "W": ("production-science-pack", 300)},
                 {"processing-unit": 12, "low-density-structure": 18, "flying-robot-frame": 6, "rail": 90, "electric-furnace": 3, "productivity-module": 3}); p.name = f"high science {cx},{cy}"; return p
PL_ = [(407, -139), (409, -146), (409, -152), (409, -157), (397, -137), (386, -137), (374, -140), (371, -149), (411, -164), (411, -170)]
def plant_south():
    """lasers round the plant's own coal mine and belt, cut at minute ~2340"""
    ok = [q for q in PL_ if not standing(laser_posts([q], "t"))]; p = laser_posts(ok, "plant south"); p.place(); return ok
