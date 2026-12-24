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
a.quad(-12, 8, {"N": ("iron-gear-wheel", 50), "E": ("copper-cable", 200), "S": ("stone-furnace", 14)},
       {"iron-plate": 60, "copper-plate": 40, "copper-cable": 60, "iron-gear-wheel": 20, "electronic-circuit": 10, "stone": 40, "transport-belt": 8})
a.write()
aw = site.layer("s1w")
aw.add("assembling-machine-1", -15, 8, recipe="transport-belt")
aw.add("inserter", -13, 8, "E"); aw.add("inserter", -15, 6, "S", **below("transport-belt", 80))
aw.write()
# -- 2: labs
l = site.layer("labs")
X, Y = -30, 27
l.add("requester-chest", X, Y, **requests({"automation-science-pack": 20, "logistic-science-pack": 20}))
for (dx, dy), hd, bk in (((0, -1), "S", 0), ((1, 0), "W", 0), ((0, 1), "N", 0), ((-1, 0), "E", 0)):
    l.add("inserter", X + dx, Y + dy, hd); l.add("lab", X + 3 * dx, Y + 3 * dy)
for x, y in ((-2, -2), (2, 2)): l.pole(X + x, Y + y)
l.pole(-22, 24); l.pole(-16, 19)
l.write()
l = site.layer("labs2")
for (dx, dy), hd in (((0, -1), "S"), ((1, 0), "W"), ((0, 1), "N"), ((-1, 0), "E")):
    l.add("inserter", X + 5 * dx, Y + 5 * dy, hd); l.add("lab", X + 7 * dx, Y + 7 * dy)
for x, y in ((2, -5), (5, 2), (-2, 5), (-5, -2)): l.pole(X + x, Y + y)
l.write()
# -- 3: the benches
q = site.layer("qb")
q.quad(-22, 8, {"N": ("assembling-machine-1", 4), "E": ("inserter", 40), "S": ("lab", 3), "W": ("electric-mining-drill", 6)},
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
q.quad(-2, 18, {"N": ("pipe", 100), "E": ("chemical-plant", 4), "S": ("assembling-machine-2", 4), "W": ("pumpjack", 3)},
       {"iron-plate": 60, "copper-plate": 40, "steel-plate": 20, "iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 20, "assembling-machine-1": 2})
q.write()
# -- the first bench's hand, laid again after each change of recipe (a hand keeps what the last recipe left in it)
open(os.path.join(OUT, "hand.fkp"), "w").write("fkp 3 hand\ne hand inserter -12,9\n")
# -- 4: coal, two electric drills into a chest, and the port that reaches them
c = site.layer("c1")
c.add("roboport", -12, 62)
for x, y in ((-9, 23), (-9, 32), (-9, 41), (-9, 50), (-9, 59), (-16, 64), (-24, 62)): c.pole(x, y)
c.add("storage-chest", -27, 62, **requests({"coal": 1}))
c.add("electric-mining-drill", -27, 60, "S"); c.add("electric-mining-drill", -27, 64, "N")
c.write()

# -- 5: ports that hop from one field of rocks to the next, and come home again
def hop(name, port, poles):
    h = site.layer(name); h.add("roboport", *port)
    for x, y in poles: h.pole(x, y)
    h.write(); return h
WEST = [(-33, -8), (-41, -12), (-49, -16), (-57, -20), (-62, -21)]
hop("w1", (-62, -24), WEST)
hop("w2a", (-112, -24), [(-71, -21), (-80, -21), (-89, -21), (-98, -21), (-107, -21), (-112, -21)])
site.free(-114, -26, -111, -23)
hop("w2c", (-112, 26), [(-112, -12), (-112, -3), (-112, 6), (-112, 15), (-112, 23)])
site.free(-120, -76, -58, 40); site.free(-60, -22, -40, -10); site.free(-33, -8, -33, -8)
# east: the port the acid field keeps, and one that hops
hop("p3", (38, -28), [(16, -21), (24, -23), (32, -25), (36, -25)])
hop("e1", (88, -28), [(45, -25), (54, -25), (63, -25), (71, -28), (79, -26), (85, -25)])
site.free(86, -30, 89, -27)
hop("e2", (88, -78), [(45, -31), (50, -38), (54, -46), (58, -54), (64, -60), (71, -65), (77, -71), (84, -75)])
site.free(43, -32, 90, -31); site.free(43, -80, 90, -33)
hop("e3", (38, -78), [(42, -30), (45, -38), (43, -46), (40, -54), (37, -62), (38, -70), (41, -78)])
site.free(34, -80, 46, -30)
hop("e4", (88, 22), [(87, -19), (87, -10), (87, -1), (87, 8), (87, 17)])
site.free(80, -20, 95, 30)

# -- 6: acid power. Two pumpjacks, acid west along y -42, a chemical plant that makes steam, ten turbines on one header;
#       beside it carbon and tungsten carbide, all three fed from one requester
v = site.layer("acid")
v.add("pumpjack", 85, -40, "W"); v.add("pumpjack", 88, -38, "N")
v.line("pipe", 83, -41, 83, -41); v.line("pipe", 89, -40, 89, -41)
v.line("pipe", 89, -42, 68, -42); v.line("pipe", 68, -43, 68, -58)
v.line("pipe", 63, -48, 67, -48)                       # acid to the steam plant
v.add("requester-chest", 62, -52, **requests({"calcite": 30, "coal": 20, "tungsten-ore": 20}))
v.add("inserter", 62, -51, "N"); v.add("chemical-plant", 61, -49, "E", recipe="acid-neutralisation")
v.line("pipe", 45, -50, 59, -50)                       # the steam header
for x in (45, 48, 51, 54, 57): v.add("steam-turbine", x, -53); v.add("steam-turbine", x, -47)
for x, y in ((42, -30), (45, -37), (43, -43), (50, -43), (56, -43), (64, -46), (60, -52), (66, -51), (43, -57), (50, -57), (57, -57), (64, -50),
             (70, -40), (77, -40), (83, -37), (87, -42 + 1)): v.pole(x, y) if (x, y) != (87, -41) else None
v.write()
u = site.layer("carb")
u.add("inserter", 62, -53, "S"); u.add("chemical-plant", 61, -55, "N", recipe="carbon")
u.line("pipe", 60, -57, 60, -58); u.line("pipe", 61, -58, 67, -58)
u.add("inserter", 63, -52, "W"); u.add("assembling-machine-2", 65, -53, "E", recipe="tungsten-carbide")
u.add("pipe", 67, -53)
u.add("inserter", 63, -54, "W")
u.add("inserter", 65, -55, "S", **below("tungsten-carbide", 800)); u.add("storage-chest", 65, -56, **requests({"tungsten-carbide": 1}))
u.pole(63, -56)
u.write()

# -- 7: the first four foundries: lava down from the pool, one melter and one caster for each metal
z = site.layer("fnd1")
z.add("offshore-pump", -33, -76, "N"); z.pipe(-33, -75, -33, -50); z.line("pipe", -33, -49, -15, -49)
z.add("requester-chest", -20, -46, **requests({"calcite": 40}))
z.add("inserter", -21, -46, "E"); z.add("inserter", -19, -46, "W")
z.add("foundry", -24, -46, "S", recipe="molten-iron-from-lava"); z.add("foundry", -16, -46, "S", recipe="molten-copper-from-lava")
z.line("pipe", -25, -43, -23, -43); z.line("pipe", -17, -43, -15, -43)
z.add("foundry", -24, -40, "S", recipe="casting-iron"); z.add("foundry", -16, -40, "S", recipe="casting-copper")
z.add("fast-inserter", -22, -37, "N"); z.add("storage-chest", -22, -36, **requests({"iron-plate": 1}))
z.add("fast-inserter", -18, -37, "N"); z.add("storage-chest", -18, -36, **requests({"copper-plate": 1}))
# the stone nobody wants goes back into the lava; a thousand of it is kept
z.add("fast-inserter", -27, -46, "E"); z.add("fast-inserter", -13, -46, "W")
z.belt([(-28, -45), (-28, -46)]); z.add("underground-belt", -28, -47, "N", ug="in"); z.add("underground-belt", -28, -51, "N", ug="out")
z.belt([(-12, -45), (-12, -52), (-27, -52)]); z.belt([(-28, -52), (-28, -70), (-26, -70)])
for x in (-28, -27, -26): z.add("fast-inserter", x, -71, "S")
z.add("inserter", -29, -46, "E", **below("stone", 1000)); z.add("storage-chest", -30, -46, **requests({"stone": 1}))
for x, y in ((-12, -29), (-17, -35), (-24, -35), (-20, -43), (-29, -43), (-11, -43), (-29, -52), (-29, -61), (-29, -69)): z.pole(x, y)
z.write()
# -- 8: calcite, at the end of two ports from the acid field
m = site.layer("calc")
m.add("roboport", 88, 10); m.add("roboport", 138, 60)
for x, y in ((85, -29), (87, -21), (87, -12), (87, -3), (87, 5), (91, 12), (97, 18), (103, 24), (109, 30), (115, 36), (119, 44), (119, 52), (125, 58), (131, 60), (138, 56), (141, 64), (147, 70), (149, 78)): m.pole(x, y)
m.add("electric-mining-drill", 151, 77, "S"); m.add("electric-mining-drill", 151, 81, "N"); m.add("storage-chest", 151, 79, **requests({"calcite": 1}))
m.write()

OILTECH = ["fluid-handling", "logistics", "automation-2", "fast-inserter", "plastics", "sulfur-processing", "advanced-oil-processing", "lubricant", "calcite-processing", "oil-processing", "logistic-science-pack", "steel-processing", "engine", "advanced-circuit"]
oil = district(site, "oil", (0, 44, 40, 78), OILTECH)
