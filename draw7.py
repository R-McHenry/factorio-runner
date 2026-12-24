"""draw7.py: what robots feed, once logistic-system is known: benches, concrete, the silo and its asking chests."""
from draw6 import *
AM2 = "assembling-machine-2"
def shelf(l, bx, by, d="E", up=True):
    """a provider chest at a belt's end: one more belt, a hand over it, the chest above (or below)"""
    s = -1 if up else 1
    l.put("transport-belt", bx, by, d); l.put("fast-inserter", bx, by + s, "S" if up else "N"); l.put("passive-provider-chest", bx, by + 2 * s, bar=20)
def bench(l, x, y, recipe, limit, asks, m=AM2, chest="passive-provider-chest", out=None, bar=None):
    """a machine at x,y with its asking chest and its product's chest under it"""
    l.put(m, x, y, recipe=recipe)
    l.put("fast-inserter", x - 1, y + 2, "S"); l.put("requester-chest", x - 1, y + 3, **want(**asks))
    l.put("fast-inserter", x + 1, y + 2, "N", **below(out or recipe, limit)); l.put(chest, x + 1, y + 3, **({"bar": bar} if bar else {}))
# ---- product chests at the yellow block's east side, and a port in its middle
sh = W.layer("shelves")
for y in (50, 58, 78, 120): shelf(sh, 263, y)
sh.put("roboport", 216, 88)
sh.put("long-handed-inserter", 212, 78, "W"); sh.put("passive-provider-chest", 214, 78, bar=10)
sh.put("inserter", 233, 79, "N"); sh.put("passive-provider-chest", 233, 80, bar=6)
sh.put("inserter", -19, 63, "W"); sh.put("passive-provider-chest", -18, 63, bar=5)      # ore for concrete
sh.cover(MP); sh.write()
# ---- benches north of the chest makers
bn = W.layer("benches")
B = [("construction-robot", 60, dict(flying_robot_frame=2, electronic_circuit=4)), ("logistic-robot", 60, dict(flying_robot_frame=2, advanced_circuit=4)),
     ("accumulator", 120, dict(iron_plate=8, battery=20)), ("solar-panel", 120, dict(copper_plate=20, steel_plate=20, electronic_circuit=60)),
     ("big-electric-pole", 40, dict(iron_stick=16, steel_plate=10, copper_cable=20)), ("substation", 40, dict(steel_plate=20, advanced_circuit=10, copper_cable=12)),
     ("iron-stick", 200, dict(iron_plate=10)), ("copper-cable", 400, dict(copper_plate=20)),
     ("fast-transport-belt", 400, dict(iron_gear_wheel=20, transport_belt=8)), ("iron-gear-wheel", 400, dict(iron_plate=40)), ("speed-module", 40, dict(advanced_circuit=10, electronic_circuit=10))]
for k, (r, n, a) in enumerate(B): bench(bn, 131 + 4 * k if k < 9 else 178 + 4 * (k - 9), -7, r, n, a, bar=5)
bn.cover(MP); bn.write()
# ---- concrete by the water column
cc = W.layer("concrete")
for x in range(160, 168): cc.put("pipe", x, 111)
bench(cc, 160, 113, "concrete", 1000, dict(stone_brick=20, iron_ore=4), bar=12); cc.cover(MP); cc.write()
# ---- the silo: made on a bench beside it, fed by asking chests
si = W.layer("silobench")
bench(si, 282, 38, "rocket-silo", 1, dict(steel_plate=1000, concrete=1000, processing_unit=200, electric_engine_unit=200, pipe=100), bar=2)
bench(si, 288, 38, "satellite", 1, dict(processing_unit=100, low_density_structure=100, rocket_fuel=50, solar_panel=100, accumulator=100, radar=5), bar=2)
si.cover(MP); si.write()
sl = W.layer("silo"); SX, SY = 284, 60
sl.put("rocket-silo", SX, SY, recipe="rocket-part", launch_to_orbit_automatically=True)
for dx in (-3, 0, 3):
    sl.put("fast-inserter", SX + dx, SY - 5, "N"); sl.put("requester-chest", SX + dx, SY - 6, **want(processing_unit=60, low_density_structure=60, rocket_fuel=60))
sl.cover(MP); sl.write()
# ---- gun turrets on the north side, where the nests are; robots carry the rounds
gd = W.layer("guard"); GUNS = []
for x, y in ((-20, -40), (8, -52), (30, -52), (58, -46), (110, -33), (150, -33), (190, -30), (205, -72), (228, -72), (252, -72), (275, -76), (300, -76), (318, -60), (-66, 30), (-50, 5)):
    for dx in (0, 4):
        X, Y = x + dx, y
        while any(c in W.occ or c in HARD for c in foot("gun-turret", X, Y)): Y -= 1
        gd.put("gun-turret", X, Y); GUNS.append((X, Y))
gd.write()
open(H + "/plans/guard.inc", "w").write("".join(f"  carry firearm-magazine 20 in @{x},{y} --name gun-turret\n" for x, y in GUNS))
