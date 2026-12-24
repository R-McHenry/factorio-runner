"""site.py: every layout of the Vulcanus run, in the order it is built. `python challenge/site.py` writes out/*.fkp."""
from b import *
site = Site()
# -- what the kit put down
k = site.layer("kit")
k.add("roboport", -12, -24)
for x in (-12, -8, -4):
    for y in (-17, -13): k.add("solar-panel", x, y)
for x, y in ((1, -17), (1, -13)): k.add("accumulator", x, y)
for x, y in ((-12, -21), (-10, -18), (-6, -18), (-10, -14), (-6, -14), (1, -19), (1, -15)): k.pole(x, y)
for x in (-18, -17, -16):
    for y in (-24, -23): k.add("storage-chest", x, y)
site.poles += k.newp

# -- 1: sun, the second port, furnaces, the first bench
a = site.layer("s1")
for i in range(7):
    for x in (6, 10): a.add("solar-panel", x, -27 + 3 * i)
for y in (-26, -20, -14, -9): a.pole(8, y)
a.add("roboport", -12, 17)
a.pole(-10, -8)
a.write()
a = site.layer("fq1")
a.furnaces(-22, -2, {q: ("iron-ore", "iron-plate", 1500) for q in "NESW"}, {"iron-ore": 60, "coal": 20}, ("iron-plate", "iron-plate"))
a.furnaces(-12, -2, {"N": ("iron-ore", "iron-plate", 1500), "W": ("iron-ore", "iron-plate", 1500), "E": ("copper-ore", "copper-plate", 800), "S": ("copper-ore", "copper-plate", 800)},
           {"iron-ore": 40, "copper-ore": 40, "coal": 20}, ("iron-plate", "copper-plate"))
a.write()
a = site.layer("qa")
a.pole(-9, 14)
a.quad(-12, 8, {"N": ("iron-gear-wheel", 150), "E": ("copper-cable", 200), "S": ("stone-furnace", 14)},
       {"iron-plate": 60, "copper-plate": 40, "copper-cable": 60, "iron-gear-wheel": 20, "electronic-circuit": 10, "stone": 40, "transport-belt": 8})
a.write()
aw = site.layer("s1w")
aw.add("assembling-machine-1", -15, 8, recipe="transport-belt")
aw.add("inserter", -13, 8, "E"); aw.add("inserter", -15, 6, "S", **below("transport-belt", 300))
aw.write()
# -- 2: labs
l = site.layer("labs")
X, Y = -30, 27
l.add("requester-chest", X, Y, **requests({"automation-science-pack": 20, "logistic-science-pack": 20}))
for (dx, dy), hd, bk in (((0, -1), "S", 0), ((1, 0), "W", 0), ((0, 1), "N", 0), ((-1, 0), "E", 0)):
    l.add("inserter", X + dx, Y + dy, hd); l.add("lab", X + 3 * dx, Y + 3 * dy)
    l.add("inserter", X + 5 * dx, Y + 5 * dy, hd); l.add("lab", X + 7 * dx, Y + 7 * dy)
for x, y in ((-2, -2), (2, 2), (2, -5), (5, 2), (-2, 5), (-5, -2)): l.pole(X + x, Y + y)
l.pole(-22, 20); l.pole(-16, 18)
l.write()
# -- 3: the benches
q = site.layer("qb")
q.quad(-22, 8, {"N": ("assembling-machine-1", 12), "E": ("inserter", 80), "S": ("lab", 8), "W": ("long-handed-inserter", 30)},
       {"iron-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 40, "transport-belt": 8, "inserter": 4})
q.write()
q = site.layer("qred")
q.quad(-2, 8, {z: ("automation-science-pack", 200) for z in "NESW"}, {"copper-plate": 20, "iron-gear-wheel": 20})
q.write()
q = site.layer("fq3")
q.furnaces(-2, -2, {"N": ("copper-ore", "copper-plate", 800), "W": ("copper-ore", "copper-plate", 800), "E": ("stone", "stone-brick", 200), "S": ("iron-plate", "steel-plate", 300)},
           {"iron-plate": 20, "copper-ore": 40, "stone": 20, "coal": 20}, ("copper-plate", "steel-plate"))
q.write()
q = site.layer("qgreen")
q.quad(-32, 8, {z: ("logistic-science-pack", 200) for z in "NESW"}, {"transport-belt": 20, "inserter": 20})
q.write()
q = site.layer("qd")
q.quad(-2, 18, {"N": ("pipe", 100), "E": ("medium-electric-pole", 60), "S": ("electric-mining-drill", 10), "W": ("copper-cable", 200)},
       {"iron-plate": 60, "copper-plate": 40, "steel-plate": 20, "iron-gear-wheel": 20, "electronic-circuit": 20, "copper-cable": 20, "iron-stick": 20})
q.write()
