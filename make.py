"""Draws every stage in order (each drawing knows what stands before it) into out/. Run: python make.py"""
from lay import *
first_pass()
A1 = "assembling-machine-1"
# ---- the kit
for x, y in [(70, 107), (74, 107), (78, 107), (70, 111), (74, 111), (78, 111)]:
    for c in cells("solar-panel", x, y): WORLD[c] = ("kit", "solar-panel", x, y)
    CONS.append((frozenset(cells("solar-panel", x, y)), "solar-panel"))
for x, y in [(83, 107), (83, 111)]:
    for c in cells("accumulator", x, y): WORLD[c] = ("kit", "accumulator", x, y)
for x, y in [(70, 103), (72, 106), (76, 106), (72, 110), (76, 110), (83, 105), (83, 109)]: POLES.append((x, y, "medium-electric-pole")); WORLD[(x, y)] = ("kit", "pole", x, y)
for x, y in [(64, 100), (65, 100), (66, 100), (64, 101), (65, 101), (66, 101)]: WORLD[(x, y)] = ("kit", "chest", x, y)
for c in cells("roboport", 70, 100): WORLD[c] = ("kit", "roboport", 70, 100)
CONS.append((frozenset(cells("roboport", 70, 100)), "roboport"))
WORLD[(30, 120)] = ("kit", "well", 30, 120)
# ---- the plant
adopt(os.path.join(OUT, "plant.fkp"), "plant")
p = Lay("plantpoles"); p.poles(); p.save()

PP, SC, RQ = "passive-provider-chest", "storage-chest", "requester-chest"
def flower(l, x, y, ins="inserter", asm=A1, sides="ESWN", chest=RQ, out=PP, out2=None, recipes={}, limits={}, **req):
    """One requester in the middle, an assembler on each side, their goods in two provider chests at opposite corners."""
    l.put(chest, x, y, **ask(**req)) if req else l.put(chest, x, y)
    R = lambda s: dict(recipe=recipes[s]) if s in recipes else {}
    W = lambda s: when(recipes[s], "<", limits[s]) if s in limits else {}
    if "E" in sides: l.put(ins, x + 1, y, "W"); l.put(asm, x + 3, y, **R("E")); l.put("inserter", x + 3, y + 2, "N", **W("E"))
    if "S" in sides: l.put(ins, x, y + 1, "N"); l.put(asm, x, y + 3, **R("S")); l.put("inserter", x + 2, y + 3, "W", **W("S"))
    if "W" in sides: l.put(ins, x - 1, y, "E"); l.put(asm, x - 3, y, **R("W")); l.put("inserter", x - 3, y - 2, "S", **W("W"))
    if "N" in sides: l.put(ins, x, y - 1, "S"); l.put(asm, x, y - 3, **R("N")); l.put("inserter", x - 2, y - 3, "E", **W("N"))
    if out and set(sides) & set("ES"): l.put(out, x + 3, y + 3)
    if out and set(sides) & set("WN"): l.put(out2 or out, x - 3, y - 3)
FUELS = ("coal", "wood", "spoilage", "carbon", "rocket-fuel")
def smelter_head(l, y0, **req):
    """What is smelted on the far lane, fuel on the near one, both out of one requester; belts for seven columns."""
    l.put(RQ, 67, y0 - 2, **ask(**req)); l.put("fast-inserter", 67, y0 - 1, "N", **notfilt(*FUELS)); l.put("inserter", 66, y0 - 2, "E", **filt(*FUELS))
    l.belt((67, y0), (57, y0)); l.belt((65, y0 - 2), (65, y0 - 1), last="S")
    for y in (y0 - 5, y0 + 5): l.belt((63, y), (49, y)); l.put("fast-inserter", 48, y, "E"); l.put(SC, 47, y)
def smelter_cols(l, y0, xs, kind="stone-furnace"):
    for x in xs:
        l.put("inserter", x, y0 - 1, "S"); l.put(kind, x, y0 - 2); l.put("inserter", x, y0 - 4, "S")
        l.put("inserter", x, y0 + 1, "N"); l.put(kind, x, y0 + 3); l.put("inserter", x, y0 + 4, "N")

# ---- stage 1a: smelters, the gear and circuit bench
l = Lay("s1a")
smelter_head(l, 84, iron_ore=100, coal=30, wood=40, spoilage=100); smelter_cols(l, 84, (63, 61, 59)); smelter_head(l, 117, copper_ore=100, coal=20, wood=20); smelter_cols(l, 117, (63, 61))
l.poles(); l.save()
l = Lay("int"); x, y = 50, 95      # the one bench everything else lives on: gears, cable into circuits
l.put(RQ, x, y, **ask(iron_plate=100, copper_plate=60, stone=50))
l.put("fast-inserter", x - 1, y, "E"); l.put(A1, x - 3, y, recipe="stone-furnace"); l.put("inserter", x - 3, y + 2, "N", **when("iron-gear-wheel", "<", 200)); l.put(PP, x - 3, y + 3)
l.put("fast-inserter", x + 1, y, "W"); l.put(A1, x + 3, y, recipe="copper-cable"); l.put("inserter", x + 2, y + 2, "N")
l.put("long-handed-inserter", x, y + 2, "N"); l.put(A1, x + 1, y + 4, recipe="electronic-circuit"); l.put("inserter", x + 3, y + 4, "W", **when("electronic-circuit", "<", 200)); l.put(PP, x + 4, y + 4)
l.poles(); l.save()
for n, a in (("w_open", {}), ("w_gear", when("iron-gear-wheel", "<", 200))): l = Lay(n); l.put("inserter", 47, 97, "N", over=True, **a); l.save()
for n, a in (("s_open", {}), ("s_circ", when("electronic-circuit", "<", 200))): l = Lay(n); l.put("inserter", 53, 99, "W", over=True, **a); l.save()
# ---- labs: one requester, the packs handed from lab to lab
l = Lay("labs1"); x, y = 58, 76
l.put(RQ, x, y, **ask(automation_science_pack=10, logistic_science_pack=10)); l.put("inserter", x + 1, y, "W"); l.put("lab", x + 3, y); l.put("inserter", x - 1, y, "E"); l.put("lab", x - 3, y); l.poles(); l.save()
l = Lay("labs2"); l.put("inserter", x + 5, y, "W"); l.put("lab", x + 7, y); l.put("inserter", x - 5, y, "E"); l.put("lab", x - 7, y); l.poles(); l.save()
# ---- benches
l = Lay("f1"); flower(l, 60, 95, recipes=dict(E="assembling-machine-1", S="inserter", W="transport-belt", N="lab"), limits=dict(E=6, S=60, W=150, N=2), iron_plate=50, iron_gear_wheel=30, electronic_circuit=30, transport_belt=8); l.poles(); l.save()
l = Lay("red"); flower(l, 50, 105, recipes={s: "automation-science-pack" for s in "ESWN"}, limits={s: 60 for s in "ESWN"}, copper_plate=20, iron_gear_wheel=20); l.poles(); l.save()
l = Lay("green"); flower(l, 60, 105, recipes={s: "logistic-science-pack" for s in "ESWN"}, limits={s: 60 for s in "ESWN"}, inserter=20, transport_belt=20); l.poles(); l.save()
l = Lay("f2"); flower(l, 75, 119, recipes=dict(E="gun-turret", S="firearm-magazine", W="landfill", N="iron-chest"), limits=dict(E=4, S=40, W=8, N=14), iron_plate=80, iron_gear_wheel=30, copper_plate=30, stone=150); l.poles(); l.save()
l = Lay("s2b"); smelter_cols(l, 117, (59, 57)); l.poles(); l.save()

# ---- the living part, on the plateau's west: fruit belt, ring of bioflux and nutrients, bacteria under it
IC = "iron-chest"      # what no robot needs to see
BC, FI, IN, LI = "biochamber", "fast-inserter", "inserter", "long-handed-inserter"
l = Lay("portw"); l.put("roboport", 27, 89); l.poles(); l.save()
def fruit_works(l, x, F, pulp="biochamber"):
    """Yumako and jellynut into one bioflux chamber between them: x..x+10, the fruit belt at F, the ring at F+6."""
    for cx, r, seed in ((x + 1, "yumako-processing", "yumako-seed"), (x + 5, "bioflux", None), (x + 9, "jellynut-processing", "jellynut-seed")):
        l.put(pulp if seed else BC, cx, F + 3, recipe=r)
        l.put(LI, cx + 1, F + 1, "S", **filt(*([seed] if seed else []), "spoilage")); l.put(SC, cx + 1, F - 1, **ask(**{seed or 'spoilage': 1}))
        l.put(IN, cx - 1, F + 5, "S", **filt("nutrients"))
        if seed: l.put(FI, cx - 1, F + 1, "N", **filt("yumako" if seed == "yumako-seed" else "jellynut"))
    for i in (F + 2, F + 4): l.put(FI, x + 3, i, "W", **filt("yumako-mash")); l.put(FI, x + 7, i, "E", **filt("jelly"))
    for i in (5, 6): l.put(FI, x + i, F + 5, "N", **filt("bioflux"))
def ore_chamber(l, x, R, metal):
    """Bacteria on bioflux: x the chamber's middle, R the ring's row above it; the ore belt runs east at R+6."""
    l.put(BC, x, R + 3, recipe=f"{metal}-bacteria-cultivation"); l.put(IN, x - 1, R + 1, "N", **filt("bioflux", "nutrients"), **when("bioflux", ">", 20))
    l.put(IN, x - 1, R + 5, "N", **filt(f"{metal}-bacteria", f"{metal}-ore", "spoilage")); l.put(IN, x + 1, R + 5, "S", **filt(f"{metal}-bacteria"))
def smelter_v(l, x, y0, rows, first=0, kind="stone-furnace", belts=True):
    """A smelter running south: ore and fuel come down column x, plates go up the columns x-5 and x+5 into a chest each. Rows `first`..`rows` are drawn."""
    for i in range(first, rows):
        y = y0 + 2 * i
        l.put(IN, x - 1, y, "E"); l.put(kind, x - 2, y + 1); l.put(IN, x - 4, y, "E"); l.put(IN, x + 1, y, "W"); l.put(kind, x + 3, y + 1); l.put(IN, x + 4, y, "W")
    e = y0 + 2 * rows - 1; s = y0 + 2 * first - 1
    if first == 0: s = y0 - 1; [(l.put(FI, x + k, y0 - 2, "S"), l.put(SC, x + k, y0 - 3)) for k in (-5, 5)]
    if first: l.belt((x, s + 1), (x, e))
    for k in (-5, 5): l.belt((x + k, e), (x + k, s if first == 0 else s + 1), last="N")
def seeder(l, x, y, side, fruit, pulp, metal):
    """Bacteria out of nothing but fruit: a chest, one assembler to pulp it, one that breeds a tenth of it; onto the ore belt at y."""
    l.put(IN, x, y + 1, "S", **filt(f"{metal}-bacteria", f"{metal}-ore")); l.put(A1, x, y + 3, recipe=f"{metal}-bacteria"); l.put(IN, x, y + 5, "S", **filt(pulp)); l.put(A1, x, y + 7, recipe=f"{fruit}-processing"); l.put(IN, x, y + 9, "S", **filt(fruit)); l.put(IC, x, y + 10)
    d = "E" if side < 0 else "W"
    l.put(IN, x + 2 * side, y + 3, d, **filt("spoilage")); l.put(IC, x + 3 * side, y + 3); l.put(IN, x + 2 * side, y + 7, d, **filt("spoilage", f"{fruit}-seed")); l.put(IC, x + 3 * side, y + 7)
F, B, R = 66, 72, 78
l = Lay("bio1")
l.put(RQ, 30, F - 2, **ask(yumako=100, jellynut=60)); l.put(FI, 30, F - 1, "N", **filt("yumako")); l.put(FI, 29, F - 2, "E", **filt("jellynut"))
l.belt((30, F), (4, F)); l.belt((28, F - 2), (28, F - 1), last="S"); l.put(IN, 3, F, "E", **filt("spoilage")); l.put(SC, 2, F, **ask(spoilage=1))
l.belt((4, B), (36, B), (36, R), (4, R), (4, B + 1), last="N")
fruit_works(l, 17, F, pulp=A1)
l.put(BC, 8, 75, recipe="nutrients-from-bioflux"); l.put(IN, 7, 73, "N", **filt("bioflux", "nutrients")); l.put(FI, 9, 73, "S", **filt("nutrients")); l.put(IN, 8, 77, "N", **filt("spoilage"))
# spoilage off the ring into a chest, one assembler turns it back into nutrients: also how the ring is started (spoilage carried into that chest)
l.put(FI, 3, 75, "E", **filt("spoilage")); l.put(IC, 2, 75); l.put(IN, 2, 76, "N"); l.put(A1, 1, 78, recipe="nutrients-from-spoilage"); l.put(IN, 3, 78, "W", **filt("nutrients", "spoilage"))
l.poles(); l.split("bf", BC, 22, 69); l.split("nb", BC, 8, 75); l.save()
l = Lay("water1")      # from the plant's pipe, north round everything, into the ring from above
for y in range(82, 61, -1): l.put("pipe", 86, y)
for x in range(85, 15, -1): l.put("pipe", x, 62)
for y in (63, 64): l.put("pipe", 16, y)
l.put("pipe-to-ground", 16, 65, "N"); l.put("pipe-to-ground", 16, 73, "S"); l.save()
l = Lay("eggs")      # breeder at 17,75: its eggs go round a short belt back to itself, into a chest while fewer than three lie in stock, and into the packs
l.put(BC, 17, 75, recipe="pentapod-egg"); l.put(FI, 17, 73, "N", **filt("nutrients")); l.put(FI, 17, 77, "S", **filt("nutrients")); l.put(IN, 18, 77, "N", **filt("spoilage"))
l.put(FI, 19, 75, "W", **filt("pentapod-egg")); l.put(IN, 19, 76, "E", **filt("pentapod-egg")); l.belt((20, 75), (20, 76), (23, 76))
l.put(IN, 22, 75, "S", **filt("pentapod-egg"), **when("pentapod-egg", "<", 3)); l.put(SC, 22, 74, **ask(pentapod_egg=1)); l.poles(); l.save()
l = Lay("agri"); l.put(BC, 26, 75, recipe="agricultural-science-pack"); l.put(IN, 24, 76, "W", **filt("pentapod-egg")); l.put(FI, 26, 73, "N", **filt("bioflux", "nutrients"), **when("bioflux", ">", 40))
l.put(IN, 28, 75, "W", **filt("agricultural-science-pack", "spoilage")); l.put(SC, 29, 75); l.poles(); l.save()
l = Lay("ironline")      # ore and bacteria east, north past the labs and into the first smelter's head
l.belt((20, 84), (39, 84), (39, 72), (70, 72), (70, 86), (66, 86), (66, 85)); seeder(l, 20, 84, 1, "jellynut", "jelly", "iron"); l.poles(); l.save()
l = Lay("copperline")      # copper leaves by robots: one chest that gives everything away
l.belt((4, 84), (16, 84)); l.put(IN, 17, 84, "W"); l.put("active-provider-chest", 18, 84); seeder(l, 4, 84, -1, "yumako", "yumako-mash", "copper"); l.poles(); l.save()
for i, x in enumerate((22, 26)): l = Lay(f"iron{i + 1}"); ore_chamber(l, x, R, "iron"); l.poles(); l.save()
for i, x in enumerate((6, 10, 14)): l = Lay(f"copper{i + 1}"); ore_chamber(l, x, R, "copper"); l.poles(); l.save()
l = Lay("guard"); l.put("gun-turret", 34, 76); l.put("gun-turret", 13, 76); l.save()      # eggs that are left lying hatch
l = Lay("tap"); l.put(IN, 31, 77, "S", **filt("nutrients"), **when("nutrients", "<", 25)); l.put(SC, 31, 76, **ask(nutrients=1)); l.poles(); l.save()      # a few nutrients off the ring for the bench that makes chambers
l = Lay("nbloop"); l.put(FI, 10, 74, "W", **filt("nutrients")); l.belt((11, 74), (11, 76)); l.put(FI, 10, 75, "E", **filt("nutrients")); l.put(IN, 11, 77, "N", **filt("spoilage")); l.poles(); l.save()      # the nutrient chamber feeds itself first
l = Lay("pulp"); l.put(BC, 18, 69, over=True, recipe="yumako-processing"); l.put(BC, 26, 69, over=True, recipe="jellynut-processing"); l.save()      # half again as much out of every fruit, seeds too
l = Lay("reserve"); l.put(FI, 10, 71, "S", **filt("bioflux"), **when("bioflux", "<", 100)); l.put(SC, 10, 70, **ask(bioflux=1)); l.poles(); l.save()      # just behind the nutrient chamber's own hand: what lies here says that it has enough, and everything that only spends looks at it
l = Lay("gates"); [l.put(FI, 17, y, d, over=True, **filt("nutrients"), **when("nutrients", ">", 12)) for y, d in ((73, "N"), (77, "S"))]; l.save()      # the breeder gets nutrients once the makers of bioflux have theirs
l = Lay("open"); l.put(SC, 2, 75, over=True, **ask(spoilage=1)); l.put(IN, 2, 76, "N", over=True, **when("spoilage", ">", 800)); l.save()      # the ring's rejects are fuel for the smelters; the machine that makes nutrients of them only restarts a dead ring
# ---- the farms
AT = "agricultural-tower"
l = Lay("farmy")      # yumako at 147,120: a port half way, a chest its robots empty, a chest for seeds
l.put("roboport", 120, 125)
for q in ((85, 117), (93, 118), (101, 120), (109, 122), (115, 126), (122, 125), (127, 128), (135, 128), (141, 122), (145, 119)): l.put("medium-electric-pole", *q)
l.put(AT, 147, 120); l.put(FI, 145, 120, "E"); l.put(SC, 144, 120, **ask(yumako=1)); l.put(IN, 145, 121, "W"); l.put(IC, 144, 121); l.save()
l = Lay("farmj")      # jellynut at 270,-103, on six panels of its own; the spider brings seeds and fetches fruit
l.put(AT, 270, -103); l.put(FI, 268, -103, "E"); l.put(IC, 267, -103); l.put(IN, 268, -102, "E"); l.put(IC, 267, -102); l.put(IN, 272, -103, "E"); l.put(IC, 273, -103)
for q in ((268, -104), (265, -108), (265, -113), (258, -115), (271, -101)): l.put("medium-electric-pole", *q)
for q in ((256, -117), (256, -114), (260, -117), (260, -114), (263, -114), (267, -112)): l.put("solar-panel", *q)
l.save()
l = Lay("labs3")      # two more at the west end of the row
for q in (49, 45): l.put("inserter", q, 76, "E"); l.put("lab", q - 2, 76)
l.poles(); l.save()
l = Lay("oil"); l.put("pumpjack", 30, 120, "N"); l.poles(); l.save()
# ---- fruit by belt, rocket fuel, more smelting
l = Lay("ybelt")      # yumako from the tower's south side to the fruit belt; the side entry at 41,66 puts it all on the south lane, jelly keeps the north one
l.put(FI, 147, 122, "N"); l.belt((147, 123), (147, 125), (146, 125)); l.put("underground-belt", 145, 125, "W", ug="in"); l.put("underground-belt", 140, 125, "W", ug="out"); l.belt((139, 125), (136, 125), (136, 131), (101, 131), (101, 125), (41, 125), (41, 74)); l.put("underground-belt", 41, 73, "N", ug="in"); l.put("underground-belt", 41, 71, "N", ug="out"); l.belt((41, 70), (41, 67)); l.belt((42, 66), (31, 66)); l.poles(); l.save()
l = Lay("rf")      # rocket fuel from jelly beside the pulper: 100 MJ apiece for the furnaces
l.put(BC, 30, 69, recipe="rocket-fuel-from-jelly"); l.put(FI, 28, 69, "W", **filt("jelly"), **when("jellynut", ">", 200)); l.put(IN, 30, 71, "S", **filt("bioflux", "nutrients"), **when("bioflux", ">", 20)); l.put(IN, 32, 69, "W", **filt("rocket-fuel", "spoilage"), **when("rocket-fuel", "<", 30)); l.put(SC, 33, 69, **ask(rocket_fuel=1))
l.put("pipe-to-ground", 31, 63, "N"); l.put("pipe-to-ground", 31, 67, "S"); l.poles(); l.save()
l = Lay("icf"); l.put(IC, 2, 66, over=True); l.save()
l = Lay("s1c"); l.belt((56, 84), (50, 84)); smelter_cols(l, 84, (57, 55, 53, 51)); l.poles(); l.save()
l = Lay("twice"); [l.put(IN, x, R + 5, "N", **filt("iron-bacteria", "iron-ore", "spoilage")) for x in (22, 26)]; l.save()      # a second hand out of each iron chamber
l = Lay("sink"); l.put(A1, 36, 81, recipe="nutrients-from-spoilage"); [l.put(IN, 38, y, "E", **filt("spoilage")) for y in (80, 81)]; l.put(IN, 35, 79, "S", **filt("nutrients", "spoilage")); l.poles(); l.save()      # the chambers' spoilage comes off the ore belt; ten of it make one nutrient for the ring
# ---- stage 7: stone, plastic, sulfur, blue packs
ED = "electric-mining-drill"
l = Lay("mine")      # six drills on the stone north of the base, a belt south; one hand into a chest for the robots (bricks further down the belt later)
for y in (-3, 0, 3): l.put(ED, 43, y, "E"); l.put(ED, 47, y, "W")
l.belt((45, -4), (45, 60)); l.put(FI, 46, 60, "W", **when("stone", "<", 1500)); l.put(SC, 47, 60, **ask(stone=1))
for y in range(6, 60, 8): l.put("medium-electric-pole", 44, y)
for q in ((46, 68), (45, -5), (49, 2), (41, -1), (49, -2), (41, 5)): l.put("medium-electric-pole", *q)
l.put("roboport", 57, 58); l.poles(); l.save()
l = Lay("chem1")      # one chamber beside the yumako pulper, turn about bioplastic and biosulfur (the plan changes its recipe by what is short)
l.put("medium-electric-pole", 16, 71); l.put("medium-electric-pole", 16, 67); l.put("medium-electric-pole", 12, 70)
l.put(BC, 14, 69, recipe="bioplastic"); l.put(FI, 16, 69, "E", **filt("yumako-mash"), **when("plastic-bar", "<", 600)); l.put(IN, 14, 71, "S", **filt("bioflux", "nutrients"), **when("bioflux", ">", 20)); l.put(IN, 15, 71, "S", **filt("spoilage"), **when("sulfur", "<", 300))
l.put(IN, 12, 69, "E", **filt("plastic-bar", "sulfur", "spoilage")); l.put(SC, 11, 69, **ask(plastic_bar=1)); l.poles(); l.split("bp", BC, 14, 69); l.save()
l = Lay("rfs"); l.put(IN, 32, 69, "W", over=True, **filt("rocket-fuel"), **when("rocket-fuel", "<", 200)); l.put(IN, 32, 70, "W", **filt("spoilage")); l.put(IC, 33, 70); l.save()      # rocket fuel to 200, and the rot out whatever the stock
l = Lay("f12")      # the first two benches turned to engines, pipe and blue packs: their hands look at other goods now
for x, y, s, n, k in ((63, 97, "N", "engine-unit", 60), (58, 92, "E", "engine-unit", 60), (78, 121, "N", "chemical-science-pack", 100), (77, 122, "W", "chemical-science-pack", 100), (73, 116, "E", "pipe", 100), (72, 117, "S", "landfill", 20), (47, 103, "S", "advanced-circuit", 200), (48, 102, "E", "advanced-circuit", 200), (57, 103, "S", "copper-cable", 400)): l.put(IN, x, y, s, over=True, **when(n, "<", k))
l.save()

# ---- stage 8: circuits on a second bench, steel beside the iron plates, a second hand at the copper chamber
l = Lay("c2"); x, y = 33, 101      # like the first bench, with both cable makers feeding a circuit maker each
l.put(RQ, x, y, **ask(iron_plate=100, copper_plate=200)); l.put(FI, x - 1, y, "E", **filt("copper-plate")); l.put(FI, x + 1, y, "W", **filt("copper-plate"))
l.put(A1, x - 3, y, recipe="copper-cable"); l.put(A1, x + 3, y, recipe="copper-cable"); l.put(FI, x + 2, y + 2, "N"); l.put(FI, x - 2, y - 2, "S")
l.put(LI, x, y + 2, "N", **filt("iron-plate")); l.put(LI, x, y - 2, "S", **filt("iron-plate")); l.put(A1, x + 1, y + 4, recipe="electronic-circuit"); l.put(A1, x - 1, y - 4, recipe="electronic-circuit")
l.put(IN, x + 3, y + 4, "W", **when("electronic-circuit", "<", 1000)); l.put(SC, x + 4, y + 4, **ask(electronic_circuit=1)); l.put(IN, x - 3, y - 4, "E", **when("electronic-circuit", "<", 1000)); l.put(SC, x - 4, y - 4, **ask(electronic_circuit=1)); l.poles(); l.save()
l = Lay("steel")      # iron plates off the belt to the chest, steel back onto it; fuel is carried in (a rocket fuel lasts eighteen minutes)
for q in (49, 51, 53, 55): l.put("stone-furnace", q, 92); l.put(IN, q, 90, "N", **filt("iron-plate"), **when("steel-plate", "<", 1500)); l.put(IN, q - 1, 90, "S")
l.poles(); l.save()
l = Lay("s8a"); l.put(IC, 23, 65, over=True); l.put(IN, 6, 83, "N", **filt("copper-bacteria", "copper-ore", "spoilage")); l.put(FI, 52, 97, "N", over=True); l.save()
l = Lay("s2r"); [l.put("stone-furnace", q, r, over=True) for q in (63, 61, 59, 57) for r in (115, 120)]; l.belt((66, 117), (57, 117), over=True); l.save()      # the copper smelter again, free of the iron the steel left in it
l = Lay("f2b"); l.put(IN, 72, 117, "S", over=True, **when("chemical-science-pack", "<", 200)); l.save()
l = Lay("s8b"); l.put(FI, 2, 76, "N", over=True, **when("spoilage", ">", 800)); l.put(FI, 48, 79, "E", over=True, **filt("iron-plate"), **when("iron-plate", "<", 4000)); l.put(FI, 48, 89, "E", over=True, **filt("iron-plate"), **when("iron-plate", "<", 4000))
l.put(IN, 49, 88, "S", **filt("steel-plate")); l.put(PP, 49, 87); l.poles(); l.save()      # iron rides the south lane, steel the north one: each has its own hand at the end, so a store full of iron does not stop the steel

# ---- stage 9: what a rocket silo is made of
A2, CP = "assembling-machine-2", "chemical-plant"
l = Lay("conc")      # stone off the end of the mine's belt, bricks, concrete with ore off the ore belt; water from the main at y 62
l.put("underground-belt", 45, 61, "S", ug="in"); l.put("underground-belt", 45, 63, "S", ug="out"); l.belt((45, 64), (45, 65)); l.put(FI, 46, 64, "W"); l.put("stone-furnace", 48, 65); l.put(IN, 47, 66, "N"); l.put(A2, 48, 68, "E", recipe="concrete")
l.put(LI, 48, 70, "S", **filt("iron-ore")); [l.put("pipe", 50, q) for q in range(63, 69)]; l.put(IN, 46, 69, "E", **when("concrete", "<", 2000)); l.put(SC, 45, 69, **ask(concrete=1)); l.poles(); l.save()
l = Lay("yard"); x, y = 64, 55      # processing units on two sides, their acid from a plant on the third, light structures on the fourth
l.put(RQ, x, y, **ask(electronic_circuit=100, advanced_circuit=20, iron_plate=20, sulfur=20, copper_plate=100, steel_plate=20, plastic_bar=30))
l.put(IN, x - 1, y, "E", **filt("iron-plate", "sulfur")); l.put(CP, x - 3, y, "S", recipe="sulfuric-acid")
l.put(FI, x, y - 1, "S", **filt("electronic-circuit", "advanced-circuit")); l.put(A2, x, y - 3, "N", recipe="processing-unit"); l.put(FI, x + 1, y, "W", **filt("electronic-circuit", "advanced-circuit")); l.put(A2, x + 3, y, "N", recipe="processing-unit")
l.put(FI, x, y + 1, "N", **filt("copper-plate", "steel-plate", "plastic-bar")); l.put(A2, x, y + 3, recipe="low-density-structure")
l.put(IN, x - 2, y - 3, "E", **when("processing-unit", "<", 500)); l.put(SC, x - 3, y - 3, **ask(processing_unit=1)); l.put(IN, x + 3, y + 2, "N", **when("processing-unit", "<", 500)); l.put(SC, x + 3, y + 3, **ask(processing_unit=1)); l.put(IN, x + 2, y + 4, "W", **when("low-density-structure", "<", 450)); l.put(SC, x + 3, y + 4, **ask(low_density_structure=1))
for q in ((x - 2, y + 2), (x - 4, y + 2)): l.put("pipe", *q)      # water and the plant's two mouths, looking south
[l.put("pipe", x - 2, q) for q in range(y + 3, 62)]
l.put("pipe", x - 2, y - 2); l.put("pipe", x - 3, y - 2); [l.put("pipe", x - 4, q) for q in range(y - 2, y - 6, -1)]; [l.put("pipe", q, y - 5) for q in range(x - 3, x + 4)]; l.put("pipe", x + 3, y - 4); l.put("pipe", x + 3, y - 3); l.put("pipe", x + 3, y - 2); l.poles(); l.save()
l = Lay("lube"); l.put(BC, 30, 69, "S", over=True, recipe="biolubricant"); l.put("pipe-to-ground", 29, 67, "S"); l.put("pipe-to-ground", 29, 61, "N"); [l.put("pipe", q, 60) for q in range(29, 42)]; l.put("pipe", 35, 59); l.put("pipe", 41, 59)
l.put(FI, 28, 69, "W", over=True, **filt("jelly"), **when("jellynut", ">", 100)); l.save()
l = Lay("ee"); x, y = 38, 57
l.put(RQ, x, y, **ask(engine_unit=20, electronic_circuit=40)); l.put(IN, x - 1, y, "E"); l.put(A2, x - 3, y, "S", recipe="electric-engine-unit"); l.put(IN, x + 1, y, "W"); l.put(A2, x + 3, y, "S", recipe="electric-engine-unit")
for q in (x - 3, x + 3): l.put(IN, q, y - 2, "S", **when("electric-engine-unit", "<", 300)); l.put(SC, q, y - 3, **ask(electric_engine_unit=1))
l.poles(); l.save()
l = Lay("silo"); x, y = 70, 42
l.put("rocket-silo", x, y, recipe="rocket-part"); l.put(RQ, x - 6, y, **ask(processing_unit=10, low_density_structure=10, rocket_fuel=10)); l.put(FI, x - 5, y, "W"); l.poles(); l.save()
l = Lay("cells"); l.put(IC, 76, 77, over=True); l.save()      # the reactor's hand (it feeds one cell when the core is under 650 degrees) takes from a plain chest; the request chest is wanted elsewhere
l = Lay("s8c"); l.put(FI, 3, 66, "E", over=True, **filt("spoilage")); l.put(FI, 17, 84, "W", over=True, **when("copper-ore", "<", 500)); [l.put(FI, 48, q, "E", over=True, **when("copper-plate", "<", 3000)) for q in (112, 122)]; l.save()      # an ordinary hand here held all copper to 0.8 a second

l = Lay("s8d"); l.put(IN, 50, 84, "E", over=True, **filt("spoilage")); l.put(IC, 49, 84); l.put(IN, 18, 87, "E", **filt("spoilage")); l.put(IC, 17, 87)      # what rots on the ore belt goes at its end (rocket fuel in the furnaces, so nobody burns it there); a second chest for the seeder's rot
l.put(IN, 32, 69, "W", over=True, **filt("rocket-fuel"), **when("rocket-fuel", "<", 450)); l.poles(); l.save()

l = Lay("ytap"); l.put(IN, 42, 112, "W", **filt("yumako"), **when("yumako", "<", 60)); l.belt((43, 112), (45, 112)); l.put(IN, 46, 112, "W"); l.poles(); l.save()      # a little yumako off the belt into the store: the copper seeder is fed by robots

l = Lay("burn")      # two heating towers: the ring's rejects burn before the stores choke on them; and one press works whatever fruit nobody wants, for its SEEDS (unprocessed fruit rots and the farm runs out of trees), its jelly burns
l.put("heating-tower", -1, 74); l.put(IN, 1, 75, "E", **filt("spoilage"), **when("spoilage", ">", 5000))
l.put(A2, 33, 64, recipe="jellynut-processing"); l.put(IN, 31, 64, "W", **filt("jellynut"), **when("jellynut", ">", 40))
l.put(FI, 35, 64, "W", **filt("jelly", "spoilage")); l.put(SC, 36, 64, **ask(spoilage=1)); l.put(FI, 37, 64, "W"); l.put("heating-tower", 39, 64); l.put(IN, 35, 63, "W", **filt("jellynut-seed")); l.put(SC, 36, 63, **ask(jellynut_seed=1)); l.poles(); l.save()
l = Lay("packs")      # five hundred and more of each pack laid by for logistic-system, before the benches' request chests go to the silo's workshops
for x, y, s, n in ((53, 107, "N", "automation"), (52, 108, "W", "automation"), (63, 107, "N", "logistic"), (62, 108, "W", "logistic"), (58, 102, "E", "logistic"), (78, 121, "N", "chemical"), (77, 122, "W", "chemical"), (72, 117, "S", "chemical")): l.put(IN, x, y, s, over=True, **when(f"{n}-science-pack", "<", 540))
l.save()
l = Lay("smelt")      # copper melted beside its own chambers: the ore belt turns south past seven furnaces, robots fetch only plates, from a chest beside the circuit bench
l.belt((16, 84), (16, 110), over=True); l.put(FI, 16, 111, "N", **filt("spoilage")); l.put(SC, 16, 112, **ask(spoilage=1)); l.belt((21, 97), (21, 112), (32, 112))      # ore and spoilage leave the belt at one tile: a tile past the last furnace would hold ore for ever
l.put(FI, 33, 112, "W"); l.put(SC, 34, 112, **ask(copper_plate=1))
for q in range(98, 111, 2): l.put("stone-furnace", 19, q); l.put(IN, 17, q, "W", **filt("copper-ore")); l.put(IN, 20, q, "W", **when("copper-plate", "<", 3000))
l.poles(); l.save()
l = Lay("rotc"); l.put(SC, 36, 64, over=True, **ask(spoilage=1)); l.save()
l = Lay("cabrq"); l.put(RQ, 60, 105, over=True, **ask(copper_plate=200)); l.save()      # the cable machine at 57,105 lives on this chest; advanced circuits stop without it
l = Lay("steel2"); l.put(IN, 47, 92, "E"); l.put(SC, 46, 92, **ask(steel_plate=1)); l.poles(); l.save()      # the westmost steel furnace had its hand over another hand and never gave anything
l = Lay("found")      # platform foundations: plates to cable to foundations, one requester for both
l.put(RQ, 50, 49, **ask(copper_plate=100, steel_plate=100)); l.put(IN, 50, 48, "S", **filt("copper-plate")); l.put(A2, 49, 46, recipe="copper-cable"); l.put(FI, 51, 46, "W"); l.put(A2, 53, 46, recipe="space-platform-foundation")
l.put(IN, 51, 49, "W", **filt("steel-plate"), **when("space-platform-foundation", "<", 300)); l.put(IC, 52, 49, bar=2); l.put(IN, 52, 48, "S"); l.put(IN, 55, 46, "W", **when("space-platform-foundation", "<", 300)); l.put(SC, 56, 46, **ask(space_platform_foundation=1)); l.poles(); l.save()
l = Lay("pad"); l.put("cargo-landing-pad", 38, 46); l.save()
l = Lay("rq2"); l.put(RQ, 75, 119, over=True, **ask(iron_plate=30, engine_unit=12, advanced_circuit=18, sulfur=8)); l.put(RQ, 58, 76, over=True, **ask(automation_science_pack=40, logistic_science_pack=40, chemical_science_pack=40, space_science_pack=40)); l.save()      # chests made after logistic-system
l = Lay("eerq"); l.put(RQ, 38, 57, over=True, **ask(engine_unit=20, electronic_circuit=40)); l.save()      # the electric engines' chest again
l = Lay("heat"); l.put("heating-tower", 80, 73); l.put(IN, 78, 73, "E"); l.put(RQ, 77, 73, **ask(rocket_fuel=100)); l.put("medium-electric-pole", 78, 74); l.save()      # rocket fuel heats the reactor's core (nine cells were left at 61 h); lua/heatwire.lua ties the hand to the core's temperature
l = Lay("batt"); l.put("chemical-plant", 63, 48, "S", recipe="battery"); l.put(RQ, 66, 48, **ask(iron_plate=20, copper_plate=20)); l.put(IN, 65, 48, "W"); l.put(IN, 63, 46, "N", **when("battery", "<", 150)); l.put("active-provider-chest", 63, 45); l.save()      # batteries on the processors' acid pipe
l = Lay("labrq"); l.put(RQ, 58, 76, over=True, **ask(automation_science_pack=20, logistic_science_pack=20, chemical_science_pack=20, space_science_pack=20)); l.save()

# ---- in orbit: the starter pack's hub on ten by ten tiles (hub -4..3); everything hands in and out of the hub. Keep this last, it clears the map
for q in (WORLD, WET, CLIFF, POLES, CONS): q.clear()
MP, EF = "medium-electric-pole", "electric-furnace"
def side(l, kind, c, din, dout, hin, hout, *goods, d=None, hk=IN, **a):
    """A machine beside the hub with a hand in (only its goods) and a hand out."""
    l.put(kind, *c, d, **a); l.put(hk, *hin, din, **filt(*goods)); l.put(IN, *hout, dout)
POLES = lambda *P: [l.put(MP, *q) for q in P]
ring = {(q, r) for q in range(-5, 5) for r in range(-5, 5) if not (-4 <= q <= 3 and -4 <= r <= 3)}
STG, seen = [], set(ring)
def nocol(l): l.rows = [r for r in l.rows if " asteroid-collector " not in r]      # a paste would pave their open row; supply.lua orders the collectors itself
def stage(first=()):
    """The cells a platform stage adds; the collectors' front row stays open space."""
    C = (set(WORLD) | set(first)) - seen - {(q, -8) for q in (-4, -3, -2, 1, 2, 3)}; seen.update(C); STG.append(sorted(C, key=lambda c: abs(c[0]) + abs(c[1])))
l = Lay("orbg")      # guns first: magazines made beside the hub, four guns fed out of it
side(l, A2, (-7, 1), "E", "W", (-5, 0), (-5, 1), "iron-plate", hk=FI, recipe="firearm-magazine")
for q, h, s in (((6, 4), (4, 3), "W"), ((-6, 4), (-5, 3), "E"), ((0, -6), (0, -5), "S"), ((1, 6), (1, 4), "N")): l.put("gun-turret", *q); l.put(IN, *h, s, **filt("firearm-magazine"))
l.put("solar-panel", -6, 7); POLES((-5, 2), (-2, 4), (4, 4), (-1, -5), (-5, -1)); l.save(); stage(ring); STG[0] = sorted(ring, key=lambda c: abs(c[0]) + abs(c[1])) + STG[0]
l = Lay("orba")      # science: one collector, a crusher for coal and one for ice, the pack assembler
l.put("asteroid-collector", -3, -7, "N"); l.put(IN, -3, -5, "N")
side(l, "crusher", (6, -3), "W", "E", (4, -4), (4, -3), "carbonic-asteroid-chunk", d="E", recipe="carbonic-asteroid-crushing"); side(l, "crusher", (6, -1), "W", "E", (4, -2), (4, -1), "oxide-asteroid-chunk", d="E", recipe="oxide-asteroid-crushing")
side(l, A2, (-7, -3), "E", "W", (-5, -3), (-5, -2), "ice", "carbon", "iron-plate", recipe="space-science-pack")
l.put("solar-panel", 3, 6); POLES((4, 0), (4, -5)); nocol(l); l.save(); stage()
l = Lay("orbb")      # metal to plates
l.put("asteroid-collector", 2, -7, "N"); l.put(IN, 2, -5, "N"); side(l, "crusher", (6, 2), "W", "E", (4, 1), (4, 2), "metallic-asteroid-chunk", d="E", recipe="metallic-asteroid-crushing")
side(l, EF, (-3, 6), "N", "S", (-4, 4), (-3, 4), "iron-ore"); l.put("solar-panel", 6, 7); nocol(l); l.save(); stage()
l = Lay("orbc")      # power for all of it
for q in (-4, 0, 3, 7): l.put("solar-panel", q, 10 if q in (-4, 7) else 9)
POLES((-2, 9), (5, 9)); l.save(); stage()
l = Lay("orbd")      # the engine: ice to water, water with carbon to fuel and with iron ore to oxidizer, one thruster; ship.lua has the hub lay ice, carbon and ore into the plants
l.put(CP, 0, 13, recipe="ice-melting"); [l.put("pipe", q, 15) for q in range(-5, 4)]
l.put(CP, -4, 17, recipe="thruster-oxidizer"); [l.put("pipe", q, 19) for q in (-5, -4, -3)]; l.put(CP, 4, 17, recipe="thruster-fuel"); [l.put("pipe", q, 19) for q in (3, 2)]
l.put("thruster", 0, 19); POLES((-2, 13), (2, 13)); l.save(); stage({(-2, 10), (-2, 11), (-1, 11), (0, 11), (1, 11), (-2, 12), (2, 12), (-2, 14), (2, 14), (-2, 16), (-1, 16), (0, 16), (1, 16)})
l = Lay("orbe")      # guns for the voyage, most of them forward; ship.lua has the hub lay rounds into them
for q in ((-6, -6), (6, -6), (-8, -6), (8, -6), (0, -8), (-10, -6), (10, -6), (-9, 0), (9, 0), (9, 6)): l.put("gun-turret", *q)
l.save(); stage({(q, r) for q in (-5, -6, 4, 5, 6, 7) for r in (-5,)} | {(8, -1), (8, 0), (8, 5), (8, 6), (8, 7)})
L = "local STG={" + ",".join("{" + ",".join("{%d,%d}" % c for c in C) + "}" for C in STG) + "}\n"
s = open(os.path.join(HERE, "supply.lua.in")).read(); open(os.path.join(HERE, "lua", "supply.lua"), "w").write(L + s)
