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
def flower(l, x, y, ins="inserter", asm=A1, sides="ESWN", chest=RQ, out=PP, recipes={}, limits={}, **req):
    """One requester in the middle, an assembler on each side, their goods in two provider chests at opposite corners."""
    l.put(chest, x, y, **ask(**req)) if req else l.put(chest, x, y)
    R = lambda s: dict(recipe=recipes[s]) if s in recipes else {}
    W = lambda s: when(recipes[s], "<", limits[s]) if s in limits else {}
    if "E" in sides: l.put(ins, x + 1, y, "W"); l.put(asm, x + 3, y, **R("E")); l.put("inserter", x + 3, y + 2, "N", **W("E"))
    if "S" in sides: l.put(ins, x, y + 1, "N"); l.put(asm, x, y + 3, **R("S")); l.put("inserter", x + 2, y + 3, "W", **W("S"))
    if "W" in sides: l.put(ins, x - 1, y, "E"); l.put(asm, x - 3, y, **R("W")); l.put("inserter", x - 3, y - 2, "S", **W("W"))
    if "N" in sides: l.put(ins, x, y - 1, "S"); l.put(asm, x, y - 3, **R("N")); l.put("inserter", x - 2, y - 3, "E", **W("N"))
    if out and set(sides) & set("ES"): l.put(out, x + 3, y + 3)
    if out and set(sides) & set("WN"): l.put(out, x - 3, y - 3)
def smelter_head(l, y0, ore):
    """Ore on the far lane, fuel on the near one, both out of one requester; belts for seven columns."""
    l.put(RQ, 67, y0 - 2, **ask(**{ore: 100, "coal": 30, "wood": 40})); l.put("fast-inserter", 67, y0 - 1, "N", **filt(ore)); l.put("inserter", 66, y0 - 2, "E", **notfilt(ore))
    l.belt((67, y0), (51, y0)); l.belt((65, y0 - 2), (65, y0 - 1), last="S")
    for y in (y0 - 5, y0 + 5): l.belt((63, y), (49, y)); l.put("fast-inserter", 48, y, "E"); l.put(SC, 47, y)
def smelter_cols(l, y0, xs, kind="stone-furnace"):
    for x in xs:
        l.put("inserter", x, y0 - 1, "S"); l.put(kind, x, y0 - 2); l.put("inserter", x, y0 - 4, "S")
        l.put("inserter", x, y0 + 1, "N"); l.put(kind, x, y0 + 3); l.put("inserter", x, y0 + 4, "N")

# ---- stage 1a: smelters, the gear and circuit bench
l = Lay("s1a")
smelter_head(l, 84, "iron-ore"); smelter_cols(l, 84, (63, 61, 59)); smelter_head(l, 117, "copper-ore"); smelter_cols(l, 117, (63, 61))
l.poles(); l.save()
l = Lay("int"); x, y = 50, 95      # the one bench everything else lives on: gears, cable into circuits
l.put(RQ, x, y, **ask(iron_plate=100, copper_plate=60, stone=50))
l.put("fast-inserter", x - 1, y, "E"); l.put(A1, x - 3, y, recipe="stone-furnace"); l.put("inserter", x - 3, y + 2, "N", **when("iron-gear-wheel", "<", 200)); l.put(PP, x - 3, y + 3)
l.put("fast-inserter", x + 1, y, "W"); l.put(A1, x + 3, y, recipe="copper-cable"); l.put("inserter", x + 2, y + 2, "N")
l.put("long-handed-inserter", x, y + 2, "N"); l.put(A1, x + 1, y + 4, recipe="electronic-circuit"); l.put("inserter", x + 3, y + 4, "W", **when("electronic-circuit", "<", 200)); l.put(PP, x + 4, y + 4)
l.poles(); l.save()
# ---- labs: one requester, the packs handed from lab to lab
l = Lay("labs1"); x, y = 58, 76
l.put(RQ, x, y, **ask(automation_science_pack=10)); l.put("inserter", x + 1, y, "W"); l.put("lab", x + 3, y); l.put("inserter", x - 1, y, "E"); l.put("lab", x - 3, y); l.poles(); l.save()
l = Lay("labs2"); l.put("inserter", x + 5, y, "W"); l.put("lab", x + 7, y); l.put("inserter", x - 5, y, "E"); l.put("lab", x - 7, y); l.poles(); l.save()
# ---- benches
l = Lay("f1"); flower(l, 60, 95, recipes=dict(E="assembling-machine-1", S="inserter", W="transport-belt", N="stone-furnace"), limits=dict(E=6, S=40, W=150, N=10), iron_plate=50, iron_gear_wheel=30, electronic_circuit=20, stone=20); l.poles(); l.save()
l = Lay("red"); flower(l, 50, 105, recipes={s: "automation-science-pack" for s in "ESWN"}, copper_plate=20, iron_gear_wheel=20); l.poles(); l.save()
l = Lay("green"); flower(l, 60, 105, recipes={s: "logistic-science-pack" for s in "ESWN"}, inserter=20, transport_belt=20); l.poles(); l.save()
