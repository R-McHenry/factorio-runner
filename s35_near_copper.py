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
