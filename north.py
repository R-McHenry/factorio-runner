"""The north: oil, steel, engines, red circuits, blue packs, the rocket's goods. Imported by design.py's World after the home stages are drawn."""
from design import *
import design as D
AM = AM1; STORE = "passive-provider-chest"; RC, PL, SU, ST = "advanced-circuit", "plastic-bar", "sulfur", "steel-plate"
def tap(x, y, frm, item, n, kind="inserter"):
    """A hand that keeps n of an item in a chest the robots reach."""
    dx, dy = DV[frm]; w.hand(x, y, frm, kind, filt=item, cond=(item, n)); w.add(STORE, x - dx, y - dy)
def cell(name, x, y, d=0, **a): return w.add(name, x, y, d, **a)
def ptg(x0, y0, x1, y1):
    """A pair of undergrounds between two cells on a line, both ends open away from each other."""
    d = E if x1 > x0 else W if x1 < x0 else S if y1 > y0 else N
    w.add("pipe-to-ground", x0, y0, (d + 2) % 4); w.add("pipe-to-ground", x1, y1, d)
def pp(*cells): [w.add("pipe", *c) for c in cells]
# ---------------------------------------------------------------- oil: three wells, two refineries
w.begin("wells")
for x in (6, 11, 16): w.mid("pumpjack", x, -10, N)
pp((7, -12)); ptg(8, -12, 10, -12); pp((11, -12), (12, -12)); ptg(13, -12, 16, -12); pp((17, -12)); ptg(18, -12, 20, -12); pp((21, -12), (21, -13), (21, -14), (11, -13), (11, -14))
w.begin("refine")
for x in (10, 20): w.mid("oil-refinery", x, -17, N, recipe="basic-oil-processing")
w.begin("gas")                                                 # gas y=-23, up x=12 to the header y=-30, west to x=6, north
pp(*[(12, y) for y in range(-20, -31, -1)]); ptg(13, -23, 21, -23); pp(*[(22, y) for y in range(-20, -24, -1)])
ptg(11, -30, 7, -30); pp((6, -30)); ptg(6, -31, 6, -40); ptg(6, -41, 6, -48); pp((6, -49), (7, -49), (8, -49)); ptg(6, -50, 6, -53); pp((6, -54), (7, -54), (7, -53)); ptg(8, -53, 10, -53); pp((11, -53), (11, -54))
w.begin("water")
pp((-6, -46), (-6, -47)); ptg(-5, -47, -3, -47); ptg(-2, -47, 8, -47)
w.begin("crack")                                               # advanced oil: heavy to light, light to gas; water y=-13 and y=-24
pp((9, -14), (9, -13)); ptg(10, -13, 18, -13); pp((19, -13), (19, -14))
ptg(-5, -24, 5, -24); ptg(6, -24, 8, -24); pp((9, -24), (9, -25)); ptg(10, -24, 15, -24); pp((16, -24), (16, -25)); ptg(17, -24, 25, -24); pp((26, -24), (26, -25))
ptg(5, -13, -5, -13); ptg(8, -13, 6, -13)
pp((8, -20), (8, -21), (7, -21), *[(7, y) for y in range(-22, -26, -1)]); ptg(9, -21, 17, -21); pp((18, -20), (18, -21))
pp((10, -20), (10, -21), (10, -22)); ptg(11, -22, 13, -22); pp(*[(14, y) for y in range(-22, -26, -1)]); ptg(15, -22, 19, -22); pp((20, -20), (20, -21), (20, -22)); ptg(21, -22, 23, -22); pp(*[(24, y) for y in range(-22, -26, -1)])
w.mid("chemical-plant", 8, -27, S, recipe="heavy-oil-cracking"); [w.mid("chemical-plant", x, -27, S, recipe="light-oil-cracking") for x in (15, 25)]
pp((9, -29), (10, -29)); ptg(10, -28, 10, -23)
ptg(13, -30, 15, -30); pp((16, -29), (16, -30)); ptg(17, -30, 25, -30); pp((26, -29), (26, -30))
w.begin("lube"); ptg(19, -21, 28, -21); ptg(29, -21, 32, -21); pp(*[(33, y) for y in range(-21, -26, -1)]); w.mid("chemical-plant", 32, -27, S, recipe="lubricant")
pp((33, -29), (33, -30), *[(x, -31) for x in range(33, 40)])
for x in (33, 39): w.mid(AM2, x, -33, S, recipe="electric-engine-unit")
w.req(36, -33, engine_unit=8, electronic_circuit=16); w.hand(35, -33, E); w.hand(37, -33, W); w.hand(31, -33, E); w.add(STORE, 30, -33); w.hand(41, -33, W); w.add(STORE, 42, -33)
w.begin("fuel"); ptg(25, -22, 34, -22); ptg(35, -22, 38, -22); pp(*[(39, y) for y in range(-22, -26, -1)]); ptg(40, -22, 41, -22); pp(*[(42, y) for y in range(-22, -26, -1)])
w.mid("chemical-plant", 38, -27, S, recipe="solid-fuel-from-light-oil"); w.hand(40, -27, W, FAST); w.mid(AM2, 42, -27, S, recipe="rocket-fuel"); w.hand(44, -27, W); w.add(STORE, 45, -27)
# ---------------------------------------------------------------- trunks
w.begin("trunks")
w.add("splitter", 3, -13, N); w.run([(3, -14), (3, -64), (46, -64)]); w.run([(4, -14), (4, -37)]); w.add("splitter", 4, -38, N)
w.run([(4, -39), (4, -46), (10, -46), (10, -45)]); w.run([(1, -13), (1, -65), (46, -65)])
w.run([(5, -39), (40, -39), (40, -42)]); 
SMALLP[0] = True; w.begin("coal3"); drills("coal", 50, 41, 3, vertical=False); SMALLP[0] = False
w.run([(41, 50), (76, 50), (76, -36), (12, -36)]); w.add("splitter", 11, -37, W)
w.run([(10, -37), (10, -43)]); w.run([(10, -36), (7, -36), (7, -52), (14, -52)])
# ---------------------------------------------------------------- steel, then engines on the same two belts
SY = -44
w.begin("steel"); w.run([(10, SY), (38, SY)]); w.run([(12, SY + 1), (38, SY + 1)]); w.tunnel(39, SY + 1, E, 2); smelter(E, 11, SY, 4)
w.begin("port4"); w.add("roboport", 46, -34)
w.begin("engines"); w.run([(40, -43), (40, SY), (92, SY)]); w.run([(47, SY + 1), (92, SY + 1)]); w.run([(42, -37), (94, -37), (94, -50), (46, -50)])
for k in range(13):
    c = 43 + 4 * k; e = k % 2; r = "engine-unit" if e else (G_ if k % 4 == 0 else "pipe")
    for y, near, lo, sd in ((-47, SY + 1 - 2, S, 1), (-40, SY + 2, N, -1)):
        w.mid(AM1, c, y, 0, recipe=r)
        if sd > 0: w.hand(c, SY - 1, S, LONG if e else "inserter", filt=ST if e else F_)
        else: w.hand(c, SY + 2, N, "inserter" if e else LONG, filt=ST if e else F_)
        if e: w.hand(c - 2, y, W); w.hand(c + 2, y, E); w.hand(c, -49 if sd > 0 else -38, S if sd > 0 else N)
# ---------------------------------------------------------------- circuits: cables and boards on copper (y=-65) and iron (y=-64)
def cab(x, y, top, m=AM1): w.add(AM1, x, y, 0, recipe="copper-cable"); w.hand(x + 1, -66 if top else -63, S if top else N, FAST if top else LONG, filt=U_); (m == AM2) and w.hand(x, -66 if top else -63, S if top else N, FAST if top else LONG, filt=U_)
def brd(x, y, top, m=AM1):
    w.add(AM1, x, y, 0, recipe=C_); w.hand(x, -66 if top else -63, S if top else N, LONG if top else FAST, filt=F_)
    for yy in (y, y + 1): w.hand(x - 1, yy, W, FAST if m == AM2 else "inserter"); w.hand(x + 3, yy, E, FAST if m == AM2 else "inserter")
    w.hand(x + 1, -70 if top else -59, S if top else N, FAST)
w.begin("ec")
[cab(x, -62, 0, AM2) for x in (8, 16, 24, 28, 31, 34, 40)]; [brd(x, -62, 0, AM2) for x in (12, 20)]
[w.hand(x + i, -59, N, LONG) for x in (28, 31, 34, 40) for i in (0, 2)]
w.run([(8, -58), (44, -58)]); w.run([(44, -57), (16, -57)]); tap(44, -59, S, C_, 60)      # circuits for the mall too
w.begin("plastic")
for x in (9, 13): w.mid("chemical-plant", x, -55, W if x == 9 else W, recipe="plastic-bar"); w.hand(x, -57, S, FAST); w.hand(x, -53, S)
w.begin("sulfur"); w.mid("chemical-plant", 10, -48, W, recipe="sulfur"); w.hand(10, -50, S)
w.begin("rc"); w.run([(10, -51), (91, -51)])
for k in range(9): x = 16 + 3 * k; w.add(AM1, x, -55, 0, recipe=RC); w.hand(x, -56, N); w.hand(x + 1, -56, N, LONG, filt=(C_, PL)); w.hand(x + 1, -52, N)
w.begin("rctap"); tap(45, -52, S, RC, 25)       # for modules and processing units, once the first blue study is paid
w.begin("blue"); w.run([(46, -57), (96, -57), (96, 34), (38, 34)])
for k in range(15): x = 46 + 3 * k; w.add(AM1, x, -55, 0, recipe="chemical-science-pack"); w.hand(x, -52, S, filt=(RC, SU)); w.hand(x + 1, -52, S, LONG); w.hand(x + 1, -56, S)
w.begin("port5"); w.add("roboport", 50, -70)
w.begin("red2"); w.run([(47, -64), (94, -64)]); w.run([(47, -65), (94, -65)])      # eight more red benches; their packs ride on the blue belt's free lane
for x in (48, 60, 72, 84):
    w.add(AM1, x + 4, -62, 0, recipe=G_); w.hand(x + 5, -63, N, filt=F_); w.hand(x + 3, -61, E); w.hand(x + 7, -61, W)
    for r in (x, x + 8): w.add(AM1, r, -62, 0, recipe="automation-science-pack"); w.hand(r + 1, -63, N, LONG, filt=U_); w.hand(r + 1, -59, N, LONG)
# ---------------------------------------------------------------- processing units
w.begin("ec2"); [cab(x, -69, 1, AM2) for x in (8, 16, 24, 32)]; [brd(x, -69, 1, AM2) for x in (12, 20, 28)]; w.run([(12, -71), (44, -71)])
w.begin("pu")
for x in (35, 41): w.mid(AM2, x, -74, N, recipe="processing-unit"); w.hand(x, -72, S, FAST)
w.req(38, -74, advanced_circuit=12); w.hand(37, -74, E); w.hand(39, -74, W)
w.hand(33, -74, E); w.add(STORE, 32, -74); w.hand(43, -74, W); w.add(STORE, 44, -74)
pp((35, -76), *[(x, -77) for x in range(35, 42)], (41, -76))
w.mid("chemical-plant", 30, -77, W, recipe="sulfuric-acid"); pp((32, -76), (33, -76), (34, -76)); w.hand(30, -75, S); w.add("iron-chest", 30, -74)
w.anc("offshore-pump", -10, -57, W); pp((-9, -57)); ptg(-8, -57, -6, -57); pp((-5, -57)); ptg(-5, -58, -5, -62); ptg(-5, -63, -5, -72); ptg(-5, -73, -5, -75); pp((-5, -76)); ptg(-4, -76, 6, -76); ptg(7, -76, 17, -76); ptg(18, -76, 28, -76)
# ---------------------------------------------------------------- what the robots may take
w.begin("taps0"); w.run([(42, SY + 1), (46, SY + 1)]); tap(45, -42, N, ST, 400)
w.begin("taps")
tap(49, -42, N, ST, 500); tap(53, -42, N, ST, 500); tap(45, -66, S, U_, 200); tap(45, -63, N, F_, 100); tap(45, -58, W, PL, 200); tap(45, -71, W, C_, 200); tap(45, -50, E, "engine-unit", 60); tap(36, -50, N, SU, 60); tap(-25, 64, W, "iron-ore", 120); tap(63, 3, N, U_, 300, FAST)     # low density structure eats copper: the mall belt has some to spare
# ---------------------------------------------------------------- the rocket's goods
w.begin("lds"); w.req(56, -18, copper_plate=80, steel_plate=8, plastic_bar=20)
for x, a, b, c in ((53, 55, 51, 50), (59, 57, 61, 62)): w.mid(AM2, x, -18, 0, recipe="low-density-structure"); w.hand(a, -18, E if a < 56 else W, FAST); w.hand(b, -18, E if b < 56 else W); w.add(STORE, c, -18)
w.begin("concrete"); ptg(27, -24, 37, -24); ptg(38, -24, 47, -24); w.mid(AM2, 49, -24, W, recipe="concrete"); w.req(49, -21, stone_brick=20, iron_ore=4); w.hand(49, -22, S); w.hand(49, -26, S); w.add(STORE, 49, -27)
w.begin("brick"); w.req(67, -16, stone=40, coal=5); w.hand(67, -17, S); w.add("stone-furnace", 67, -19); w.hand(69, -19, W); w.add("storage-chest", 70, -19); w.hand(67, -15, N); w.add("stone-furnace", 67, -14); w.hand(69, -14, W); w.add("active-provider-chest", 70, -14)
w.begin("silob"); w.mid(AM2, 53, -28, 0, recipe="rocket-silo")   # its chests are filled while the study runs
SILOCH = []
for x, d in ((51, W), (55, E)):
    for y in (-29, -28, -27): w.hand(x, y, d, FAST); w.add("iron-chest", x + DV[d][0], y); SILOCH.append((x + DV[d][0], y))
w.hand(53, -26, N); w.add(STORE, 53, -25)
w.begin("found"); FOUND = [22, 26, 30, 34, 38, 42, 46, 50]               # six for the platform's floor, one for the pack
for x in FOUND: w.mid(AM2, x, -11, 0, recipe="space-platform-foundation"); w.hand(x, -13, N, FAST); w.add("iron-chest", x, -14); w.hand(x, -9, N)
w.run([(21, -8), (53, -8)]); w.hand(54, -8, W, FAST); w.mid(AM2, 56, -8, 0, recipe="space-platform-starter-pack"); w.hand(56, -10, N, FAST); w.add("iron-chest", 56, -11); w.hand(58, -8, W); w.add(STORE, 59, -8)
w.begin("silo"); w.mid("rocket-silo", 62, -28, 0, recipe="rocket-part"); w.req(62, -22, processing_unit=50, low_density_structure=50, rocket_fuel=50); w.hand(62, -23, S, FAST); w.hand(64, -23, S, FAST)
w.begin("guard"); GUNS = []                                     # the nest 240 tiles north sends its first eighty at 1h21m
for x in range(38, 98, 8):
    for dx in (0, 2): w.add("gun-turret", x + dx, -90); GUNS.append((x + dx + 1, -89))
w.begin("guard4"); GUNS4 = []                                   # a nest may found itself straight north too, past the row's western end
for x in range(0, 32, 8):
    for dx in (0, 2): w.add("gun-turret", x + dx, -84); GUNS4.append((x + dx + 1, -83))
w.begin("guard2"); GUNS2 = []                                   # the nests to the west come for the mines later
for x, y in ((-64, 22), (-64, 24), (-64, 38), (-64, 40), (-46, 66), (-46, 68), (-46, 84), (-46, 86)): w.add("gun-turret", x, y); GUNS2.append((x + 1, y + 1))
w.begin("guard3"); GUNS3 = []                                   # and the one to the north-west for the water
def free(x, y): return min(((abs(i) + abs(j), x + i, y + j) for i in range(-9, 10) for j in range(-9, 10) if not any((x + i + a, y + j + b) in w.blocked or (x + i + a, y + j + b) in w.grid for a in range(-1, 3) for b in range(-1, 3)) and y + j >= -47))[1:]
for x, y in ((-32, -46), (-29, -46), (-22, -47), (-19, -47), (-32, -28), (-32, -25), (-32, -8), (-32, -5)): x, y = free(x, y); w.add("gun-turret", x, y); GUNS3.append((x + 1, y + 1))
print("guard3", GUNS3)
NORTH = "wells refine gas water trunks coal3 port4 steel taps0 engines ec plastic sulfur rc rctap blue port5 red2 guard guard4 guard2 guard3 crack lube fuel ec2 pu taps lds concrete brick silob found silo".split()
