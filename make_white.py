"""Ring 4, "white": what a rocket is made of. It stands on the blue ring's north end and takes what it lacks from there with
five hands whose filters are set by wire: what the ring should hold, less what it holds. oil.fk brings acid, lubricant, light oil, gas and water."""
from make_blue import *
W = Ring(L, "white")
WX, WE, WT, WU = -109, -51, -26, -20
W.run([(WX, WT), (WE, WT), (WE, WU), (WX, WU)], reader=(WX, -23))
wn = ((0, WT), E, N); ws = ((0, WU), E, S); wni = ((0, WT), E, S); wsi = ((0, WU), E, N)
for p in (-107, -100, -86, -79, -72, -65, -58): W.pole(p, -29)
W.pole(-51, -29); L.line((-72, -29), (-70, -37), tag="line")
W.pole(-94, -27)
for p in (-107, -100, -93, -86, -79, -72, -65, -58): W.pole(p, -17); W.pole(p, -23)
W.pole(-54, -19); W.pole(-49, -21); L.pole(-44, -18, tag="line")
AM2 = "assembling-machine-2"
HOLD = {"copper-plate": 130, "copper-cable": 25, "electronic-circuit": 110, "sulfur": 20, "steel-plate": 70, "engine-unit": 14, "iron-plate": 25, "advanced-circuit": 25, "stone": 8, "pipe": 12, "plastic-bar": 50, "iron-ore": 8, "stone-brick": 25}
W.limits.update(HOLD)
def wet(u, rec, lim, tag):            # the machine stands in oil.fk; its hands here
    W.hand(*W.place(wn, u - 1, 1), "S", "fast-inserter", items=eats(rec), tag=tag)
    if lim: W.hand(*W.place(wn, u + 1, 1), "N", limit=(rec, lim), tag=tag)
wet(-56, "processing-unit", 24, "pu"); wet(-53, "processing-unit", 24, "pu"); wet(-61, "sulfuric-acid", 0, "acid"); wet(-70, "battery", 12, "battery"); wet(-67, "electric-engine-unit", 16, "ee")
W.hand(*W.place(wn, -73, 1), "N", limit=("solid-fuel", 30), tag="solid"); wet(-77, "rocket-fuel", 12, "rfuel"); wet(-81, "rocket-fuel", 12, "rfuel"); wet(-84, "concrete", 40, "concrete")
def dry(u, rec, lim=None, stock=None, chest=False, **k):
    W.asm(ws, u, rec, limit=lim, stock=stock, machine=AM2, second=True, kind="fast-inserter", **k)
    if stock: L.put("passive-provider-chest", *W.place(ws, u + 1, 6), tag="white.goods")
for i, u in enumerate((-63, -60, -70)): dry(u, "low-density-structure", 30, tag=f"lds{i}")
dry(-77, "rocket-silo", stock=1); dry(-74, "space-platform-foundation", 24, stock=100); dry(-84, "space-platform-starter-pack", stock=1)
# the silo: three hands, one for each thing a rocket part is made of
L.put("rocket-silo", -95, -32, tag="white.silo", recipe="rocket-part")
for u, it in ((-96, "processing-unit"), (-95, "low-density-structure"), (-92, "rocket-fuel")): W.hand(u, -27, "S", "fast-inserter", items=[it], tag="silo.h")
# from the blue ring: hands told by wire what to take
take = [("copper-plate", "copper-cable"), ("electronic-circuit", "sulfur"), ("steel-plate", "engine-unit"), ("iron-plate", "advanced-circuit", "stone", "pipe"), ("plastic-bar", "iron-ore", "stone-brick")]
eye = L.at[WE, -23]; L.e[eye]["wired"] = True; L.e[eye]["a"].update(circuit_read_hand_contents=True, circuit_contents_read_mode=2)
neg = L.put("arithmetic-combinator", -49, -23, tag="white.need", arithmetic_conditions={"first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": -1, "operation": "*", "output_signal": {"type": "virtual", "name": "signal-each"}})
L.w.append(f"w 0 green {eye} {neg}#in"); last = neg + "#out"
for x, items, c in zip((-51, -52, -53, -55, -56), take, ((-52, -16), (-52, -17), (-53, -17), (-55, -17), (-56, -17))):
    h = L.put("fast-inserter", x, -19, "S", tag="white.link", circuit_set_filters=True, use_filters=True)
    k = L.put("constant-combinator", *c, tag="white.need", sections={"sections": [{"index": 1, "filters": [dict(f, type="item", count=HOLD[f["name"]]) for f in filt(items)]}]})
    L.w += [f"w 0 green {last} {h}", f"w 0 red {k} {h}"]; last = h
W.guard(-105, -23)
L.put("roboport", -80, -8, tag="port4"); L.line((-79, -17), (-77, -9), tag="line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B, W)]; L.powered(); L.check(g.blocking())
