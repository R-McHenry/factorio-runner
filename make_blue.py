"""Ring 2, "blue": the south of the iron field, the west of the copper field, and thirty machines to the north. Steel, engines,
circuits, blue science, and the second mall. oil.fk brings it gas and water."""
from make_black import *
B = Ring(L, "blue", belt="fast-transport-belt"); B.quick = ("advanced-circuit", "electronic-circuit", "engine-unit", "chemical-science-pack", "copper-cable", "firearm-magazine", "piercing-rounds-magazine")
BW, BE, BT, BU, BL, BX = -57, -51, -18, 85, 91, -7
B.run([(BW, BT), (BE, BT), (BE, BU), (BX, BU), (BX, BL), (BW, BL)], reader=(BW, 21))
bwo = ((BW, 0), S, W); bwi = ((BW, 0), S, E); beo = ((BE, 0), S, E); bei = ((BE, 0), S, W)
buo = ((0, BU), E, N); bui = ((0, BU), E, S)
rows = range(-14, 83, 7)
for y in rows: B.pole(BE + 3, y); B.pole(BE - 3, y); B.pole(BW - 3, y)
B.pole(BW - 3, 84); B.pole(BW + 3, 88)
for x in (-48, -41, -34, -27, -20, -13): B.pole(x, 88)
for x in (-34, -27, -20, -13): B.pole(x, BU - 2)
B.pole(-6, 88)
TURN = (-29, -25, -22, -18, -15)      # here blue's own ore is dug out and the core's drills next door stand idle: those five turn round and feed blue
FE, CU, OF, OC = 250, 330, 330, 170 # one lane takes what the outside puts down: keep it under three quarters full
blo = ((0, BL), E, S)
for x in (-48, -41, -34, -27, -20, -13): B.pole(x, BL + 3)
for a in (-34, -27, -20, -13):
    for x in (a + 2, a + 5):
        if x in TURN: continue
        B.drill(buo, x, "iron-ore", OF)
        if x < -9: B.drill(bui, x, "iron-ore", OF)
for u in () if "--late" in sys.argv else (26, 30, 33, 37, 40): B.drill(beo, u, "copper-ore", OC)
for u in (26, 30, 33, 37, 40): B.drill(bei, u, "copper-ore", OC)
def f3(side, p, ore, out, lim, n=3):
    over = 500 if ore == "iron-plate" else None
    for u in (p - 2, p + 1, p + 3)[:n]: B.furnace(side, u, ore, out, lim, name="steel-furnace", kind="fast-inserter" if ore == "iron-plate" else "inserter", over=over)
# iron melts under the bottom run, right after the drills; steel and what is made of iron stand on the way north
for p in (-41, -34, -27, -20, -13): f3(blo, p, *(("copper-ore", "copper-plate", CU) if p < -30 else ("iron-ore", "iron-plate", FE)), 3 if p < -13 else 2)      # six for copper since hour 36
f3(blo, -48, "stone", "stone-brick", 36)       # bricks: walls, concrete, rails; they were iron furnaces once
f3(bwo, 77, "iron-plate", "steel-plate", 80); [B.furnace(bwo, u, "iron-plate", "steel-plate", 80, name="steel-furnace", kind="fast-inserter", over=500) for u in (71, 73)]
for u in (-53, -51, -47, -45, -43): B.furnace(((0, BL), E, N), u, "iron-plate", "steel-plate", 80, name="steel-furnace", kind="fast-inserter", over=500)      # five more on the inside of the bottom run
for p in (49, 56, 63): f3(beo, p, "copper-ore", "copper-plate", CU)
B.furnace(beo, 45, "stone", "stone-brick", 36, name="steel-furnace")
CABLE, CIRC, GEAR = 90, 90, 80        # hour 64: copper is short, plates must get past the cable makers to the structures
def outer(u, rec, lim, n, fast=False, **k): B.asm(bwo, u, rec, limit=lim, tag=f"{rec}{n}", second=True, kind="fast-inserter" if fast else "inserter", **k)
outer(68, "iron-gear-wheel", GEAR, 1, True); outer(65, "pipe", 40, 1, True); outer(61, "iron-gear-wheel", GEAR, 2, True); outer(58, "iron-gear-wheel", GEAR, 3, True)
for i, u in enumerate((54, 51, 47, 44, 40, 37)): outer(u, "engine-unit", 40, i + 1)
# inside: circuits below the copper furnaces, on the way south; red circuits in the north
def inner(u, rec, lim, n, fast=False, **k): B.asm(bei, u, rec, limit=lim, tag=f"{rec}{n}", second=True, kind="fast-inserter" if fast else "inserter", **k)
for i, (c, e) in enumerate(((51, 54), (58, 61), (65, 68), (72, 75))): inner(c, "copper-cable", CABLE, i + 1, True); inner(e, "electronic-circuit", CIRC, i + 1, True)
inner(-12, "copper-cable", CABLE, 5, True)
for i, u in enumerate((-9, -5, -2, 2, 5)): inner(u, "advanced-circuit", 110, i + 1)
for i, u in enumerate((33, 30, 26, 23)): B.asm(bwo, u, "chemical-science-pack", over=("advanced-circuit", 45), limit=16, tag=f"blue{i+1}", second=True)
inner(19, "chemical-science-pack", 16, 5)
inner(9, "piercing-rounds-magazine", 8, 1); inner(12, "grenade", 8, 1); inner(16, "military-science-pack", 10, 1); B.tap(beo, 0, "military-science-pack", 60)
# the second mall, both sides of the north
MALL = ("iron-plate", 110)       # the mall stands before the circuits: it takes nothing while plates are few
def mallw(u, rec, stock, ring=None, **k): B.asm(bwo, u, rec, limit=ring, stock=stock, second=True, over=MALL, **k)
def malle(u, rec, stock, ring=None, **k): B.asm(beo, u, rec, limit=ring, stock=stock, second=True, over=MALL, **k)
mallw(-12, "chemical-plant", 8); mallw(-9, "pumpjack", 3); mallw(-5, "oil-refinery", 2); mallw(-2, "steel-furnace", 30, kind="fast-inserter"); mallw(2, "assembling-machine-2", 20); mallw(5, "gun-turret", 130)
mallw(9, "firearm-magazine", 800, ring=16); mallw(12, "fast-transport-belt", 400, kind="fast-inserter"); mallw(16, "passive-provider-chest", 20); mallw(19, "stone-wall", 100, ring=8)
malle(-2, "pipe-to-ground", 90, kind="fast-inserter"); malle(2, "pipe", 200, tag="pipes"); malle(5, "requester-chest", 10); malle(9, "underground-belt", 20); malle(12, "piercing-rounds-magazine", 400); malle(16, "repair-pack", 60); malle(19, "firearm-magazine", 800)
for gx, ys, d in ((BE + 6, range(-3, 22), 1), (BW - 6, range(-13, 24), -1)):
    for y in ys: L.put("transport-belt", gx, y, "S", tag="blue.goods")
    for y in list(ys)[-3:]:
        L.put("fast-inserter", gx + d, y, "W" if d > 0 else "E", tag="blue.goods"); L.put("storage-chest", gx + 2 * d, y, tag="blue.goods")
B.pole(BW - 7, 20)
# what robots bring, on the pole rows
B.ask(beo, 14, "copper-ore", 100, 170); B.ask(beo, 7, "transport-belt", 50, 14)
# the core ring's spare plates come over just above the circuit makers
for x, y, d in [(-42, y, "N") for y in (74, 73, 72)] + [(x, 71, "W") for x in (-42, -43, -44, -45)] + [(-46, y, "N") for y in range(71, 44, -1)] + [(x, 44, "W") for x in (-46, -47, -48)] + [(-49, 44, "N"), (-49, 43, "N"), (-49, 42, "N")] + [(-47, y, "S") for y in range(24, 44)]:
    L.put("transport-belt", x, y, d, tag="core.link")
for y, it, n in ((72, "iron-plate", 150), (73, "iron-plate", 150), (74, "iron-plate", 150)): R.hand(-41, y, "E", "fast-inserter", items=[it], over=(it, n), tag="link")
B.hand(-50, 44, "E", "fast-inserter", items=["iron-plate"], limit=("iron-plate", FE), tag="core.link")
# six more copper drills put their ore on the same belt's other lane
for y in (25, 28, 31, 34, 37, 40): L.put("electric-mining-drill", -45, y, "W", tag="core.link")
B.hand(-50, 43, "E", "fast-inserter", items=["copper-plate"], limit=("copper-plate", CU), tag="core.link")
B.hand(-50, 42, "E", "fast-inserter", items=["copper-ore"], limit=("copper-ore", OC), tag="core.link")
for x in TURN:
    k = L.at[x, 80]; assert "drill" in k; del L.e[k]
    for c in [c for c in L.at if L.at[c] == k]: del L.at[c]
    k = L.put("electric-mining-drill", x, 80, "S", tag="blue.turned", circuit_enabled=True, circuit_read_resources=False, circuit_condition=cond("iron-ore", "<", 15))
    for y in (82, 83, 84): L.put("transport-belt", x, y, "S", tag="blue.turned")
    p = min((k for k in L.poles if L.e[k]["y"] == 83 and L.e[k]["x"] < 0), key=lambda q: abs(L.e[q]["x"] - x)); L.w += [f"w 0 green {k} {L.at[x, 85]}", f"w 0 red {k} {p}"]
# relief: copper ore beyond the furnaces' need goes off the ring (a jam of 800 once pressed the iron ore out)
B.hand(-56, 80, "W", "fast-inserter", items=["steel-plate"], stock=("steel-plate", 1000), tag="steeltap"); B.l.put("passive-provider-chest", -55, 80, tag="blue.steeltap")      # steel for the cargo
for y in (78, 79): B.hand(-56, y, "W", "fast-inserter", items=["copper-ore"], over=("copper-ore", 280), tag="relief"); B.l.put("steel-chest", -55, y, tag="blue.relief")
if GUARD: B.guard(-56, 22); B.dense.update({"iron-ore": 8, "iron-plate": 24, "copper-ore": 16, "copper-plate": 18, "copper-cable": 14, "electronic-circuit": 12, "iron-gear-wheel": 7, "plastic-bar": 5, "pipe": 8, "engine-unit": 4, "steel-plate": 6, "stone-brick": 3, "stone": 4, "coal": 8})
# coal and stone from the black ring; blue packs over to the core's labs
for y in (85, 86): B.hand(-6, y, "E", "fast-inserter", items=["coal"], limit=("coal", 170), tag="link")
B.hand(-6, 87, "E", "fast-inserter", items=["stone"], limit=("stone", 40), tag="link")
B.hand(BE + 1, 22, "W", items=["chemical-science-pack"], tag="link")
for x in range(BE + 2, XW - 1): L.put("transport-belt", x, 22, "E", tag="blue.packs")
R.hand(XW - 1, 22, "W", items=["chemical-science-pack"], limit=("chemical-science-pack", 24), tag="link"); R.pole(XW - 2, 21)
# the chemical plants stand in oil.fk; their hands here
CHEM = {-12: ("plastic-bar", 110), -9: ("plastic-bar", 110), -5: ("sulfur", 30)}
for u, (rec, lim) in CHEM.items():
    if eats(rec): B.hand(*B.place(beo, u - 1, 1), "W", "fast-inserter", items=eats(rec), tag="chem")
    B.hand(*B.place(beo, u + 1, 1), "E", limit=(rec, lim), tag="chem")
L.put("roboport", -41, 4, tag="port3"); L.line((-48, 0), (-42, 0), tag="line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B)]; L.powered(); L.check(g.blocking())
    print(dict(L.write("blue", lambda k, e: not k.startswith("blue.ask"))))
