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
aw.add("inserter", -13, 8, "E"); aw.add("inserter", -15, 6, "S", **below("transport-belt", 20))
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
q.quad(-22, 8, {"N": ("assembling-machine-1", 1), "E": ("inserter", 12), "W": ("electric-mining-drill", 1)},
       {"iron-plate": 30, "iron-gear-wheel": 15, "electronic-circuit": 10})
q.write()
q = site.layer("qred")
q.quad(-2, 8, {z: ("automation-science-pack", 25) for z in "NESW"}, {"copper-plate": 20, "iron-gear-wheel": 20})
q.write()
q = site.layer("fq3")
q.furnaces(-2, -2, {"N": ("copper-ore", "copper-plate", 800), "W": ("copper-ore", "copper-plate", 800), "E": ("stone", "stone-brick", 200), "S": ("iron-plate", "steel-plate", 30)},
           {"iron-plate": 20, "copper-ore": 40, "stone": 20, "coal": 20}, ("copper-plate", "steel-plate"))
q.write()
q = site.layer("qgreen")
q.quad(-32, 8, {z: ("logistic-science-pack", 25) for z in "NESW"}, {"transport-belt": 20, "inserter": 20})
q.write()
q = site.layer("qd")
q.quad(-2, 18, {"N": ("pipe", 100), "E": ("chemical-plant", 2), "S": ("assembling-machine-2", 1), "W": ("pumpjack", 2)},
       {"iron-plate": 20, "copper-plate": 10, "steel-plate": 10, "iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 20, "assembling-machine-1": 2})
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
hop("e2", (88, -78), [(42, -30), (50, -34), (54, -42), (58, -50), (64, -56), (70, -62), (76, -68), (82, -73), (84, -75)])
site.free(40, -80, 90, -29)
hop("e3", (38, -78), [(42, -30), (45, -38), (43, -46), (40, -54), (37, -62), (38, -70), (41, -78)])
site.free(34, -80, 46, -31)

# -- 6: acid power. Two pumpjacks, acid west along y -42, a chemical plant that makes steam, ten turbines on one header;
#       beside it carbon and tungsten carbide, all three fed from one requester
v = site.layer("acid")
v.add("pumpjack", 85, -40, "W"); v.add("pumpjack", 88, -38, "N")
v.line("pipe", 83, -41, 83, -41); v.line("pipe", 89, -40, 89, -41)
v.line("pipe", 89, -42, 68, -42); v.line("pipe", 68, -43, 68, -58)
v.line("pipe", 63, -48, 67, -48)                       # acid to the steam plant
v.add("requester-chest", 62, -52, **requests({"calcite": 300, "coal": 20}))
v.add("fast-inserter", 62, -51, "N"); v.add("chemical-plant", 61, -49, "E", recipe="acid-neutralisation")
v.line("pipe", 45, -50, 59, -50)                       # the steam header
for x in (45, 48, 51, 54, 57): v.add("steam-turbine", x, -53); v.add("steam-turbine", x, -47)
for x, y in ((45, -37), (43, -43), (50, -43), (56, -43), (64, -46), (60, -52), (66, -51), (43, -57), (50, -57), (57, -57), (64, -50),
             (70, -40), (77, -40), (83, -37), (85, -37), (87, -42 + 1)): v.pole(x, y) if (x, y) != (87, -41) else None
v.write()
u = site.layer("carb")
u.add("fast-inserter", 62, -53, "S"); u.add("chemical-plant", 61, -55, "N", recipe="carbon")
u.line("pipe", 60, -57, 60, -58); u.line("pipe", 61, -58, 67, -58)
u.add("fast-inserter", 63, -52, "W"); u.add("assembling-machine-2", 65, -53, "E", recipe="tungsten-carbide")
u.add("pipe", 67, -53)
u.add("fast-inserter", 63, -54, "W")
u.add("fast-inserter", 65, -55, "S", **below("tungsten-carbide", 800)); u.add("storage-chest", 65, -56, **requests({"tungsten-carbide": 1}))
u.pole(63, -56)
u.write()

# the carbide chest above stands outside the port's logistic square: a second hand and a buried belt bring carbide to one inside it
u = site.layer("carb2")
u.add("fast-inserter", 65, -51, "N"); u.add("transport-belt", 65, -50, "S"); u.add("transport-belt", 65, -49, "W")
u.add("underground-belt", 64, -49, "W", ug="in"); u.add("underground-belt", 59, -49, "W", ug="out")
u.add("fast-inserter", 59, -48, "N", **below("tungsten-carbide", 400)); u.add("storage-chest", 59, -47, **requests({"tungsten-carbide": 1})); u.pole(59, -45)
u.write()

# -- 7: the first four foundries: lava down from the pool, one melter and one caster for each metal
z = site.layer("fnd1")
z.add("offshore-pump", -33, -76, "N"); z.pipe(-33, -75, -33, -50, ug=False); z.line("pipe", -33, -49, -15, -49)
z.add("requester-chest", -20, -46, **requests({"calcite": 40}))
z.add("fast-inserter", -21, -46, "E"); z.add("fast-inserter", -19, -46, "W")
z.add("foundry", -24, -46, "S", recipe="molten-iron-from-lava"); z.add("foundry", -16, -46, "S", recipe="molten-copper-from-lava")
z.line("pipe", -25, -43, -23, -43); z.line("pipe", -17, -43, -15, -43)
z.add("foundry", -24, -40, "S", recipe="casting-iron"); z.add("foundry", -16, -40, "S", recipe="casting-copper")
z.add("fast-inserter", -21, -39, "W", **below("iron-plate", 1500)); z.add("storage-chest", -20, -39, **requests({"iron-plate": 1}))
z.add("fast-inserter", -19, -39, "E", **below("copper-plate", 1200))
# the stone nobody wants goes back into the lava; a thousand of it is kept
z.add("fast-inserter", -27, -46, "E"); z.add("fast-inserter", -13, -46, "W")
z.belt([(-28, -45), (-28, -46)]); z.add("underground-belt", -28, -47, "N", ug="in"); z.add("underground-belt", -28, -51, "N", ug="out")
z.belt([(-12, -45), (-12, -52), (-27, -52)]); z.belt([(-28, -52), (-28, -70), (-26, -70)])
for x in (-28, -27, -26): z.add("fast-inserter", x, -71, "S")
for x, y in ((-12, -29), (-16, -34), (-20, -37), (-20, -44), (-28, -44), (-11, -44), (-29, -51), (-29, -60), (-29, -69)): z.pole(x, y)
z.write()
# -- 7b: with plates from lava the ore furnaces go; three of the last four make steel, and both packs come from one bench
site.free(-26, -6, -7, 2); site.free(-6, -6, 2, 2)
f = site.layer("fq3b")
f.furnaces(-2, -2, {"N": ("iron-plate", "steel-plate", 400), "W": ("stone", "stone-brick", 600)}, {"iron-plate": 60, "stone": 60, "coal": 20}, ("steel-plate",))
f.write()
site.free(-6, 4, 2, 12); site.free(-36, 4, -28, 12)
f = site.layer("qsci")
f.quad(-2, 8, {"N": ("automation-science-pack", 200), "E": ("automation-science-pack", 200), "S": ("logistic-science-pack", 200), "W": ("logistic-science-pack", 200)},
       {"copper-plate": 20, "iron-gear-wheel": 20, "transport-belt": 20, "inserter": 20}, asm="assembling-machine-2")
f.write()
f = site.layer("qe")
f.quad(-14, -2, {"N": ("pipe-to-ground", 100), "E": ("medium-electric-pole", 60), "S": ("oil-refinery", 2), "W": ("iron-stick", 60)},
       {"iron-plate": 60, "copper-cable": 20, "steel-plate": 40, "iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 40, "stone-brick": 20, "iron-stick": 20}, chest="storage-chest")
f.write()
# the first benches again, with the limits lava can pay for
def benches(name, asm, k):
    site.free(-16, 4, -8, 12); site.free(-26, 4, -18, 12); site.free(-6, 14, 2, 22)
    f = site.layer(name)
    f.quad(-12, 8, {"N": ("iron-gear-wheel", 200), "E": ("copper-cable", 300), "S": ("electronic-circuit", 300), "W": ("transport-belt", 300 * k)},
           {"iron-plate": 100, "copper-plate": 80, "copper-cable": 100, "iron-gear-wheel": 30}, asm=asm)
    f.quad(-22, 8, {"N": ("assembling-machine-1", 6), "E": ("inserter", 60), "S": ("lab", 12), "W": ("electric-mining-drill", 10)},
           {"iron-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 40, "transport-belt": 8, "inserter": 4}, asm=asm)
    f.quad(-2, 18, {"N": ("pipe", 150), "E": ("chemical-plant", 6), "S": ("assembling-machine-2", 8), "W": ("pumpjack", 1)},
           {"iron-plate": 60, "steel-plate": 40, "iron-gear-wheel": 40, "electronic-circuit": 40, "pipe": 30, "assembling-machine-1": 4}, asm=asm)
    f.write()
benches("mall2", "assembling-machine-1", 1)
# -- 8: calcite, at the end of two ports from the acid field
m = site.layer("calc")
m.add("roboport", 88, 10); m.add("roboport", 138, 60)
for x, y in ((45, -25), (54, -25), (63, -25), (71, -28), (79, -26), (85, -25), (87, -19), (87, -11), (87, -3), (87, 5), (91, 12), (97, 18), (103, 24), (109, 30), (115, 36), (119, 44), (119, 52), (125, 58), (131, 60), (138, 56), (141, 64), (147, 70), (149, 78)): m.pole(x, y)
m.add("electric-mining-drill", 151, 77, "S"); m.add("electric-mining-drill", 151, 81, "N"); m.add("storage-chest", 151, 79, **requests({"calcite": 1}))
m.write()

OILTECH = ["fluid-handling", "logistics", "automation-2", "fast-inserter", "plastics", "sulfur-processing", "advanced-oil-processing", "lubricant", "calcite-processing", "oil-processing", "logistic-science-pack", "steel-processing", "engine", "advanced-circuit"]
for c in ((3, 60), (4, 60), (2, 60), (3, 51), (4, 51), (2, 51)): site.cells[c] = "kept for the roads"
oil = district(site, "oil", (0, 44, 40, 78), OILTECH)
for c in [c for c, e in site.cells.items() if e == 'kept for the roads']: del site.cells[c]
j = Layer(site, "oilpw"); polechain(j, (-9, 59), (10, 58)); j.newp += oil.newp; j.rows += [f"e {q[0]} {q[3]} {q[1]},{q[2]}" for q in oil.newp]; j.write()
# -- 9: what the oil works eat: coal along y 80, calcite along y 90 and across the plain, acid down from the wells
c = site.layer("feed1")
drills(c, -33, 5, 80, 0); c.belt([(-34, 80), (-19, 80)]); p = way(site, (-18, 80), (1, 66), first=0); print("  coal", road(c, p, end="E"))
polechain(c, (-16, 64), (-20, 76))
c.write()
c = site.layer("acidmain")
GAP = [(x, y) for x in range(43, 84) for y in range(65, 101)]        # no port reaches here
p = way(site, (68, -41), (39, 75), first=1, keep=GAP + [(x, y) for x in range(36, 42) for y in range(58, 74)]); print("  acid", p); main(c, p); c.write()
c = site.layer("feed2")
drills(c, 151, 3, 90, 0); c.belt([(158, 90), (149, 90)]); p = way(site, (148, 90), (39, 66), first=2, keep=GAP + [(x, y) for x in range(39, 46) for y in range(71, 80)]); print("  calcite", road(c, p, end="W"), p)
polechain(c, (149, 78), (152, 86))
c.write()

# -- 10: the first blue packs, slowly, from one bench
b = site.layer("qblue")
b.quad(-32, 8, {"N": ("engine-unit", 40), "E": ("advanced-circuit", 200), "S": ("chemical-science-pack", 200), "W": ("chemical-science-pack", 200)},
       {"steel-plate": 10, "iron-gear-wheel": 10, "pipe": 20, "plastic-bar": 20, "copper-cable": 40, "electronic-circuit": 20, "engine-unit": 10, "advanced-circuit": 10, "sulfur": 10}, asm="assembling-machine-2")
b.write()
# -- 11: what wants lubricant or water: foundries, electric engines, both concretes
CX, CY = 8, 33
w = site.layer("wet")
A = "assembling-machine-2"
w.add("requester-chest", CX, CY, **requests({"steel-plate": 100, "electronic-circuit": 60, "tungsten-carbide": 100, "refined-concrete": 40, "engine-unit": 10, "iron-ore": 10, "stone-brick": 40, "iron-stick": 40, "concrete": 60}))
for (dx, dy), d, r in (((0, -3), "N", "foundry"), ((3, 0), "E", "electric-engine-unit"), ((0, 3), "S", "refined-concrete"), ((-3, 0), "W", "concrete")): w.add(A, CX + dx, CY + dy, d, recipe=r)
for x, y, d in ((0, -1, "S"), (1, 0, "W"), (0, 1, "N"), (-1, 0, "E")): w.add("inserter", CX + x, CY + y, d)
for x, y, d, it, n in ((-2, -3, "E", "foundry", 6), (3, 2, "N", "electric-engine-unit", 100), (2, 3, "W", "refined-concrete", 200), (-3, -2, "S", "concrete", 400)): w.add("inserter", CX + x, CY + y, d, **below(it, n))
w.add("storage-chest", CX + 3, CY + 3); w.add("passive-provider-chest", CX - 3, CY - 3)
w.pole(CX - 2, CY - 2); w.pole(CX + 2, CY + 2)
def tube(L, a, b, **k): p = way(site, a, b, fluid=True, **k); main(L, p); return p
tube(w, (CX + 5, CY), (15, 44)); tube(w, (CX, CY - 5), (CX + 5, CY - 1))
tube(w, (CX, CY + 5), (18, 44)); tube(w, (CX - 5, CY), (CX - 1, CY + 5))
polechain(w, (0, 20), (CX - 2, CY - 2))
w.write()
# -- 11b: a steel caster on the first iron melter
z = site.layer("fnd3")
z.line("pipe", -31, -43, -26, -43); z.add("foundry", -30, -40, "S", recipe="casting-steel")
z.add("fast-inserter", -30, -37, "N", **below("steel-plate", 2400)); z.add("active-provider-chest", -30, -36); z.pole(-27, -36)
z.write()
# -- 16: the benches once more, on second-tier machines, for belts, hands and poles by the hundred
def mall3():
    site.free(-16, 4, -8, 12); site.free(-26, 4, -18, 12); site.free(-6, 14, 2, 22); site.free(-18, -6, -10, 2)
    f = site.layer("mall3"); A = "assembling-machine-2"
    f.quad(-12, 8, {"N": ("iron-gear-wheel", 300), "E": ("copper-cable", 400), "S": ("electronic-circuit", 400), "W": ("transport-belt", 900)},
           {"iron-plate": 200, "copper-plate": 100, "copper-cable": 200, "iron-gear-wheel": 60}, asm=A, hand="fast-inserter")
    f.quad(-22, 8, {"N": ("assembling-machine-1", 6), "E": ("inserter", 100), "S": ("fast-inserter", 100), "W": ("long-handed-inserter", 40)},
           {"iron-plate": 100, "iron-gear-wheel": 50, "electronic-circuit": 60, "inserter": 20}, asm=A)
    f.quad(-2, 18, {"N": ("pipe", 200), "E": ("repair-pack", 150), "S": ("assembling-machine-2", 12), "W": ("roboport", 3)},
           {"iron-plate": 100, "steel-plate": 90, "iron-gear-wheel": 90, "electronic-circuit": 50, "advanced-circuit": 90, "pipe": 30, "assembling-machine-1": 6}, asm="assembling-machine-1", chest=("passive-provider-chest", "storage-chest"))
    f.quad(-14, -2, {"N": ("pipe-to-ground", 100), "E": ("medium-electric-pole", 80), "S": ("underground-belt", 60), "W": ("iron-stick", 200)},
           {"iron-plate": 100, "copper-cable": 40, "steel-plate": 40, "pipe": 60, "iron-stick": 40, "transport-belt": 20}, asm=A, chest="storage-chest")
    f.write()
mall3()

# -- 16b: two ports of our own making, northwest and southwest: nothing reached past x -66
h = site.layer("ports")
h.add("roboport", -62, -60); h.add("roboport", -62, 39)
polechain(h, (-29, -60), (-59, -60)); h.pole(-59, -60); polechain(h, (-24, 62), (-59, 40)); h.pole(-59, 40)
h.write()
# -- 12: the second metal works, west along the same lava pipe: calcite comes and stone goes on one belt, a lane each
g = site.layer("metal2")
A2 = [(-36, "molten-iron-from-lava"), (-58, "molten-copper-from-lava")]
g.line("pipe", -34, -49, -59, -49)
for x, r in A2:
    g.add("foundry", x, -46, "S", recipe=r)
    g.add("long-handed-inserter", x, -50, "N", **filters(["calcite"]))
    for y in (-45, -47): g.add("fast-inserter", x - 3, y, "E")
    g.belt([(x - 4, -44), (x - 4, -47)]); g.add("underground-belt", x - 4, -48, "N", ug="in"); g.add("underground-belt", x - 4, -50, "N", ug="out"); g.add("transport-belt", x - 4, -51, "N")
g.belt([(-73, -52), (-36, -52), (-36, -75), (-33 - 1, -75)])
for x in (-36, -35, -34): g.add("fast-inserter", x, -76, "S", **filters(["stone"]))
g.line("pipe", -49, -43, -35, -43); g.line("pipe", -65, -43, -57, -43)
for x, r in ((-36, "casting-iron"), (-42, "casting-steel"), (-48, "casting-iron"), (-58, "casting-copper"), (-64, "casting-copper")): g.add("foundry", x, -40, "S", recipe=r)
for x, y in ((-31, -46), (-31, -53), (-38, -53), (-38, -61), (-38, -69), (-37, -73), (-40 - 1, -45), (-49, -48), (-55, -51), (-62 - 1, -46), (-61, -42), (-53, -45), (-45, -45)): g.pole(x, y)
for x, y in ((-37, -37), (-36, -37), (-48, -37), (-47, -37), (-58, -37), (-59, -37), (-64, -37), (-63, -37)): g.add("fast-inserter", x, y, "N")
g.add("long-handed-inserter", -42, -37, "N")          # steel, straight onto the science block's belt
g.belt([(-42, -35), (-55, -35)]); g.add("transport-belt", -56, -35, "S") 
g.belt([(-49, -36), (-34, -36), (-34, -28), (-40, -28)]); g.belt([(-57, -36), (-78, -36), (-78, -20), (-77, -20)])
for x, y in ((-39, -37), (-45, -37), (-53, -37), (-61, -37)): g.pole(x, y)
g.write()
# -- 13: red, green and blue packs by belt
SCITECH = ["fluid-handling", "logistics", "automation-2", "fast-inserter", "chemical-science-pack", "engine", "advanced-circuit"]
import pickle; pickle.dump((site.cells, site.poles), open("/tmp/presci.pkl", "wb"))
sci = district(site, "sci", (-76, -34, -37, 16), SCITECH)
def near(a, b, stop=8.9):
    """a free cell within reach of both a and b"""
    c = [(math.dist((x, y), a) + math.dist((x, y), b), x, y) for x in range(min(a[0], b[0]) - 4, max(a[0], b[0]) + 5) for y in range(min(a[1], b[1]) - 4, max(a[1], b[1]) + 5)
         if (x, y) not in site.cells and (x, y) not in ground() and math.dist((x, y), a) <= stop and math.dist((x, y), b) <= stop]
    return min(c)[1:]
join(site, sci, "scipw", [near((-53, -37), (-60, -28)), near((-58, 7), (-58, 17))])
# -- 14: twelve labs along the two pack belts
l = site.layer("labrows")
l.belt([(-56, 15), (-56, 34)]); l.belt([(-57, 15), (-57, 34)])
for i in range(6):
    y = 17 + 3 * i
    l.add("lab", -60, y); l.add("lab", -53, y)
    l.add("inserter", -58, y - 1, "E"); l.add("long-handed-inserter", -58, y + 1, "E")
    l.add("inserter", -55, y - 1, "W"); l.add("long-handed-inserter", -55, y + 1, "W")
for y in (17, 20, 26, 32): l.pole(-58, y); l.pole(-55, y)
l.write()
# -- 14b: chips beside the oil works (acid), and rocket fuel, batteries and robots (acid, light oil)
A = "assembling-machine-2"
def hub(L, cx, cy, ask, m, hand="inserter"):
    """a quad whose machines may take a fluid at their outer side. m: {side: (machine, recipe, limit)}"""
    L.add("requester-chest", cx, cy, **requests(ask))
    P = {"N": (0, -3), "E": (3, 0), "S": (0, 3), "W": (-3, 0)}; I = {"N": (0, -1, "S"), "E": (1, 0, "W"), "S": (0, 1, "N"), "W": (-1, 0, "E")}
    O = {"N": (-2, -3, "E"), "E": (3, 2, "N"), "S": (2, 3, "W"), "W": (-3, -2, "S")}
    for k, (ent, r, lim) in m.items():
        L.add(ent, cx + P[k][0], cy + P[k][1], k, recipe=r); i = I[k]; L.add(hand, cx + i[0], cy + i[1], i[2]); i = O[k]
        L.add("inserter", cx + i[0], cy + i[1], i[2], **below(r if r != "solid-fuel-from-light-oil" else "solid-fuel", lim))
    L.add("passive-provider-chest", cx + 3, cy + 3); L.add("passive-provider-chest", cx - 3, cy - 3); L.pole(cx - 2, cy - 2); L.pole(cx + 2, cy + 2)
h = site.layer("qchip")
hub(h, 8, 83, {"electronic-circuit": 200, "advanced-circuit": 20, "plastic-bar": 40, "copper-cable": 80, "carbon": 40, "tungsten-ore": 80},
    {"N": (A, "processing-unit", 500), "W": (A, "processing-unit", 500), "E": (A, "advanced-circuit", 200), "S": (A, "advanced-circuit", 200)}, hand="fast-inserter")
h.pipe(8, 78, 8, 78); p = way(site, (3, 83), (7, 78), fluid=True); main(h, p)
polechain(h, (-20, 84), (6, 81)); h.write()
h = site.layer("qfuel")
hub(h, -5, 46, {"solid-fuel": 40, "iron-plate": 20, "copper-plate": 20, "steel-plate": 10, "battery": 20, "electronic-circuit": 20, "electric-engine-unit": 10, "flying-robot-frame": 5},
    {"N": ("chemical-plant", "battery", 100), "E": ("chemical-plant", "solid-fuel-from-light-oil", 200), "S": (A, "rocket-fuel", 400), "W": (A, "flying-robot-frame", 40)})
h.add("pipe-to-ground", 0, 46, "E"); h.add("pipe-to-ground", -10, 46, "W"); tube(h, (-11, 46), (-6, 41))
h.line("pipe", 0, 47, 0, 49); tube(h, (-1, 50), (-5, 51)); h.add("pipe", 0, 50)
polechain(h, (-9, 41), (-7, 44)); h.write()
# -- 14c: the silo, its chest, and a foundry beside it that casts low density structures out of both metals
h = site.layer("silo")
h.add("rocket-silo", 0, -55, use_transitional_requests="true")
h.add("requester-chest", 0, -49, **requests({"processing-unit": 20, "rocket-fuel": 20, "plastic-bar": 60, "low-density-structure": 20}))
h.add("fast-inserter", 0, -50, "S", **filters(["processing-unit", "rocket-fuel", "low-density-structure"])); h.add("inserter", -1, -49, "E", **filters(["plastic-bar"])); h.add("fast-inserter", -3, -50, "S", **filters(["low-density-structure"]))
h.add("foundry", -4, -47, "N", recipe="casting-low-density-structure")
h.add("inserter", -7, -48, "E", **below("low-density-structure", 400)); h.add("passive-provider-chest", -8, -48)
h.pipe(-22, -43, -12, -43); h.pipe(-11, -43, -6, -43); h.line("pipe", -5, -43, -5, -44)
h.line("pipe", -14, -43, -13, -43); h.line("pipe", -13, -42, -13, -41); h.pipe(-12, -41, -4, -41); h.line("pipe", -3, -41, -3, -44)
h.pole(-7, -46); h.pole(-1, -50); h.write()
# -- 15: calcite for the second metal works; plastic and sulfur for the science block
r = site.layer("roads")
KEEP = [(x, y) for x in range(-38, -12) for y in range(3, 35)] + [(x, y) for x in range(2, 16) for y in range(77, 90)]
r.add("inserter", 4, 51, "E"); print("  sulfur", road(r, way(site, (3, 51), (-76, 15), keep=KEEP + GAP), end="N"))
r.pole(3, 53); r.add("inserter", 4, 60, "E"); print("  plastic", road(r, way(site, (3, 60), (-74, 15), keep=KEEP + GAP), end="N"))
r.write()
site.free(46, 62, 46, 62)
r = site.layer("road2")
r.add("splitter", 46, 62, "W")     # it stands on 62 and 63
p = way(site, (45, 63), (-72, -53), first=2, keep=KEEP + GAP + [(8, 63)]); print("  calcite to metal2", road(r, p[:-1] + [(-72, -54)]), p); r.add("transport-belt", -72, -53, "S")
r.write()
# -- 14d: circuits by the thousand: one foundry casts plates, one casts cable straight into three machines
def circuits(DX=4, DY=-12):
    h = site.layer("circ"); V = lambda *c: [(x + DX, y + DY) for x, y in c]
    def add(e, x, y, d="N", **k): h.add(e, x + DX, y + DY, d, **k)
    add("foundry", 4, -46, "S", recipe="casting-iron"); h.line("pipe", 3 + DX, -49 + DY, 5 + DX, -49 + DY)
    add("fast-inserter", 7, -46, "W"); add("fast-inserter", 7, -45, "W")
    h.belt(V((8, -47), (8, -36), (24, -36), (24, -45)))
    add("foundry", 16, -44, "S", recipe="casting-copper-cable"); h.line("pipe", 15 + DX, -47 + DY, 17 + DX, -47 + DY)
    A = "assembling-machine-2"
    for x, y in ((11, -44), (21, -44), (16, -39)): add(A, x, y, recipe="electronic-circuit")
    for x, y, d in ((13, -45, "E"), (13, -43, "E"), (19, -45, "W"), (19, -43, "W"), (15, -41, "N"), (17, -41, "N"), (9, -44, "W"), (23, -44, "E"), (16, -37, "S")): add("fast-inserter", x, y, d)
    for x, y, d, cx, cy in ((11, -42, "N", 11, -41), (21, -42, "N", 21, -41), (14, -39, "E", 13, -39)):
        add("fast-inserter", x, y, d, **below("electronic-circuit", 4000)); add("passive-provider-chest", cx, cy)
    for x, y in ((7, -43), (9, -46), (13, -44), (13, -41), (19, -44), (23, -42), (18, -38)): h.pole(x + DX, y + DY)
    h.add("pipe-to-ground", -4, -43, "W"); h.add("pipe-to-ground", -1, -43, "E")       # iron, under the copper
    tube(h, (0, -43), (3 + DX, -50 + DY)); tube(h, (-2, -41), (17 + DX, -48 + DY))
    polechain(h, (-1, -50), (9 + DX, -46 + DY))
    h.write()
circuits()
# -- 14e: the first coal strip lasts thirteen hours; two longer rows west of it feed the same belt
def coal2():
    for y0, y1 in ((77, 79), (81, 83)): site.free(-34, y0, -32, y1)
    c = site.layer("coal2a"); drills(c, -56, 8, 73, 0); c.belt([(-57, 73), (-33, 73), (-33, 79)]); c.write()
    c = site.layer("coal2b"); drills(c, -58, 8, 84, 0); c.belt([(-59, 84), (-33, 84), (-33, 81)]); c.write()
coal2()
# -- 17 (p6): the hand-fed benches of the start go: their chests carry chips, fuel and the silo. What poles they held up is wired again
def mend(name, x0, y0, x1, y1):
    """wires between every standing pole of a box and its neighbours, for when poles between them were taken"""
    P = [p for p in site.poles if x0 <= p[1] <= x1 and y0 <= p[2] <= y1]; E = []
    for i, a in enumerate(P):
        near = sorted((math.dist(a[1:3], b[1:3]), b[0]) for b in P if b[0] != a[0] and math.dist(a[1:3], b[1:3]) <= 9)
        E += [tuple(sorted((a[0], b))) for _, b in near[:3]]
    seen, todo, adj = {P[0][0]}, [P[0][0]], {}
    for a, b in E: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    while todo:
        for b in adj.get(todo.pop(), []):
            if b not in seen: seen.add(b); todo.append(b)
    open(os.path.join(OUT, name + ".fkp"), "w").write(f"fkp 3 {name}\n" + "".join(f"e {p[0]} {p[3]} {p[1]},{p[2]}\n" for p in P) + "".join(f"w 0 copper {a} {b}\n" for a, b in sorted(set(E))))
    print(f"{name}: {len(P)} poles, {len(set(E))} wires", "" if len(seen) == len(P) else "NOT joined: " + str([p[1:3] for p in P if p[0] not in seen]))
site.free(-38, 19, -22, 35); site.free(-6, 4, 2, 12); site.free(-36, 4, -28, 12); site.free(-6, -6, 2, 2)
mend("mend", -40, -34, 24, 40)
# -- 17b: bricks: an electric furnace that picks stone off the belt to the lava
site.free(-26, 4, -18, 12)
f = site.layer("fqb")        # a thousand bricks first, out of stone furnaces: concrete for the silo, and ten for the electric furnace
f.furnaces(-22, 8, {z: ("stone", "stone-brick", 1200) for z in "NESW"}, {"stone": 100, "coal": 20}, ("stone-brick", "stone-brick"), chest="passive-provider-chest")
f.write()
site.free(-26, 4, -18, 12)
f = site.layer("mall4")
f.quad(-22, 8, {"N": ("electric-furnace", 2), "E": ("logistic-robot", 60), "S": ("solar-panel", 60), "W": ("construction-robot", 30)},
       {"steel-plate": 60, "advanced-circuit": 40, "stone-brick": 20, "flying-robot-frame": 10, "electronic-circuit": 60, "copper-plate": 40}, asm="assembling-machine-2")
f.write()
f = site.layer("brick")
f.add("inserter", -11, -51, "W"); f.add("electric-furnace", -9, -51); f.add("inserter", -9, -53, "S", **below("stone-brick", 1000)); f.add("passive-provider-chest", -9, -54); f.pole(-11, -53)
f.write()
# -- 17c: chests of our own
site.free(-26, 4, -18, 12)
f = site.layer("mall5")
f.quad(-22, 8, {"N": ("passive-provider-chest", 20), "E": ("steel-chest", 10), "S": ("solar-panel", 60), "W": ("storage-chest", 12)},
       {"steel-plate": 60, "advanced-circuit": 20, "steel-chest": 10, "electronic-circuit": 60, "copper-plate": 40}, asm="assembling-machine-2")
f.write()
# -- 18: the bench that makes the silo, the pad and the platform
site.free(-26, 4, -18, 12)
f = site.layer("qsilo")
f.quad(-22, 8, {"N": ("rocket-silo", 1), "E": ("space-platform-foundation", 200), "S": ("space-platform-starter-pack", 1), "W": ("cargo-landing-pad", 1)},
       {"steel-plate": 400, "processing-unit": 40, "electric-engine-unit": 50, "pipe": 100, "concrete": 200, "copper-cable": 200, "space-platform-foundation": 60}, asm="assembling-machine-2")
f.write()
# -- 19: the same bench for the station's parts
site.free(-26, 4, -18, 12)
f = site.layer("qspace")
f.quad(-22, 8, {"N": ("asteroid-collector", 3), "E": ("space-platform-foundation", 600), "S": ("crusher", 2), "W": ("gun-turret", 12)},
       {"steel-plate": 100, "processing-unit": 20, "electric-engine-unit": 20, "copper-cable": 100, "low-density-structure": 40, "iron-plate": 60, "copper-plate": 40, "iron-gear-wheel": 40}, asm="assembling-machine-2")
f.write()
# -- 20: the landing pad, as near the labs as the ground lets it, and a belt from it to the free lane beside the blue packs
# (found by trying every free 8x8 place around the labs)
px, py, hx, hy, d, p = -68, 16, -64, 15, "W", [(-63, 15), (-58, 15)]     # a pad stands on even cells only: drawn on odd ones it snaps over its neighbours
f = site.layer("pad"); f.add("cargo-landing-pad", px, py); f.add("inserter", hx, hy, d, **filters(["space-science-pack"])); f.belt(p)
f.add("transport-belt", -64, 14, "E")       # an empty belt behind the blue packs' turn: they side-load, one lane, and leave the other to the white ones
f.pole(*min(((math.dist((x, y), (hx, hy)), (x, y)) for x in range(hx - 3, hx + 4) for y in range(hy - 3, hy + 4) if (x, y) not in site.cells and (x, y) not in ground()))[1]); f.write()
print("pad", px, py, "belt", p)
# -- 21: a port beside the silo: it stood just past every net's logistic reach, and the platforms' orders are flown to the silo itself
h = site.layer("port4"); h.add("roboport", 3, -62); h.pole(4, -60); h.write()

# -- 22: more rocket fuel without a requester: solid fuel plants hand straight to the machines that make rocket fuel, two rows on one light oil pipe
def fuel2(X, Y):
    h = site.layer("fuel2"); A = "assembling-machine-2"
    for d, y in (("S", Y - 2), ("N", Y + 2)):
        h.add("chemical-plant", X, y, d, recipe="solid-fuel-from-light-oil"); h.add("chemical-plant", X + 8, y, d, recipe="solid-fuel-from-light-oil")
        h.add("inserter", X + 2, y, "W"); h.add("inserter", X + 6, y, "E"); h.add(A, X + 4, y, d, recipe="rocket-fuel")
        k = -2 if d == "S" else 2
        h.add("inserter", X + 4, y + k, "S" if d == "S" else "N", **below("rocket-fuel", 400)); h.add("passive-provider-chest", X + 4, y + k + (k > 0) - (k < 0))
        h.pole(X + 2, y + k)
    h.line("pipe", X - 1, Y, X + 9, Y)
    return h
h = fuel2(-10, 67); h.line("pipe", -7, 51, -6, 51); h.line("pipe", -8, 50, -7, 50); h.add("pipe-to-ground", -8, 51, "N"); h.add("pipe-to-ground", -8, 53, "S"); main(h, way(site, (-12, 67), (-8, 54), fluid=True)); polechain(h, (-9, 59), (-8, 63)); polechain(h, (-8, 63), (-8, 71)); h.pole(-3, 63); h.pole(-3, 71); h.write()
# -- 23: calcite for the robots (the steam plant eats it), off the belt to the second metal works: the far chest at 151,79 ran dry and the turbines stopped
h = site.layer("caltap"); h.add("inserter", -78, 36, "W", **filters(["calcite"]), **below("calcite", 1000)); h.add("passive-provider-chest", -77, 36); h.add("fast-inserter", -78, 34, "W", **filters(["calcite"]), **below("calcite", 1000)); h.add("passive-provider-chest", -77, 34)
h.pole(-77, 35); polechain(h, (-59, 40), (-77, 35)); h.write()
# -- 24: calcite in earnest: the first drills stood on the edge of the field and dug it out in thirty hours
c = site.layer("calc2"); drills(c, 161, 7, 90, 0); c.belt([(181, 90), (159, 90)]); c.write()
# -- 25: tungsten. Two foundries west of the steam plant: plates straight off the ore belt, and metallurgic packs from a chest; the rest of the ore into a chest for the carbide bench
t = site.layer("tung")
t.add("foundry", 40, -54, "S", recipe="tungsten-plate"); t.add("foundry", 32, -54, "S", recipe="metallurgic-science-pack")
t.line("pipe", 31, -57, 33, -57); t.line("pipe", 39, -57, 41, -57)
t.add("fast-inserter", 37, -54, "W", **filters(["tungsten-ore"])); t.add("fast-inserter", 38, -51, "N", **below("tungsten-plate", 1000)); t.add("passive-provider-chest", 38, -50)
t.add("requester-chest", 32, -50, **requests({"tungsten-carbide": 60, "tungsten-plate": 40})); t.add("fast-inserter", 32, -51, "S")
t.add("fast-inserter", 34, -51, "N", **below("metallurgic-science-pack", 1000)); t.add("passive-provider-chest", 34, -50)
t.add("fast-inserter", 36, -48, "N", **below("tungsten-ore", 2000)); t.add("passive-provider-chest", 36, -47); t.pole(37, -51); t.pole(33, -51); t.belt([(36, -58), (36, -49)]); t.write()
i = site.layer("tungpipe")
i.line("pipe", 30, -59, 30, -57); tube(i, (10, -61), (38, -57), keep=[(x, -61) for x in range(24, 37)]); i.write()
def battery(name, cells, n=10, ammo="piercing-rounds-magazine"):
    b = Layer(Site(), name); plan = J([{"id": {"name": ammo}, "items": {"in_inventory": [{"count": n, "inventory": 1, "stack": 0}]}}])
    for x, y in cells: b.add("gun-turret", x, y, items=plan)
    b.write(); return b
def flat(cx, cy, n, box):
    """the n places on a grid of two nearest to cx,cy where a gun stands. Never on its ground: a first battery with thirty guns over the border called it before a round was loaded, and was lost"""
    x0, y0, x1, y1 = box
    c = [(x, y) for x in range(x0, x1, 2) for y in range(y0, y1, 2) if all((u, v) not in ground() and (u, v) not in site.cells for u in (x - 1, x) for v in (y - 1, y))]
    return sorted(c, key=lambda q: math.dist(q, (cx, cy)))[:n]
U6 = [(x, y) for x in range(0, 130) for y in range(-290, -191)]        # number 6's ground: the first road ran over a corner of it and was torn up
o = site.layer("tungroad"); print("  tungsten", hoproad(o, hopway(site, (-28, -230), (36, -59), first=0, keep=U6))); o.write()
def spot(x, y, r=9):
    """the free 4x4 with a free cell beside it nearest to x,y"""
    ok = lambda a, b: all((u, v) not in site.cells and (u, v) not in ground() for u in range(a - 2, a + 3) for v in range(b - 2, b + 2))
    return min((math.dist((a, b), (x, y)), a, b) for a in range(x - r, x + r + 1) for b in range(y - r, y + r + 1) if ok(a, b))[1:]
q = site.layer("tungports"); last = (4, -60)
for w in ((12, -105), (18, -148), (-10, -192)):
    a, b = spot(*w); print("  port", a, b); q.add("roboport", a, b); polechain(q, last, (a + 2, b), keep=U6); q.pole(a + 2, b); last = (a + 2, b)
q.write()
battery("battle3", flat(-38, -212, 130, (-66, -224, -10, -196)))      # number 3 owns the field: guns before drills
m = site.layer("tungmine")
for x in (-33, -38, -43, -48):
    m.add("big-mining-drill", x, -233, "S"); m.add("big-mining-drill", x, -227, "N")
m.belt([(-50, -230), (-29, -230)]); 
polechain(m, last, (-30, -231)); m.pole(-30, -231)
for x, y in ((-30, -236), (-39, -236), (-47, -236), (-30, -224), (-39, -224), (-47, -224)): m.pole(x, y)          # the only row between the drills is the belt's, so the poles stand behind them
m.write()
# -- 26: the acid wells and the acid plant on a small grid of their own (panels and a share of two turbines): twice the wells slowed with the grid
# and the grid with the wells, until everything stood. With the three wires in `island.cuts` cut, they can always start again
v = site.layer("island"); v.add("pumpjack", 73, -37, "N"); v.line("pipe", 74, -39, 74, -41)
for x, y in ((78, -38), (81, -38), (83, -34), (80, -34), (70, -38), (66, -38), (66, -41), (61, -43)): v.add("solar-panel", x, y)
v.write()
# -- 27: two more refineries on the same acid and the same heavy oil: the crackers had capacity to spare, and a rocket eats twelve minutes of the old pair
r = site.layer("oil2")
site.free(21, 70, 21, 70)
r.belt([(21, 70), (21, 84), (28, 84)]); r.add("underground-belt", 29, 84, "E", ug="in"); r.add("underground-belt", 31, 84, "E", ug="out"); r.belt([(32, 84), (34, 84)])
for x in (25, 34): r.add("oil-refinery", x, 80, "S", recipe="simple-coal-liquefaction")
r.add("fast-inserter", 22, 80, "W"); r.add("fast-inserter", 34, 83, "S"); r.add("long-handed-inserter", 28, 79, "E"); r.add("inserter", 31, 79, "W")
r.line("pipe", 26, 76, 26, 77); r.line("pipe", 35, 77, 38, 77); r.add("pipe", 38, 76)
r.line("pipe", 36, 83, 36, 86); r.line("pipe", 32, 86, 35, 86); r.add("pipe-to-ground", 31, 86, "E"); r.add("pipe-to-ground", 29, 86, "W")
r.add("pipe-to-ground", 27, 83, "N"); r.add("pipe-to-ground", 27, 85, "S"); r.line("pipe", 27, 86, 28, 86); main(r, way(site, (26, 86), (14, 69), fluid=True, keep=[(x, 84) for x in range(21, 35)]))
for x, y in ((22, 75), (22, 82), (29, 80), (33, 83)): r.pole(x, y)
r.write()
# -- 28: a port right behind the chest the construction robots are made into, fed by a hand: the net refills itself even when it has no robot left to carry one
q = site.layer("robport"); q.add("roboport", -25, 2); q.add("inserter", -25, 4, "S", **filters(["construction-robot"]));   # take the hand up at a hundred or so: it never stops by itself
q.pole(-23, 3); q.write()
# -- 29: carbon for the station. The carbide bench has no ore: its place becomes a belt from the carbon plant onto the buried belt, whose chest stands inside a port's reach
site.free(64, -54, 66, -52); site.free(65, -51, 65, -51); site.free(65, -55, 65, -55); site.free(63, -52, 63, -52); site.free(59, -48, 59, -47)
u = site.layer("carbon"); u.belt([(64, -54), (65, -54), (65, -51)]); u.add("fast-inserter", 59, -48, "N", **below("carbon", 1500)); u.add("passive-provider-chest", 59, -47); u.write()
# -- 30: every other pack from chests: benches wherever nine by nine cells are free inside a port's reach, and labs that take all kinds from a chest
PORTS = [(-12, -24), (-12, 17), (-12, 62), (-62, 39), (-62, -60), (38, -28), (-25, 2)]
def slot(near=(-12, 5), r=4):
    """the free place for a bench nearest to a point: wholly inside one port's logistic square"""
    best = None
    for px, py in PORTS:
        for x in range(px - 25 + r, px + 25 - r):
            for y in range(py - 25 + r, py + 25 - r):
                d = math.dist((x, y), near)
                if (best is None or d < best[0]) and all((u, v) not in site.cells and (u, v) not in ground() for u in range(x - r, x + r + 1) for v in range(y - r, y + r + 1)): best = (d, x, y)
    return best[1:]
def bench(name, m, ask, near=(-12, 5), **k):
    x, y = slot(near); b = site.layer(name); b.quad(x, y, m, ask, asm="assembling-machine-2", **k); b.write(); print("   ", name, x, y); return x, y
def labquad(name, ask, near):
    x, y = slot(near); b = site.layer(name); b.add("requester-chest", x, y, **requests(ask))
    for dx, dy, d in ((0, -1, "S"), (1, 0, "W"), (0, 1, "N"), (-1, 0, "E")): b.add("lab", x + 3 * dx, y + 3 * dy); b.add("fast-inserter", x + dx, y + dy, d)
    b.pole(x - 2, y - 2); b.pole(x + 2, y + 2); b.write(); print("   ", name, x, y)
c = site.layer("taps")     # coal, and red, green and blue packs off the ends of the lab belts, into the net
c.add("fast-inserter", -3, 81, "N", **below("coal", 1000)); c.add("passive-provider-chest", -3, 82)
c.add("inserter", -57, 35, "N", **filters(["chemical-science-pack"]), **below("chemical-science-pack", 200)); c.add("passive-provider-chest", -57, 36)
c.add("inserter", -56, 35, "N", **filters(["automation-science-pack"]), **below("automation-science-pack", 200)); c.add("passive-provider-chest", -56, 36)
c.add("inserter", -55, 34, "W", **filters(["logistic-science-pack"]), **below("logistic-science-pack", 200)); c.add("passive-provider-chest", -54, 34)
c.pole(-55, 35); c.write()
bench("mil1", {"N": ("firearm-magazine", 100), "E": ("piercing-rounds-magazine", 1400), "S": ("grenade", 60), "W": ("grenade", 60)}, {"iron-plate": 100, "copper-plate": 40, "steel-plate": 20, "coal": 80, "firearm-magazine": 20})
bench("mil2", {"N": ("military-science-pack", 500), "E": ("military-science-pack", 500), "S": ("military-science-pack", 500), "W": ("stone-wall", 100)}, {"piercing-rounds-magazine": 10, "grenade": 10, "stone-wall": 20, "stone-brick": 50})
bench("prod", {"N": ("rail", 300), "E": ("electric-furnace", 10), "S": ("productivity-module", 40), "W": ("production-science-pack", 200)}, {"stone": 50, "steel-plate": 60, "iron-stick": 50, "advanced-circuit": 40, "stone-brick": 40, "electronic-circuit": 40, "rail": 60, "electric-furnace": 4, "productivity-module": 4})
bench("util", {k: ("utility-science-pack", 200) for k in "NESW"}, {"processing-unit": 16, "flying-robot-frame": 8, "low-density-structure": 24})
ALLPACKS = {k + "-science-pack": 12 for k in ("automation", "logistic", "chemical", "space", "military", "production", "utility", "metallurgic")}
for i in range(1, 5): labquad(f"labq{i}", ALLPACKS, (-28, 14))
# -- 31: coal in earnest: nine pairs of big drills (they use up half of what they dig), south of the calcite belt, into the foot of the old coal road
c = site.layer("coal3")
for x in (-58, -53, -48, -43, -38, -29, -24, -19, -14): c.add("big-mining-drill", x, 94, "S"); c.add("big-mining-drill", x, 100, "N")
c.belt([(-60, 97), (-34, 97)]); c.belt([(-12, 97), (-32, 97)]); c.belt([(-33, 97), (-33, 92)]); c.add("underground-belt", -33, 91, "N", ug="in"); c.add("underground-belt", -33, 89, "N", ug="out"); c.belt([(-33, 88), (-33, 85)])
for y in (91, 103):
    for x in (-56, -48, -40, -32, -27, -19): c.pole(x, y)
c.pole(-32, 98); c.write()
# -- 32: more acid: a well falls to a third in fifty hours, and twenty fresh ones stand beside them
v = site.layer("acid2"); v.add("pumpjack", 93, -44, "S"); v.line("pipe", 90, -42, 95, -42); v.add("pumpjack", 94, -33, "N"); v.line("pipe", 95, -41, 95, -35)
v.add("pumpjack", 80, -28, "N"); tube(v, (81, -30), (76, -41))
for x, y in ((90, -40), (92, -36), (83, -31)): v.pole(x, y)
v.write()
# -- 33: bricks for walls and furnaces, out of the net's stone
x, y = slot((-10, 27)); b = site.layer("brick2"); b.furnaces(x, y, {z: ("stone", "stone-brick", 1200) for z in "NESW"}, {"stone": 100, "coal": 20}, ("stone-brick", "stone-brick"), chest="passive-provider-chest"); b.write(); print("    brick2", x, y)
# -- 34: stone off the two belts that run to the lava, for bricks
h = site.layer("stonetap")
for x in (-14, -40): h.add("fast-inserter", x, -53, "S", **filters(["stone"]), **below("stone", 3000)); h.add("passive-provider-chest", x, -54)
h.write()
# -- 34b: stone comes only with molten metal, and full stores melt none: surplus steel and copper ride the stone belt into the lava, and the first iron melter's stone gets a tap too
h = site.layer("waste")
h.pole(-18, -53)
h.add("inserter", -17, -53, "N", **below("stone", 1500)); h.add("requester-chest", -17, -54, **requests({"steel-plate": 100}))     # a slow hand, and only for want of stone: a fast one filled the belt and the melters stood on their stone
h.add("fast-inserter", -29, -46, "E", **filters(["stone"]), **below("stone", 3000)); h.add("passive-provider-chest", -30, -46)
h.write()
# the pad fills with asteroid chunks, a slot each: they go down the lava with the stone
h = site.layer("chunks"); h.add("requester-chest", -21, -54, **requests({"metallic-asteroid-chunk": 40, "oxide-asteroid-chunk": 40, "carbonic-asteroid-chunk": 40})); h.add("fast-inserter", -21, -53, "N"); h.write()
# -- 34e: plastic left its plant by one slow hand
c = site.layer("plas"); c.add("long-handed-inserter", 7, 61, "E"); c.add("passive-provider-chest", 5, 61); c.write()
# -- 34f: chips: a rocket takes fifty processing units, and one machine made four a minute
bench("advs", {z: ("advanced-circuit", 400) for z in "NESW"}, {"electronic-circuit": 60, "plastic-bar": 60, "copper-cable": 100}, near=(8, 70))
x, y = slot((50, -30), r=6); h = site.layer("qchip2"); print("    qchip2", x, y)
hub(h, x, y, {"electronic-circuit": 200, "advanced-circuit": 40, "plastic-bar": 40, "copper-cable": 80},
    {"N": (A, "processing-unit", 500), "W": (A, "processing-unit", 500), "E": (A, "advanced-circuit", 400), "S": (A, "advanced-circuit", 400)}, hand="fast-inserter")
h.pipe(x, y - 5, x, y - 5); p = way(site, (x - 5, y), (x - 1, y - 5), fluid=True); main(h, p)
tube(h, (x + 1, y - 5), (51, -35))          # off the acid main
polechain(h, (43, -22), (x - 2, y - 2)) if 0 else None; h.write()
# -- 34g: the circuit works once more, mirrored, north of the second metal works
def circuits2(C, DY):
    h = site.layer("circ2"); F = {"E": "W", "W": "E", "N": "N", "S": "S"}; V = lambda *c: [(C - x, y + DY) for x, y in c]
    def add(e, x, y, d="N", **k): h.add(e, C - x, y + DY, F[d], **k)
    add("foundry", 4, -46, "S", recipe="casting-iron"); h.line("pipe", C - 5, -49 + DY, C - 3, -49 + DY)
    add("fast-inserter", 7, -46, "W"); add("fast-inserter", 7, -45, "W"); h.belt(V((8, -47), (8, -36), (24, -36), (24, -45)))
    add("foundry", 16, -44, "S", recipe="casting-copper-cable"); h.line("pipe", C - 17, -47 + DY, C - 15, -47 + DY)
    for x, y in ((11, -44), (21, -44), (16, -39)): add("assembling-machine-2", x, y, recipe="electronic-circuit")
    for x, y, d in ((13, -45, "E"), (13, -43, "E"), (19, -45, "W"), (19, -43, "W"), (15, -41, "N"), (17, -41, "N"), (9, -44, "W"), (23, -44, "E"), (16, -37, "S")): add("fast-inserter", x, y, d)
    for x, y, d, cx, cy in ((11, -42, "N", 11, -41), (21, -42, "N", 21, -41), (14, -39, "E", 13, -39)): add("fast-inserter", x, y, d, **below("electronic-circuit", 4000)); add("passive-provider-chest", cx, cy)
    for x, y in ((7, -43), (9, -46), (13, -44), (13, -41), (19, -44), (23, -42), (18, -38)): h.pole(C - x, y + DY)
    print("    circ2 iron", pipehop(h, (-50, -43), (C - 4, -50 + DY)), "copper", pipehop(h, (-56, -43), (C - 16, -48 + DY)))
    polechain(h, (-62, -46), (C - 23, -42 + DY)); h.write()
circuits2(-39, -28)
# (played by hand: the belts at -34,80 and -33,79 taken up. The south road entered -33,80 from the side and filled one lane; without its dead neighbours it is a curve and fills both)
# -- 34h: a second oil block east of the first, sized to itself: three refineries on the coal belt drawn on, two heavy and two light crackers, water of its own, one plastic plant; calcite and coal by robot
o = site.layer("oil3"); C = "chemical-plant"; FI = "fast-inserter"
o.add("roboport", 38, 92); o.pole(40, 90)
# true liquefaction: no calcite, and twice the gas from a coal: steam and heavy oil in from the north, light oil and gas out beside the heavy; coal by robot from the belt's end
o.add("underground-belt", 35, 84, "E", ug="in"); o.add("underground-belt", 37, 84, "E", ug="out"); o.add("transport-belt", 38, 84, "E")
for x in (37, 38): o.add(FI, x, 83, "S", **below("coal", 1500)); o.add("passive-provider-chest", x, 82)
for x in (42, 50, 58):
    o.add("oil-refinery", x, 80, "S", recipe="coal-liquefaction"); o.add(FI, x + 3, 79, "E"); o.add("requester-chest", x + 4, 79, **requests({"coal": 100}))
    o.add("pipe-to-ground", x + 2, 83, "N"); o.add("pipe-to-ground", x + 2, 85, "S"); o.pole(x + 3, 82); o.add("pipe", x + 1, 77)
    o.add("pipe-to-ground", x - 1, 74, "N"); o.add("pipe-to-ground", x - 1, 77, "S")                 # steam, under the heavy oil
    o.line("pipe", x, 83, x, 84); o.add("pipe", x - 2, 83)
o.pole(39, 82)
o.line("pipe", 41, 73, 51, 73); o.add("pipe-to-ground", 52, 73, "W"); o.add("pipe-to-ground", 56, 73, "E"); o.line("pipe", 57, 73, 64, 73)                                                                     # steam off the column at 65
o.line("pipe", 43, 76, 59, 76); o.add("pipe-to-ground", 60, 76, "W"); o.add("pipe-to-ground", 62, 76, "E"); o.line("pipe", 63, 76, 63, 86); o.line("pipe", 61, 86, 62, 86)      # heavy oil round to the top
for a, z in ((55, 49), (47, 41)): o.add("pipe-to-ground", a, 83, "E"); o.add("pipe-to-ground", z, 83, "W")      # gas along y 83
o.add("pipe", 39, 83); o.add("pipe-to-ground", 39, 84, "N"); o.add("pipe-to-ground", 39, 88, "S"); o.line("pipe", 39, 89, 41, 89); o.add("pipe-to-ground", 41, 90, "N"); o.add("pipe-to-ground", 41, 98, "S"); o.line("pipe", 41, 99, 42, 99)
for a, z in ((43, 45), (47, 49), (51, 57)): o.add("pipe-to-ground", a, 84, "W"); o.add("pipe-to-ground", z, 84, "E")   # light oil along y 84
o.add("pipe", 46, 84); o.add("pipe-to-ground", 46, 85, "N"); o.add("pipe-to-ground", 46, 89, "S"); o.line("pipe", 46, 90, 46, 91)
o.line("pipe", 37, 86, 60, 86)
for x in (44, 50):
    o.add(C, x, 90, recipe="heavy-oil-cracking"); o.line("pipe", x + 1, 87, x + 1, 88)
    o.add(C, x, 96, recipe="light-oil-cracking"); o.line("pipe", x + 1, 93, x + 1, 94); o.add("pipe", x - 1, 98)
for y in (88, 94): o.add("pipe", 43, y); o.add("pipe-to-ground", 44, y, "W"); o.add("pipe-to-ground", 46, y, "E"); o.line("pipe", 47, y, 49, y); o.add("pipe", 42, y)
o.add("pipe-to-ground", 42, 89, "N"); o.add("pipe-to-ground", 42, 93, "S")
o.line("pipe", 43, 92, 51, 92); o.line("pipe", 43, 99, 49, 99); o.add("pipe", 43, 100)
o.add(C, 44, 102, recipe="plastic-bar"); o.add("inserter", 46, 102, "E"); o.add("requester-chest", 47, 102, **requests({"coal": 100})); o.add(FI, 42, 102, "E"); o.add("passive-provider-chest", 41, 102)
o.add(C, 50, 102, recipe="plastic-bar"); o.add("pipe", 49, 100); o.add("inserter", 48, 102, "W"); o.add(FI, 52, 102, "W"); o.add("passive-provider-chest", 53, 102); o.pole(52, 100)
o.add(C, 56, 90, recipe="steam-condensation"); o.add("pipe-to-ground", 50, 94, "W"); o.add("pipe-to-ground", 52, 94, "E"); o.line("pipe", 53, 94, 53, 92); o.line("pipe", 54, 92, 55, 92)
for q in ((47, 90), (47, 96), (46, 100), (53, 90), (41, 104)): o.pole(*q)
o.line("pipe", 55, 88, 59, 88); o.line("pipe", 35, 53, 38, 53); print("    steam", pipehop(o, (39, 53), (60, 88)))
polechain(o, (33, 83), (45, 82)); o.write()
# -- 34i: seven wells on the rich geysers east of the old ones (250 to 380 percent, the old ones had fallen to 50 and 75): the oil block and the chips drank the acid the turbines live on, and all stood
v = site.layer("acid3")
v.add("roboport", 88, -22); v.pole(85, -24)
for x, y, d in ((96, -49, "S"), (102, -49, "S"), (113, -49, "S"), (106, -53, "S"), (104, -41, "N"), (108, -44, "N"), (112, -42, "N")): v.add("pumpjack", x, y, d)
v.line("pipe", 95, -43, 95, -46); v.line("pipe", 95, -47, 113, -47); v.line("pipe", 105, -51, 105, -48); v.line("pipe", 105, -46, 105, -43); v.add("pipe", 109, -46); v.line("pipe", 113, -46, 113, -44)
for q in ((99, -48), (104, -51), (107, -46), (107, -41), (110, -41), (110, -48), (97, -44), (97, -40)): v.pole(*q)
v.write()
# -- 34j: forty steam engines and a steam plant of their own (lava lies between them and the first), on the open ground north of the wells: 36 MW beside the ten turbines' 58. A turbine more wants nuclear power, an engine nothing
t = site.layer("eng"); H0 = -66
for c in range(77, 106, 7):
    for x in (c - 2, c + 2):
        for dy in (-8, -3, 3, 8): t.add("steam-engine", x, H0 + dy)
    t.pole(c, H0 - 5); t.pole(c, H0 + 5)
t.line("pipe", 72, H0, 107, H0); t.add("pipe", 72, H0 + 1); t.add("chemical-plant", 71, H0 + 3, "S", recipe="acid-neutralisation")
t.line("pipe", 72, H0 + 5, 72, -58); t.line("pipe", 71, -58, 69, -58)
t.add("fast-inserter", 69, H0 + 3, "W"); t.add("requester-chest", 68, H0 + 3, **requests({"calcite": 300})); t.add("roboport", 70, H0 - 4); t.pole(70, H0)
for q in ((67, -57), (67, -60)): t.pole(*q)          # the pumps' grid
for q in ((62, -60), (70, -60), (73, -68)): t.pole(*q)                          # the base's
t.write()      # after pasting: `python challenge/island.py`
# -- 34k: big drills from the plate foundry (a thousand plates lie in store): `recipe @40,-54 foundry big-mining-drill`
t = site.layer("bigd"); t.add("requester-chest", 40, -50, **requests({"advanced-circuit": 30, "electric-engine-unit": 30, "tungsten-carbide": 60, "electric-mining-drill": 3})); t.add("fast-inserter", 40, -51, "S"); t.write()
# -- 34c: blue packs from the robots: the first works' belts bring red circuits too slowly
bench("blu2", {z: ("chemical-science-pack", 400) for z in "NESW"}, {"sulfur": 20, "advanced-circuit": 60, "engine-unit": 40}, near=(-38, -17))
bench("eng2", {z: ("engine-unit", 400) for z in "NESW"}, {"steel-plate": 40, "iron-gear-wheel": 40, "pipe": 80}, near=(-28, -30))
bench("blu3", {"N": ("chemical-science-pack", 400), "S": ("chemical-science-pack", 400), "E": ("engine-unit", 300), "W": ("engine-unit", 300)}, {"sulfur": 20, "advanced-circuit": 30, "engine-unit": 20, "steel-plate": 20, "iron-gear-wheel": 20, "pipe": 40}, near=(-28, -30))
bench("prod2", {"N": ("production-science-pack", 400), "E": ("production-science-pack", 400), "S": ("rail", 400), "W": ("productivity-module", 80)}, {"stone": 50, "steel-plate": 60, "iron-stick": 50, "advanced-circuit": 40, "electronic-circuit": 40, "rail": 120, "electric-furnace": 6, "productivity-module": 6}, near=(-42, -12))
# -- 34e: coal once more: ten big drills over the rich middle of the field, down the old coal road
site.free(-61, 60, -34, 72); c = site.layer("coal4")
for x in (-58, -53, -48, -43, -38): c.add("big-mining-drill", x, 63, "S"); c.add("big-mining-drill", x, 69, "N")
c.belt([(-60, 66), (-33, 66), (-33, 72)]); site.free(-33, 79, -32, 80); c.add("transport-belt", -33, 79, "S")     # the last belt had been taken up while the old rows were dead
for x in (-56, -48, -40): c.pole(x, 60); c.pole(x, 72)
c.pole(-35, 63); c.pole(-35, 70); c.write()
bench("grn2", {z: ("logistic-science-pack", 500) for z in "NESW"}, {"inserter": 20, "transport-belt": 20}, near=(-20, -30))
bench("red2", {"N": ("automation-science-pack", 500), "E": ("automation-science-pack", 500), "S": ("automation-science-pack", 500), "W": ("inserter", 200)}, {"copper-plate": 30, "iron-gear-wheel": 50, "iron-plate": 30, "electronic-circuit": 30}, near=(-30, -12))
site.free(-32, 81, -17, 87); c = site.layer("coal5")     # three more straight onto the road, over the richest coal left
for x in (-30, -25, -20): c.add("big-mining-drill", x, 83, "N")
c.pole(-27, 86); c.pole(-20, 86); c.write()
h = site.layer("cable")     # cable for the robots: one small bench made it all, and every red circuit eats four
for x, d, c in ((-58, "E", -59), (-52, "W", -51)): h.add("fast-inserter", x, -74, d, **below("copper-cable", 4000)); h.add("passive-provider-chest", c, -74)
h.write()
h = site.layer("iron2"); h.add("fast-inserter", -50, -37, "N", **below("iron-plate", 2500)); h.add("passive-provider-chest", -50, -36); h.write()     # a second iron foundry gives to the robots too
for n, at in (("advs3", (-30, 28)), ("advs4", (-46, 28))): bench(n, {z: ("advanced-circuit", 600) for z in "NESW"}, {"electronic-circuit": 60, "plastic-bar": 60, "copper-cable": 100}, near=at)
bench("fr2", {"N": ("flying-robot-frame", 60), "E": ("flying-robot-frame", 60), "S": ("electric-furnace", 30), "W": ("production-science-pack", 400)}, {"steel-plate": 40, "battery": 20, "electronic-circuit": 30, "electric-engine-unit": 12, "advanced-circuit": 40, "stone-brick": 60, "rail": 120, "electric-furnace": 6, "productivity-module": 6}, near=(-30, 25))
h = site.layer("link4"); h.pole(-31, 38); h.write()
bench("blu4", {z: ("chemical-science-pack", 500) for z in "NESW"}, {"sulfur": 20, "advanced-circuit": 60, "engine-unit": 40}, near=(-32, 40))
# -- 34d: and a second row on the calcite, where it is rich
c = site.layer("calc3")
for k in range(7): c.add("electric-mining-drill", 161 + 3 * k, 80, "S"); c.add("electric-mining-drill", 161 + 3 * k, 84, "N")
for x in range(162, 184, 6): c.pole(x, 78)
c.belt([(181, 82), (159, 82), (159, 89)]); c.pole(160, 78); c.write()
c = site.layer("calc4")          # and the last two rich strips, north and south, when the second row was dug out after eighteen hours
for k in range(7): c.add("electric-mining-drill", 161 + 3 * k, 71, "S"); c.add("electric-mining-drill", 161 + 3 * k, 75, "N")
c.belt([(181, 73), (159, 73), (159, 81)])
for x in range(162, 184, 6): c.pole(x, 69)
c.write()
c = site.layer("calc5")
for k in range(6): c.add("electric-mining-drill", 151 + 3 * k, 97, "S"); c.add("electric-mining-drill", 151 + 3 * k, 101, "N")
c.belt([(168, 99), (148, 99), (148, 91)])
for x in range(152, 170, 6): c.pole(x, 103)
c.write()
# -- 34c: the shipyard: what the ship and the station are mended with
bench("yard", {"N": ("thruster", 2), "E": ("storage-tank", 2), "S": ("assembling-machine-1", 6), "W": ("solar-panel", 20)}, {"steel-plate": 60, "processing-unit": 20, "electric-engine-unit": 10, "iron-plate": 60, "iron-gear-wheel": 20, "electronic-circuit": 60, "copper-plate": 80})
bench("yard2", {"N": ("engine-unit", 200), "E": ("chemical-plant", 4), "S": ("steam-engine", 10), "W": ("inserter", 80)}, {"stone-brick": 20, "steel-plate": 60, "iron-gear-wheel": 200, "iron-plate": 60, "copper-plate": 200, "pipe": 100, "electronic-circuit": 40, "assembling-machine-1": 4})
# -- 35: a battery against the demolisher whose strip lies along our west side (number 4): guns at the border, each laid with its rounds. A hundred at damage 4 kill one in seven seconds (bench_guns.py)
battery("battle4", flat(-88, -88, 140, (-94, -94, -70, -56)))

site.free(144, 74, 158, 89); c = site.layer("calc6")      # the rich core of the calcite, between the belt going up and the belt going down
for y in (76, 81, 86): c.add("big-mining-drill", 156, y, "E")
for y in (81, 86): c.add("big-mining-drill", 146, y, "W")
c.pole(151, 78); c.pole(151, 84); c.pole(152, 89); c.write()
site.free(-32, 57, -18, 79); site.free(-49, 74, -34, 79); site.free(-16, 81, -12, 85); c = site.layer("coal6")      # what is left of the coal: between the old column at -33 and the crackers, under the first row, and beside the road
for y in (59, 64, 69, 74): c.add("big-mining-drill", -30, y, "W")
for y in (64, 69, 74): c.add("big-mining-drill", -21, y, "W")
c.belt([(-33, 58), (-33, 65)]); c.belt([(-24, 62), (-24, 79)])
for x in (-46, -41, -36): c.add("big-mining-drill", x, 76, "N")
c.add("big-mining-drill", -14, 83, "N")
for y in (61, 67, 72, 77): c.pole(-26, y)
c.pole(-18, 61); c.write()
c = site.layer("coal6p"); c.pole(-34, 67); c.pole(-17, 86); c.write()
c = site.layer("lightlink"); print("    light", pipehop(c, (42, 92), (29, 64))); c.write()      # the new block's light oil to the fuel plants of the old one
bench("mod2", {"N": ("productivity-module", 60), "E": ("productivity-module", 60), "S": ("iron-gear-wheel", 600), "W": ("iron-gear-wheel", 600)}, {"advanced-circuit": 40, "electronic-circuit": 40, "iron-plate": 200}, near=(-38, 0))
c = site.layer("stonehands")      # with speed modules a melter makes ten stones a second: three hands, not one
for y in (-45, -47): c.add("fast-inserter", -13, y, "W")
c.pole(-13, -44); c.write()
c = site.layer("acid4")      # the wells sink; four fresh geysers of 300 percent beside them
c.add("pumpjack", 117, -50, "S"); c.line("pipe", 116, -48, 116, -47); c.line("pipe", 114, -47, 115, -47); c.pole(114, -51)
c.add("pumpjack", 100, -34, "N"); c.line("pipe", 96, -36, 101, -36); c.add("pumpjack", 104, -35, "N"); c.line("pipe", 101, -37, 105, -37); c.pole(102, -39)
c.add("pumpjack", 118, -54, "W"); c.line("pipe", 115, -55, 116, -55); c.line("pipe", 115, -54, 115, -48); c.write()
h = site.layer("steel2"); h.add("long-handed-inserter", -41, -37, "N", **below("steel-plate", 2000)); h.add("passive-provider-chest", -41, -35); h.write()
t = site.layer("eng2nd")      # and twenty-four more engines along the same steam: 21 MW for the speed modules
for c_ in (112, 119, 126):
    for x in (c_ - 2, c_ + 2):
        for dy in (-8, -3, 3, 8): t.add("steam-engine", x, -66 + dy)
    t.pole(c_, -71); t.pole(c_, -61)
t.line("pipe", 108, -66, 128, -66); t.write()
# -- 35: the sun: steam costs a calcite a thousand, and engines get a third of a turbine's power from it
bench("sun", {z: ("solar-panel", 100) for z in "NESW"}, {"steel-plate": 40, "copper-plate": 40, "electronic-circuit": 120}, near=(-30, 0))
SUN = [l.split() for l in open("solar.txt")]
for n, keep in (("sun1", lambda x, y: y < 0), ("sun2", lambda x, y: y > 0)):
    c = site.layer(n)
    for k, x, y in SUN:
        if keep(int(x), int(y)):
            try: c.pole(int(x), int(y)) if "pole" in k else c.add(k, int(x), int(y))
            except Exception: pass
    c.write()
h = site.layer("steelport"); h.add("roboport", -45, -31); h.pole(-42, -32); h.write()      # the second steel chest lay half a tile outside the net
# -- 36: coal and calcite side by side, north-east at 213..280,-312..-240, on demolisher number 8's ground: ports to its border, a battery, then the mine and one belt home with a lane of each
q = site.layer("eports"); last = (119, -75)
for w in ((112, -124), (150, -165)):
    a, b_ = spot(*w); print("  port", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, last, (a + 2, b_))); q.pole(a + 2, b_); last = (a + 2, b_)
q.write()
battery("battle8", flat(150, -176, 100, (130, -189, 159, -140)))
site.free(106, -121, 111, -116); q = site.layer("eport0"); q.add("roboport", 109, -118); q.write()        # four panels make room for the port that joins the chain
site.free(-65, 81, -60, 86); site.free(-38, 52, -33, 57); c = site.layer("coal7"); c.add("big-mining-drill", -62, 84, "E"); c.add("big-mining-drill", -36, 54, "E"); c.belt([(-33, 54), (-33, 57)]); c.write()      # the last two corners of the old field
q = site.layer("eports2"); last = (152, -165)
for w in ((192, -208), (229, -246)):
    a, b_ = spot(*w); print("  port", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, last, (a + 2, b_))); q.pole(a + 2, b_); last = (a + 2, b_)
q.write()
EB = (56, -329, 298, -45)
m = site.layer("emine")
for y in (-271, -266, -261, -256): m.add("big-mining-drill", 231, y, "E")
for y in (-266, -261, -256): m.add("big-mining-drill", 245, y, "W")        # a cliff north of these
m.belt([(234, -273), (234, -249), (237, -249)]); m.belt([(242, -268), (242, -249), (239, -249)]); m.belt([(238, -249), (238, -247)])
for y in (-269, -264, -259, -254): m.pole(228, y); m.pole(248, y)
m.pole(236, -251); m.pole(244, -251); m.write()
r = site.layer("eroad"); H = hopway(site, (238, -246), (66, -78), first=1, box=EB); print("  east road", hoproad(r, H), sum(h[0] != "transport-belt" for h in H)); r.write()
u = site.layer("estation"); u.belt([(66, -77), (66, -72)])      # the end of the east road: coal and calcite into the net
for x, d, cx, ys in ((65, "E", 64, (-77, -75, -73)), (67, "W", 68, (-77,))):
    for y in ys: u.add("fast-inserter", x, y, d, **filters(["coal"]), **below("coal", 4000)); u.add("passive-provider-chest", cx, y)
for x, d, cx, ys in ((65, "E", 64, (-79, -81)), (67, "W", 68, (-79, -81))):
    for y in ys: u.add("fast-inserter", x, y, d, **filters(["calcite"]), **below("calcite", 4000)); u.add("passive-provider-chest", cx, y)
u.pole(65, -74); u.pole(67, -74); u.pole(67, -78); u.pole(65, -78); u.write()
v = site.layer("eroad2"); H = hopway(site, (66, -71), (61, 94), box=(40, -80, 140, 110)); print("  east road on", hoproad(v, H), sum(h[0] != "transport-belt" for h in H), H[-1])
v.write()
v = site.layer("estation2"); v.belt([(60, 94), (57, 94)])
for x in (58, 59, 61, 62):
    v.add("fast-inserter", x, 93, "S", **filters(["coal"]), **below("coal", 9000)); v.add("passive-provider-chest", x, 92)
for x in (58, 59): v.add("fast-inserter", x, 95, "N", **filters(["coal"]), **below("coal", 9000)); v.add("passive-provider-chest", x, 96)
v.add("fast-inserter", 61, 95, "N", **filters(["calcite"]), **below("calcite", 6000)); v.add("passive-provider-chest", 61, 96)
v.pole(60, 93); v.pole(60, 95); v.write()
bench("rail4", {z: ("rail", 1200) for z in "NESW"}, {"steel-plate": 60, "stone": 60, "iron-stick": 60}, near=(-30, 0), hand="fast-inserter")
bench("stick2", {"N": ("iron-stick", 800), "E": ("iron-stick", 800), "S": ("production-science-pack", 400), "W": ("production-science-pack", 400)}, {"iron-plate": 60, "rail": 120, "electric-furnace": 6, "productivity-module": 6}, near=(-30, 10))
q = site.layer("eport3"); a, b_ = spot(220, -288); print("  port", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, (231, -246), (a + 2, b_))); q.pole(a + 2, b_); q.write()
m = site.layer("emine2")      # the patch north of the first: coal on both lanes of a belt of its own
for y in (-306, -301): m.add("big-mining-drill", 230, y, "E"); m.add("big-mining-drill", 236, y, "W")
m.belt([(233, -308), (233, -297)]); print("   poles", polechain(m, (a + 2, b_), (226, -300))); m.pole(226, -300); m.pole(234, -298); m.pole(239, -303); m.write()
q = site.layer("eport4"); a, b_ = spot(137, -54); print("  port", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, (126, -61), (a + 2, b_))); q.pole(a + 2, b_); q.write()
v = site.layer("eroad3"); H = []      # drawn once by hopway from (233, -296) to (63, 99); kept as built, for new ground data moved the drawing off the real road
for r in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "eroad3.txt")):
    r = r.split()
    if r[0] == "e": H.append((r[2], *map(int, r[3].split(",")), r[4] if len(r) > 4 and r[4] in "NESW" else "N", next((k[3:] for k in r if k.startswith("ug=")), None)))
print("  second road", hoproad(v, H), sum(h[0] != "transport-belt" for h in H), H[-1]); v.write()
v = site.layer("estation3"); v.belt([(62, 99), (57, 99)])
for x in (58, 59, 61, 62):
    v.add("inserter", x, 98, "S", **filters(["coal"]), **below("coal", 9000)); v.add("passive-provider-chest", x, 97)
    v.add("inserter", x, 100, "N", **filters(["coal"]), **below("coal", 9000)); v.add("passive-provider-chest", x, 101)
v.pole(60, 98); v.pole(60, 100); v.write()
site.free(60, 55, 60, 55); v = site.layer("splice")      # the old calcite road is dry: the new one's calcite goes over to it, coal goes on
v.add("splitter", 60, 55, "S", filter="calcite", output_priority="left"); v.belt([(61, 56), (61, 57)]); v.add("underground-belt", 61, 58, "S", ug="in"); v.add("underground-belt", 61, 61, "S", ug="out"); v.write()
q = site.layer("eport5"); a, b_ = spot(145, -8); print("  port", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, (139, -54), (a + 2, b_))); q.pole(a + 2, b_); q.write()
q = site.layer("eport6"); a, b_ = spot(172, -132); print("  port6", a, b_); q.add("roboport", a, b_); print("   poles", polechain(q, (174, -179), (a + 2, b_))); q.pole(a + 2, b_); q.write()
site.free(16, 104, 42, 109); q = site.layer("plast2")      # four more plastic plants on the same gas, south-west of the first two
q.line("pipe", 39, 99, 40, 99); q.line("pipe", 39, 100, 39, 104); q.line("pipe", 19, 105, 39, 105)
for i, x in enumerate((20, 26, 32, 38)):
    k = 1 if i % 2 == 0 else -1; q.add("chemical-plant", x, 107, recipe="plastic-bar"); q.add("inserter", x + 2 * k, 107, "E" if k > 0 else "W"); q.add("inserter", x - 2 * k, 107, "E" if k > 0 else "W")
for x in (23, 35): q.add("requester-chest", x, 107, **requests({"coal": 200}))
for x in (17, 29, 41): q.add("passive-provider-chest", x, 107)
for x in (18, 22, 28, 34, 40): q.pole(x, 109)
q.pole(41, 104); q.write()
class Off:
    """a layer whose places are all moved by dx,dy"""
    def __init__(s, L, dx, dy): s.L, s.dx, s.dy, s.site = L, dx, dy, L.site
    def add(s, e, x, y, *a, **k): return s.L.add(e, x + s.dx, y + s.dy, *a, **k)
    def pole(s, x, y): return s.L.pole(x + s.dx, y + s.dy)
    def line(s, e, x0, y0, x1, y1): return s.L.line(e, x0 + s.dx, y0 + s.dy, x1 + s.dx, y1 + s.dy)
# the oil block again, 36 to the west and 37 to the south: three refineries, two heavy and two light crackers, a condenser; its gas goes to plast2
L4 = site.layer("oil4"); o = Off(L4, -36, 37); FI = "fast-inserter"; C = "chemical-plant"
o.add("roboport", 38, 92); o.pole(40, 90)
for x in (42, 50, 58):
    o.add("oil-refinery", x, 80, "S", recipe="coal-liquefaction"); o.add("inserter", x + 3, 79, "E"); o.add("requester-chest", x + 4, 79, **requests({"coal": 100}))
    o.add("pipe-to-ground", x + 2, 83, "N"); o.add("pipe-to-ground", x + 2, 85, "S"); o.pole(x + 3, 82); o.add("pipe", x + 1, 77)
    o.add("pipe-to-ground", x - 1, 74, "N"); o.add("pipe-to-ground", x - 1, 77, "S")
    o.line("pipe", x, 83, x, 84); o.add("pipe", x - 2, 83)
o.pole(39, 82)
o.line("pipe", 41, 73, 51, 73); o.add("pipe-to-ground", 52, 73, "W"); o.add("pipe-to-ground", 56, 73, "E"); o.add("pipe", 57, 73)
o.line("pipe", 43, 76, 59, 76); o.add("pipe-to-ground", 60, 76, "W"); o.add("pipe-to-ground", 62, 76, "E"); o.line("pipe", 63, 76, 63, 86); o.line("pipe", 61, 86, 62, 86)
for a, z in ((55, 49), (47, 41)): o.add("pipe-to-ground", a, 83, "E"); o.add("pipe-to-ground", z, 83, "W")
o.add("pipe", 39, 83); o.add("pipe-to-ground", 39, 84, "N"); o.add("pipe-to-ground", 39, 88, "S"); o.line("pipe", 39, 89, 41, 89); o.add("pipe-to-ground", 41, 90, "N"); o.add("pipe-to-ground", 41, 98, "S"); o.line("pipe", 41, 99, 42, 99)
for a, z in ((43, 45), (47, 49), (51, 57)): o.add("pipe-to-ground", a, 84, "W"); o.add("pipe-to-ground", z, 84, "E")
o.add("pipe", 46, 84); o.add("pipe-to-ground", 46, 85, "N"); o.add("pipe-to-ground", 46, 89, "S"); o.line("pipe", 46, 90, 46, 91)
o.line("pipe", 44, 86, 60, 86)
for x in (44, 50):
    o.add(C, x, 90, recipe="heavy-oil-cracking"); o.line("pipe", x + 1, 87, x + 1, 88)
    o.add(C, x, 96, recipe="light-oil-cracking"); o.line("pipe", x + 1, 93, x + 1, 94); o.add("pipe", x - 1, 98)
for y in (88, 94): o.add("pipe", 43, y); o.add("pipe-to-ground", 44, y, "W"); o.add("pipe-to-ground", 46, y, "E"); o.line("pipe", 47, y, 49, y); o.add("pipe", 42, y)
o.add("pipe-to-ground", 42, 89, "N"); o.add("pipe-to-ground", 42, 93, "S")
o.line("pipe", 43, 92, 51, 92); o.line("pipe", 43, 99, 49, 99)
o.add(C, 56, 90, recipe="steam-condensation"); o.add("pipe-to-ground", 50, 94, "W"); o.add("pipe-to-ground", 52, 94, "E"); o.line("pipe", 53, 94, 53, 92); o.line("pipe", 54, 92, 55, 92)
for q in ((47, 90), (47, 96), (53, 90), (59, 90)): o.pole(*q)
o.line("pipe", 55, 88, 59, 88); BX = dict(box=(-2, 60, 80, 142))
L4.add(C, 32, 121, recipe="acid-neutralisation"); L4.add("inserter", 34, 121, "E"); L4.add("requester-chest", 35, 121, **requests({"calcite": 50})); L4.pole(34, 122); L4.pole(29, 121)
print("   oil4 acid", pipehop(L4, (34, 77), (33, 119), **BX)); print("   oil4 heavy", pipehop(L4, (31, 87), (28, 118), **BX))
print("   oil4 steam", pipehop(L4, (31, 123), (24, 125), **BX), "steam2", pipehop(L4, (33, 123), (22, 110), **BX)); print("   oil4 gas", pipehop(L4, (18, 105), (2, 120), **BX))
print("   oil4 poles", polechain(L4, (18, 109), (9, 119))); L4.write()
q = site.layer("irontap")      # the iron foundry that stood against a full belt gives to the robots too
for x in (-38, -35): q.add("long-handed-inserter", x, -37, "N", **below("iron-plate", 9000)); q.add("passive-provider-chest", x, -35)
q.write()
site.free(-60, -37, -57, -37); q = site.layer("cabletap")      # a copper foundry that stood against a full belt casts cable for the robots (its recipe is set by hand)
for x in (-60, -59, -58): q.add("long-handed-inserter", x, -37, "N", **below("copper-cable", 9000)); q.add("passive-provider-chest", x, -35)
q.write()
q = site.layer("redtap")      # three red-circuit benches that stood against a full belt
for h, c, d in (((-60, -3), (-60, -2), "N"), ((-62, -10), (-63, -10), "E"), ((-60, -17), (-60, -18), "S")): q.add("inserter", *h, d, **below("advanced-circuit", 3000)); q.add("passive-provider-chest", *c)
q.write()
for n, at in (("brick3", (-10, 27)), ("brick4", (-10, 27))):
    x, y = slot(at); b = site.layer(n); b.furnaces(x, y, {z: ("stone", "stone-brick", 2000) for z in "NESW"}, {"stone": 100, "coal": 20}, ("stone-brick", "stone-brick"), chest="passive-provider-chest"); b.write(); print("   ", n, x, y)
# the great coal field (3.9 million) north of the east mine, on a belt that runs into the head of the second road
q = site.layer("eport7"); q.add("roboport", 255, -336); print("   port7", polechain(q, (220 + 2, -288), (257, -336))); q.pole(257, -336); q.write()
q = site.layer("eport8"); q.add("roboport", 260, -384); print("   port8", polechain(q, (257, -336), (262, -384))); q.pole(262, -384); q.write()
m = site.layer("emine3")
for y in (-424, -419, -414, -409): m.add("big-mining-drill", 265, y, "E"); m.add("big-mining-drill", 271, y, "W")
H = hopway(site, (268, -426), (233, -309), first=1, box=(225, -430, 290, -300)); print("   emine3 road", hoproad(m, H), sum(h[0] != "transport-belt" for h in H), H[-1])
print("   poles", polechain(m, (262, -384), (269, -404))); m.pole(269, -404)
for y in (-408, -416, -424): m.pole(262, y); m.pole(274, y)
m.write()
m = site.layer("emine4")      # four more on the field's east side, for the coal lane of the first road
for y in (-424, -419, -414, -409): m.add("big-mining-drill", 278, y, "E")
H = hopway(site, (281, -426), (234, -274), first=1, box=(225, -430, 290, -270)); print("   emine4 road", hoproad(m, H), sum(h[0] != "transport-belt" for h in H), H[-1]); m.write()
bench("circ3", {z: ("electronic-circuit", 4000) for z in "NESW"}, {"iron-plate": 200, "copper-cable": 600}, near=(-45, 0), hand="fast-inserter")
for n in ("eng3", "eng4"): bench(n, {z: ("engine-unit", 600) for z in "NESW"}, {"steel-plate": 40, "iron-gear-wheel": 40, "pipe": 80}, near=(-30, -10))
q = site.layer("cabletap2"); q.pole(-55, -42)      # three long hands took half of what it casts
for y in (-41, -40, -39, -38): q.add("fast-inserter", -55, y, "W", **below("copper-cable", 9000)); q.add("passive-provider-chest", -54, y)
q.write()
bench("pipe2", {"N": ("pipe", 1500), "S": ("pipe", 1500), "E": ("iron-gear-wheel", 1500), "W": ("pipe", 1500)}, {"iron-plate": 200}, near=(-25, -10))
q = site.layer("oil4calc")      # the steam plant's chest stands four cells out of every port's reach: a chest inside it and a long hand
q.add("requester-chest", 35, 116, **requests({"calcite": 100})); q.add("long-handed-inserter", 35, 118, "N"); q.add("steel-chest", 35, 120); q.add("inserter", 34, 120, "E"); q.pole(34, 118); q.write()
q = site.layer("oil4heavy"); q.add("pipe", 32, 87); q.write()      # the line began beside a pipe's buried end: joined to the open pipe next to it
site.free(111, -46, 115, -41); q = site.layer("acid5"); q.add("pumpjack", 114, -45, "N"); q.pole(116, -45); q.write()      # one more fresh geyser, 351 percent
site.free(-51, -235, -30, -231); q = site.layer("tung2")      # the first row of drills stands on nothing: it goes north and west onto what they did not reach
for x in (-48, -43, -38, -33): q.add("big-mining-drill", x, -240, "S"); q.belt([(x, -237), (x, -231)])
q.add("big-mining-drill", -58, -230, "E"); q.add("big-mining-drill", -58, -235, "E"); q.belt([(-55, -235), (-55, -230), (-51, -230)]); q.pole(-54, -232); q.write()
# the second acid field: eleven fresh geysers of 300 to 380 percent round 300,-10, a main of 180 cells home with a pump in its middle
BX = dict(box=(110, -90, 319, 40)); last = (139, -54)
for i, at in enumerate(((186, -60), (235, -55), (283, -30))):
    q = site.layer(f"aport{i + 1}"); a, b_ = spot(*at); q.add("roboport", a, b_); n = polechain(q, last, (a + 2, b_)); q.pole(a + 2, b_); last = (a + 2, b_); print("   aport", a, b_, n); q.write()
v = site.layer("acid6"); W11 = [((300, 9), "W"), ((302, -19), "W"), ((294, -19), "E"), ((305, -14), "W"), ((306, 8), "W"), ((306, -7), "W"), ((306, -28), "W"), ((286, -3), "E"), ((301, -29), "W"), ((304, -34), "W"), ((312, -5), "W")]
bad = ground(); ok11 = []
for (x, y), d in W11:
    if all((x + i, y + j) not in bad and (x + i, y + j) not in site.cells for i in (-1, 0, 1) for j in (-1, 0, 1)): v.add("pumpjack", x, y, d); ok11.append((x, y, (x - 2, y + 1) if d == "W" else (x + 2, y - 1)))
    else: print("    no room", x, y)
print("   wells", len(ok11), ok11); print("   298 blocked at", [y for y in range(-36, 12) if (298, y) in bad or (298, y) in site.cells])
v.line("pipe", 298, -36, 298, 2)
for x, y, o_ in ok11:
    if abs(o_[0] - 298) == 1: v.add("pipe", *o_); continue
    side = 299 if o_[0] > 298 else 297
    if o_ == (298, 10): side = 299
    for yy in sorted(range(-35, 2), key=lambda yy: abs(yy - o_[1])):
        if (side, yy) in site.cells or (side, yy) in bad: continue
        try: n = pipehop(v, o_, (side, yy), **BX); print("     well", x, y, "->", side, yy, n); break
        except SystemExit as e: print("      ", e)
v.add("pump", 200, -52, "W")
print("   main", pipehop(v, (297, -36), (201, -52), **BX), pipehop(v, (198, -52), (117, -47), **BX))
for (x, y), d in W11:
    P = [(x + i, y + j) for i in range(-4, 5) for j in range(-4, 5) if max(abs(i), abs(j)) >= 2 and (x + i, y + j) not in bad and (x + i, y + j) not in site.cells]
    P.sort(key=lambda c: math.dist(c, last)); c = P[0]; near_ = min([p for p in site.poles if p[1] > 270], key=lambda p: math.dist(p[1:3], c))
    if math.dist(near_[1:3], c) > 9: polechain(v, tuple(near_[1:3]), c)
    v.pole(*c)
P = (200, -54); c = min([p for p in site.poles if 150 < p[1] < 250], key=lambda p: math.dist(p[1:3], P)); polechain(v, tuple(c[1:3]), P); v.pole(*P)
v.write()
q = site.layer("acid6b")      # a well that faces west gives at its north-west, one that faces east at its south-east: two more pipes each
for (x, y), d in W11:
    for yy in (y, y - 1 if d == "W" else y + 1):
        c = (x - 2 if d == "W" else x + 2, yy)
        if c in site.cells: print("    ", c, site.cells[c])
        else: q.add("pipe", *c)
q.write()
q = site.layer("carb2")      # NOT USED: a foundry does not take the carbide recipe; it stood here and was taken up (its hands and pipes still stand)
q.add("foundry", 26, 98, "N", recipe="tungsten-carbide"); q.add("pipe", 25, 101); q.add("pipe", 27, 101)
for y in (97, 98): q.add("fast-inserter", 29, y, "E"); q.add("requester-chest", 30, y, **requests({"tungsten-ore": 200, "carbon": 100}))
q.add("fast-inserter", 26, 95, "S", **below("tungsten-carbide", 2000)); q.add("passive-provider-chest", 26, 94); print("    carb2", polechain(q, (28, 109), (29, 95))); q.pole(29, 95); q.write()
bench("advs5", {z: ("advanced-circuit", 600) for z in "NESW"}, {"electronic-circuit": 100, "plastic-bar": 100, "copper-cable": 200}, near=(-20, 30), hand="fast-inserter")
t = site.layer("eng3rd"); xs = []      # and as many more engines as the ground takes along the same steam
bad = ground()
for c_ in range(133, 190, 7):
    for x in (c_ - 2, c_ + 2):
        for dy in (-8, -3, 3, 8):
            if all((x + i, -66 + dy + j) not in bad and (x + i, -66 + dy + j) not in site.cells for i in (-1, 0, 1) for j in (-2, -1, 0, 1, 2)): xs.append((c_, x, dy))
print("   engines fit", len(xs), xs[:40], "row", [x for x in range(129, 190) if (x, -66) in bad or (x, -66) in site.cells])
row = set(range(129, 137)) | set(range(141, 153)) | set(range(154, 178)); fit = {(x, dy) for c_, x, dy in xs if x in row}
fit = {(x, dy) for x, dy in fit if abs(dy) == 3 or (x, 3 if dy > 0 else -3) in fit}; polecols = {}
t.line("pipe", 129, -66, 135, -66); t.add("pipe-to-ground", 136, -66, "W"); t.add("pipe-to-ground", 141, -66, "E"); t.line("pipe", 142, -66, 151, -66); t.add("pipe-to-ground", 152, -66, "W"); t.add("pipe-to-ground", 154, -66, "E"); t.line("pipe", 155, -66, 177, -66)
last_ = (126, -61); n = 0
for c_ in range(133, 182, 7):
    E_ = [(x, dy) for x, dy in fit if abs(x - c_) == 2]
    for x, dy in E_: t.add("steam-engine", x, -66 + dy); n += 1
for c_ in range(133, 182, 7):
    for sgn in (5, -5):
        if any(abs(x - c_) == 2 and dy * sgn > 0 for x, dy in fit):
            p = (c_, -66 + sgn)
            if p in bad or p in site.cells: print("     no pole at", p, bad and p in bad, site.cells.get(p)); continue
            print("     pole", p, polechain(t, last_, p)); t.pole(*p); last_ = p
print("   engines", n); t.write()
q = site.layer("charge"); k = 0      # three hundred carriers stood in line to charge: fourteen more ports in the core, for their sockets
for at in ((-50, -45), (-48, -22), (-30, -10), (-20, -30), (-50, 30), (-55, 50), (-30, 40), (-10, 30), (-5, 5), (-15, 55), (-5, 75), (10, -50), (35, 75), (-60, -70)):
    try: a, b_ = spot(*at)
    except Exception as e: print("    no spot", at, e); continue
    P = min(site.poles, key=lambda p: math.dist(p[1:3], (a + 2, b_)))
    q.add("roboport", a, b_); c = next((c for c in ((a + 2, b_), (a + 2, b_ - 1), (a - 3, b_), (a, b_ + 2), (a, b_ - 3)) if c not in site.cells and c not in bad), None)
    if not c: print("    no pole", a, b_); continue
    if math.dist(P[1:3], c) > 9: polechain(q, tuple(P[1:3]), c)
    q.pole(*c); k += 1; print("    port", at, "->", a, b_, c)
q.write()
h = site.layer("qchip3")      # four more processing-unit makers in a ring of acid off the new steam plant's pipe
hub(h, 16, 97, {"electronic-circuit": 400, "advanced-circuit": 60}, {z: ("assembling-machine-2", "processing-unit", 1000) for z in "NWES"}, hand="fast-inserter")
h.line("pipe", 21, 102, 21, 92); h.line("pipe", 20, 92, 11, 92); h.line("pipe", 11, 93, 11, 102); h.line("pipe", 12, 102, 16, 102)
print("    qchip3 poles", polechain(h, (29, 95), (18, 95) if 0 else (22, 95))); h.pole(22, 95); h.write()
q = site.layer("iron3")      # a third iron works by the lava: the melter's stone goes straight over the edge, two casters give to the robots
q.add("foundry", -24, -81, "S", recipe="molten-iron-from-lava")
for y in (-82, -81, -80): q.add("fast-inserter", -27, y, "E")
q.add("fast-inserter", -21, -81, "E"); q.add("requester-chest", -20, -81, **requests({"calcite": 100})); q.pole(-23, -72); q.pole(-17, -72); q.pole(-20, -65); q.pole(-21, -79); q.pole(-27, -83)
q.line("pipe", -24, -71, -16, -71)
for x in (-23, -17): q.add("foundry", x, -68, "S", recipe="casting-iron")
for x in (-23, -22, -18, -17): q.add("fast-inserter", x, -65, "N", **below("iron-plate", 6000)); q.add("passive-provider-chest", x, -64)
q.line("pipe", -32, -62, -30, -62); q.add("pipe-to-ground", -29, -62, "W"); q.add("pipe-to-ground", -19, -62, "E"); q.line("pipe", -18, -62, -15, -62); q.add("pipe", -15, -63); q.add("pipe-to-ground", -15, -64, "S"); q.add("pipe-to-ground", -15, -74); q.line("pipe", -15, -75, -15, -77); q.line("pipe", -16, -77, -18, -77)
q.line("pipe", -23, -78, -20, -78); q.add("pipe", -20, -77); q.add("pipe-to-ground", -20, -76, "N"); q.add("pipe-to-ground", -20, -72, "S")      # the iron dives under two small cliffs
print("    iron3 lava on", pipehop(q, (-17, -78), (-23, -84), box=(-34, -90, 5, -54))); q.write()
t = site.layer("eng4th"); n = 0      # engines on the second oil block's own steam plant, which stood full
t.line("pipe", 26, 126, 26, 130); t.line("pipe", 20, 131, 46, 131); last_ = (23, 127) if (23, 127) in site.cells else (29, 121)
for c_ in (22, 30, 37, 44):
    got = 0
    for x in (c_ - 2, c_ + 2):
        for y in (128, 134):
            if all((x + i, y + j) not in bad and (x + i, y + j) not in site.cells for i in (-1, 0, 1) for j in range(-2, 3)): t.add("steam-engine", x, y); got += 1
    n += got
    for p in ((c_, 129), (c_, 133)):
        if p in bad or p in site.cells: print("     no pole", p, site.cells.get(p)); continue
        if math.dist(last_, p) > 9: polechain(t, last_, p)
        t.pole(*p); last_ = p
print("   engines 4th", n); t.write()
t = site.layer("eng5th"); n = 0      # forty more on the plain to the west, with two steam plants of their own
for x in (-18, -12): t.add("chemical-plant", x, 108, recipe="acid-neutralisation")
t.add("requester-chest", -15, 108, **requests({"calcite": 300})); t.add("fast-inserter", -16, 108, "E"); t.add("fast-inserter", -14, 108, "W")
t.line("pipe", -19, 106, -11, 106); t.line("pipe", -19, 110, -11, 110); t.line("pipe", -17, 111, -17, 121); t.line("pipe", -37, 122, -4, 122)
for c_ in (-35, -28, -21, -13, -6):
    for x in (c_ - 2, c_ + 2):
        for y in (114, 119, 125, 130): t.add("steam-engine", x, y); n += 1
last_ = None
for c_ in (-6, -13, -21, -28, -35):
    for y in (117, 127):
        if last_ and math.dist(last_, (c_, y)) > 9: polechain(t, last_, (c_, y))
        t.pole(c_, y); last_ = (c_, y)
polechain(t, (-13, 117), (-15, 109)); t.pole(-15, 109)
print("   eng5 power", polechain(t, (3, 127), (-6, 127))); print("   eng5 acid", pipehop(t, (10, 97), (-10, 106), box=(-40, 80, 30, 135))); print("   engines 5th", n); t.write()
for n, at in (("advs6", (-60, 44)), ("advs7", (20, 60))): bench(n, {z: ("advanced-circuit", 600) for z in "NESW"}, {"electronic-circuit": 100, "plastic-bar": 100, "copper-cable": 200}, near=at, hand="fast-inserter")
q = site.layer("link7"); P = min((p for p in site.poles if p[1:3] not in ((18, -10), (22, -6))), key=lambda p: math.dist(p[1:3], (18, -10))); print("   link7 from", P[1:3], polechain(q, tuple(P[1:3]), (18, -10))); q.pole(18, -10) if (18, -10) not in site.cells else None
q.write()
q = site.layer("stonesink")      # the east copper melter stood on its stone, its belt was full: carriers take the rest to the lava, while the store is full
for y in (-48, -44):
    if (-13, y) not in site.cells and (-11, y) not in site.cells: q.add("long-handed-inserter", -13, y, "W"); q.add("passive-provider-chest", -11, y)
for y in (-74, -73): q.add("fast-inserter", -30, y, "W", connect_to_logistic_network="true", logistic_condition=J({"comparator": ">", "constant": 2600, "first_signal": {"name": "stone", "type": "item"}})); q.add("requester-chest", -31, y, **requests({"stone": 800}))
print("    sink", polechain(q, (-29, -69), (-30, -72))); q.pole(-30, -72); q.write()
bench("circ4", {z: ("electronic-circuit", 4000) for z in "NESW"}, {"iron-plate": 200, "copper-cable": 600}, near=(-50, -28), hand="fast-inserter")
q = site.layer("cabletap3")      # the east cable foundry stood against two full benches: six hands give the rest to the robots
for hx, hy, cx, cy, d in ((18, -53, 18, -52, "N"), (22, -53, 22, -52, "N"), (17, -54, 16, -54, "E"), (17, -58, 16, -58, "E"), (23, -54, 24, -54, "W"), (23, -58, 24, -58, "W")): q.add("fast-inserter", hx, hy, d, **below("copper-cable", 9000)); q.add("passive-provider-chest", cx, cy)
q.write()
q = site.layer("cable4")      # a fourth cable foundry, on the west end of the copper melter's pipe; no speed modules: 5 MW are free at night
q.add("foundry", -70, -40, "S", recipe="casting-copper-cable"); q.line("pipe", -71, -43, -66, -43); q.pole(-67, -37); q.pole(-73, -40)
for y in (-42, -41, -39, -38): q.add("fast-inserter", -73, y, "E", **below("copper-cable", 9000)); q.add("passive-provider-chest", -74, y)
q.write()
t = site.layer("eng6th"); n = 0      # the two plants of eng5th could feed two hundred engines and had forty: more to the west on the same steam
bad = ground(); free_ = lambda c: c not in bad and c not in site.cells
def engfits(x, y): return all(free_((x + i, y + j)) for i in (-1, 0, 1) for j in range(-2, 3))
t.line("pipe", -58, 122, -38, 122)
for c_ in (-42, -49, -56):
    for x in (c_ - 2, c_ + 2):
        for ys in ((119, 114, 109, 104), (125, 130, 135)):
            for y in ys:
                if not engfits(x, y): break
                t.add("steam-engine", x, y); n += 1
    for y in (117, 127, 107, 135):
        if free_((c_, y)): t.pole(c_, y)
print("   engines 6th", n); t.write()
q = site.layer("eport9"); q.add("roboport", -35, 108); q.pole(-38, 107); q.write()      # the west engines' last four stood just outside every port's reach
