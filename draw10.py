"""draw10.py: arms and better parts from robot-fed benches; coal, stone and bricks for the robots."""
from draw9 import *
cs = W.layer("coalshelf")
for y, item, n in ((0, "coal", 1500), (3, "stone", 1500)):
    f = dict(filt(item)); f.update(below(item, n))
    cs.put("fast-inserter", 181, y, "W", **f); cs.put("passive-provider-chest", 182, y)
cs.cover(MP); cs.write()
bk2 = Layer(W, "brick1b"); bk2.put("inserter", 60, -7, "E", force=True, **below("stone-brick", 2500)); bk2.write()
ar = W.layer("arms")
A = [("stone-wall", 180, dict(stone_brick=20)), ("grenade", 90, dict(coal=40, iron_plate=20)), ("piercing-rounds-magazine", 100, dict(copper_plate=20, steel_plate=10, firearm_magazine=20)),
     ("military-science-pack", 400, dict(piercing_rounds_magazine=4, grenade=4, stone_wall=8)), ("laser-turret", 100, dict(steel_plate=40, battery=24, electronic_circuit=40)), ("repair-pack", 100, dict(electronic_circuit=8, iron_gear_wheel=8))]
a1 = W.layer("arms1")                    # the two that cannot wait for logistic-system: they take asking chests the mall no longer needs
for k, (r, n, a) in enumerate(A): bench(a1 if r in ("piercing-rounds-magazine", "repair-pack") else ar, 143 + 4 * k, 122, r, n, a, bar=9)
a1.cover(MP); a1.write(); ar.cover(MP); ar.write()
be = W.layer("better")
A = [("fast-underground-belt", 100, dict(iron_gear_wheel=80, underground_belt=4)), ("fast-splitter", 60, dict(iron_gear_wheel=20, electronic_circuit=20, splitter=2)),
     ("assembling-machine-3", 60, dict(assembling_machine_2=4, speed_module=8)), ("roboport", 10, dict(steel_plate=90, iron_gear_wheel=90, advanced_circuit=90)), ("productivity-module", 80, dict(advanced_circuit=10, electronic_circuit=10))]
for k, (r, n, a) in enumerate(A): bench(be, 143 + 4 * k, 131, r, n, a, bar=9)
be.cover(MP); be.write()
bp = W.layer("buspoles")                 # the bus's rows are kept free of poles, so busshelf's hands got none
def near(l, x, y, kind=MP):
    c = min((c for c in ((a, b) for a in range(x - 2, x + 3) for b in range(y - 1, y + 2)) if W.free(c)), key=lambda c: math.dist(c, (x, y))); l.put(kind, *c); return c
for c in ((121, 27), (127, 31), (123, 36)): near(bp, *c)
bp.write()
fs = W.layer("ironshare")                # the bus's eastern plates stood full while home starved: one splitter over both rows shares them
for c in ((185, -27), (185, -26)): del W.occ[c]
fs.put("splitter", 185, -27, "W"); fs.write()
mg = W.layer("mags")                    # rounds made by the front, off the plates that go home
for x in (182, 186, 190):
    mg.put("fast-inserter", x, -28, "S"); mg.put("assembling-machine-2", x, -30, recipe="firearm-magazine"); mg.put("fast-inserter", x, -32, "S", **below("firearm-magazine", 1000)); mg.put("passive-provider-chest", x, -33)
mg.cover(MP); mg.write()
