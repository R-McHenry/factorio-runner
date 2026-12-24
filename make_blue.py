"""Ring 2, "blue": the south of the iron field, the west of the copper field, and thirty machines to the north. Steel, engines,
circuits, blue science, and the second mall. oil.fk brings it gas and water."""
from make_black import *
B = Ring(L, "blue")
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
FE, CU, OF, OC = 520, 300, 330, 170
for a in (-34, -27, -20, -13):
    for x in (a + 2, a + 5):
        B.drill(buo, x, "iron-ore", OF)
        if x < -9: B.drill(bui, x, "iron-ore", OF)
for u in (26, 30, 33, 37, 40): B.drill(beo, u, "copper-ore", OC)
for u in (30, 33, 37, 40): B.drill(bei, u, "copper-ore", OC)
def f3(side, p, ore, out, lim, n=3):
    for u in (p - 2, p + 1, p + 3)[:n]: B.furnace(side, u, ore, out, lim, kind="fast-inserter" if ore == "iron-plate" else "inserter")
f3(bwo, 42, "iron-ore", "iron-plate", FE); 
for p in (49, 56, 63, 70, 77): f3(bwo, p, "iron-ore", "iron-plate", FE)
for p in (49, 56, 63): f3(beo, p, "copper-ore", "copper-plate", CU)
for p in (70, 77): f3(beo, p, "iron-plate", "steel-plate", 120, 3 if p < 77 else 2)
B.furnace(beo, 45, "stone", "stone-brick", 50)
# inside: parts. Makers and eaters of a thing alternate round the ring
def inner(u, rec, lim, n, fast=True, **k): B.asm(bei, u, rec, limit=lim, tag=f"{rec}{n}", second=True, kind="fast-inserter" if fast else "inserter", **k)
CABLE, CIRC, GEAR = 260, 160, 130
inner(-12, "copper-cable", CABLE, 1); inner(-9, "electronic-circuit", CIRC, 1); inner(-5, "copper-cable", CABLE, 2); inner(-2, "electronic-circuit", CIRC, 2)
inner(2, "iron-gear-wheel", GEAR, 1); inner(5, "pipe", 50, 1); inner(9, "advanced-circuit", 50, 1, False); inner(12, "advanced-circuit", 50, 2, False); inner(16, "advanced-circuit", 50, 3, False); inner(19, "copper-cable", CABLE, 3)
inner(23, "electronic-circuit", CIRC, 3); inner(26, "iron-gear-wheel", GEAR, 2)
for i, u in enumerate((44, 47, 51, 54, 58, 61)): inner(u, "engine-unit", 40, i + 1, False)
inner(65, "advanced-circuit", 50, 4, False); inner(68, "advanced-circuit", 50, 5, False); inner(72, "copper-cable", CABLE, 4); inner(75, "iron-gear-wheel", GEAR, 3)
# outside west: blue packs, then the mall
for i, u in enumerate((23, 26, 30, 33, 37)): B.asm(bwo, u, "chemical-science-pack", limit=16, tag=f"blue{i+1}", second=True)
def mallw(u, rec, stock, ring=None, **k): B.asm(bwo, u, rec, limit=ring, stock=stock, second=True, **k)
def malle(u, rec, stock, ring=None, **k): B.asm(beo, u, rec, limit=ring, stock=stock, second=True, **k)
mallw(-12, "chemical-plant", 4); mallw(-9, "pumpjack", 3); mallw(-5, "oil-refinery", 2); mallw(-2, "steel-furnace", 30); mallw(2, "assembling-machine-2", 20); mallw(5, "gun-turret", 40)
mallw(9, "firearm-magazine", 400, ring=16); mallw(12, "fast-transport-belt", 200, kind="fast-inserter"); mallw(16, "storage-tank", 4); mallw(19, "stone-wall", 100)
malle(-2, "pipe-to-ground", 40); malle(2, "pipe", 200, tag="pipes"); malle(5, "radar", 3); malle(9, "underground-belt", 20); malle(12, "steel-chest", 20); malle(16, "splitter", 10); malle(19, "big-electric-pole", 20)
B.asm(bwi, 58-14, "iron-stick", limit=20) if False else None
for gx, ys, d in ((BE + 6, range(-3, 22), 1), (BW - 6, range(-13, 24), -1)):
    for y in ys: L.put("transport-belt", gx, y, "S", tag="blue.goods")
    for y in list(ys)[-3:]:
        L.put("fast-inserter", gx + d, y, "W" if d > 0 else "E", tag="blue.goods"); L.put("storage-chest", gx + 2 * d, y, tag="blue.goods")
B.pole(BW - 7, 20)
# what robots bring, on the pole rows
B.ask(beo, 14, "assembling-machine-1", 5, 5); B.ask(beo, 7, "transport-belt", 50, 24)
# coal and stone from the black ring; blue packs over to the core's labs
for y in (86, 87, 89): B.hand(-6, y, "E", "fast-inserter", items=["coal"], limit=("coal", 150), tag="link")
B.hand(-6, 90, "E", "fast-inserter", items=["stone"], limit=("stone", 60), tag="link")
B.hand(BE + 1, 22, "W", items=["chemical-science-pack"], tag="link")
for x in range(BE + 2, XW - 1): L.put("transport-belt", x, 22, "E", tag="blue.packs")
R.hand(XW - 1, 22, "W", items=["chemical-science-pack"], limit=("chemical-science-pack", 24), tag="link"); R.pole(XW - 2, 21)
# the chemical plants stand in oil.fk; their hands here
CHEM = {-12: ("plastic-bar", 80), -9: ("plastic-bar", 80), -5: ("sulfur", 30)}
for u, (rec, lim) in CHEM.items():
    if eats(rec): B.hand(*B.place(beo, u - 1, 1), "W", "fast-inserter", items=eats(rec), tag="chem")
    B.hand(*B.place(beo, u + 1, 1), "E", limit=(rec, lim), tag="chem")
L.put("roboport", -41, 4, tag="port3"); L.line((-48, 0), (-42, 0), tag="line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); L.powered(); L.check(g.blocking()); R.report(); K.report(); B.report()
    print(dict(L.write("blue"))); 
