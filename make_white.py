"""Ring 4, "white": what a rocket is made of. It stands on the blue ring's north end and takes what it lacks from there with
five hands whose filters are set by wire: what the ring should hold, less what it holds. oil.fk brings acid, lubricant, light oil, gas and water."""
from make_blue import *
W = Ring(L, "white", belt="fast-transport-belt")
WX, WE, WT, WU = -123, -51, -28, -22
W.run([(WX, WT), (WE, WT), (WE, WU), (WX, WU)], reader=(WX, -25))
wn = ((0, WT), E, N); ws = ((0, WU), E, S); wni = ((0, WT), E, S); wsi = ((0, WU), E, N)
for p in (-121, -114, -107, -100, -86, -79, -72, -65, -58): W.pole(p, -31)
W.pole(-51, -31); L.line((-72, -31), (-70, -39), tag="white.line")
W.pole(-94, -29)
for p in (-121, -114, -107, -100, -93, -86, -79, -72, -65, -58): W.pole(p, -19); W.pole(p, -25)
W.pole(-54, -19); W.pole(-49, -23); L.pole(-44, -18, tag="line")
AM2 = "assembling-machine-2"
HOLD = {"copper-plate": 130, "copper-cable": 30, "electronic-circuit": 170, "sulfur": 10, "steel-plate": 50, "engine-unit": 6, "iron-gear-wheel": 12, "iron-plate": 20, "advanced-circuit": 44, "stone": 8, "pipe": 8, "plastic-bar": 40, "iron-ore": 6, "stone-brick": 20}
W.limits.update(HOLD); W.limits["rail"] = 36
def wet(u, rec, lim, tag):            # the machine stands in oil.fk; its hands here
    W.hand(*W.place(wn, u - 1, 1), "S", "fast-inserter", items=eats(rec), tag=tag)
    if lim: W.hand(*W.place(wn, u + 1, 1), "N", limit=(rec, lim), tag=tag)
wet(-56, "processing-unit", 24, "pu"); wet(-53, "processing-unit", 24, "pu"); wet(-61, "sulfuric-acid", 0, "acid"); wet(-70, "battery", 12, "battery"); wet(-67, "electric-engine-unit", 16, "ee")
W.hand(*W.place(wn, -73, 1), "N", limit=("solid-fuel", 25), tag="solid"); wet(-77, "rocket-fuel", 12, "rfuel"); wet(-81, "rocket-fuel", 12, "rfuel"); wet(-84, "concrete", 40, "concrete")
def dry(u, rec, lim=None, stock=None, chest=False, **k):
    W.asm(ws, u, rec, limit=lim, stock=stock, machine=AM2, second=True, kind="fast-inserter", **k)
    if stock: L.put("passive-provider-chest", *W.place(ws, u + 1, 6), tag="white.goods")
for i, u in enumerate((-63, -60, -70, -81, -88)): dry(u, "low-density-structure", 30, tag=f"lds{i}")
W.ask(ws, -77, "battery", 100, 10, tag="ask")        # a silo's maker stood here
for u, it, n in ((-115, "electric-furnace", 7), (-116, "rail", 36), (-118, "electronic-circuit", 170)): W.ask(ws, u, it, 100, n, tag="ask")
dry(-74, "space-platform-foundation", 24, stock=100); dry(-84, "space-platform-foundation", stock=100, tag="floor2")
for u, rec, n in ((-67, "solar-panel", 40), (-91, "crusher", 6), (-98, "construction-robot", 40), (-95, "asteroid-collector", 4), (-105, "accumulator", 40), (-102, "roboport", 4)): dry(u, rec, stock=n)
# inside: what the purple and yellow packs are made of, and the packs; robots carry those to the core ring
for u, rec, lim in ((-98, "iron-stick", 7), (-95, "rail", 8), (-91, "productivity-module", 4), (-88, "electric-furnace", 4), (-84, "production-science-pack", 8), (-77, "flying-robot-frame", 6), (-102, "utility-science-pack", 8), (-105, "copper-cable", 35)):
    W.asm(wsi, u, rec, limit=lim, machine=AM2, second=True, kind="fast-inserter", tag="in." + rec)
W.tap(ws, -86, "production-science-pack", 40); W.tap(ws, -79, "utility-science-pack", 40)
# the silo: three hands, one for each thing a rocket part is made of
L.put("rocket-silo", -95, -34, tag="white.silo", recipe="rocket-part", use_transitional_requests=True)
L.put("roboport", -102, -33, tag="white.port7")      # the silo stands half a tile outside the other port's reach
for u, it in ((-96, "processing-unit"), (-95, "low-density-structure"), (-92, "rocket-fuel")): W.hand(u, -29, "S", "fast-inserter", items=[it], tag="silo.h")
# from the blue ring: hands told by wire what to take
take = [("copper-plate", "stone", "pipe"), ("electronic-circuit", "sulfur"), ("steel-plate", "engine-unit", "iron-plate", "copper-plate"), ("advanced-circuit", "copper-plate"), ("plastic-bar", "iron-ore", "stone-brick", "copper-plate"), ("copper-cable", "iron-gear-wheel", "copper-plate", "electronic-circuit")]
eye = L.at[WE, -25]; L.e[eye]["wired"] = True; L.e[eye]["a"].update(circuit_read_hand_contents=True, circuit_contents_read_mode=2)
neg = L.put("arithmetic-combinator", -49, -25, tag="white.need", arithmetic_conditions={"first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": -1, "operation": "*", "output_signal": {"type": "virtual", "name": "signal-each"}})
L.w.append(f"w 0 green {eye} {neg}#in")
# the hands drop on a short belt of their own, which joins the ring from the side: so all of it lies on the outer lane, and what the ring makes on the inner
near = neg + "#in"
for x, y, d in [(x, -20, "W") for x in range(-51, -58, -1)] + [(-58, -20, "N"), (-58, -21, "N")]:
    b = L.put("transport-belt", x, y, d, tag="white.feed", circuit_read_hand_contents=True, circuit_contents_read_mode=1); L.w.append(f"w 0 green {near} {b}"); near = b
last = neg + "#out"
for x, items, c in zip((-51, -52, -53, -55, -56, -57), take, ((-52, -16), (-52, -17), (-53, -17), (-55, -17), (-56, -17), (-58, -17))):
    h = L.put("fast-inserter", x, -19, "S", tag="white.link", circuit_set_filters=True, use_filters=True)
    k = L.put("constant-combinator", *c, tag="white.need", sections={"sections": [{"index": 1, "filters": [dict(f, type="item", count=HOLD[f["name"]]) for f in filt(items)]}]})
    L.w += [f"w 0 green {last} {h}", f"w 0 red {k} {h}"]; last = h
W.guard(-119, -25); W.dense.update({"copper-cable": 5, "steel-plate": 4})
# relief: what lies more than twelve over its limit goes into chests. The margin matters: without it the makers stopped at one over, the hands
# took that one away, and a thousand structures went into chests in ten hours
rel = L.put("decider-combinator", -109, -17, tag="white.relief", decider_conditions={"conditions": [{"first_signal": {"type": "virtual", "name": "signal-each"}, "comparator": ">", "constant": 12}],
    "outputs": [{"signal": {"type": "virtual", "name": "signal-each"}, "copy_count_from_input": True}]})
L.w.append(f"w 0 red {L.at[-107, -19]} {rel}#in"); near = rel + "#out"
for u in (-108, -109, -110):
    h = L.put("fast-inserter", *W.place(ws, u, 1), W.dirs(ws)[1], tag="white.relief", circuit_set_filters=True, use_filters=True); L.put("steel-chest", *W.place(ws, u, 2), tag="white.relief")
    L.w.append(f"w 0 green {near} {h}"); near = h
# for the landing on Fulgora: what the first recyclers and rods there are made of
for u, it, n in ((-119, "iron-gear-wheel", 300), (-117, "steel-plate", 400), (-113, "stone-brick", 120), (-112, "concrete", 160), (-111, "copper-cable", 300)): W.tap(ws, u, it, n)
# construction robots went from their chest into the port below by themselves (hour 31-33); the maker makes structures now
L.put("inserter", -80, -15, "N", tag="white.toport"); L.put("inserter", -81, -13, "W", tag="white.toport", circuit_enabled=True, circuit_condition=cond("signal-T", "<", 60, "virtual")); L.put("requester-chest", -82, -13, tag="white.toport", request_filters={"sections": [{"index": 1, "filters": [dict(f, count=c) for f, c in zip(filt(["logistic-robot", "construction-robot"]), (4, 10))]}]}); [L.put("transport-belt", -80, y, "S", tag="white.toport") for y in (-14, -13, -12)]; L.put("inserter", -80, -11, "N", tag="white.toport")
# what the first relief chests had swallowed went to the robots' stock; three requester chests bring it back (above)
L.put("roboport", -80, -8, tag="white.port4", read_items_mode=0, read_robot_stats=True, total_construction_output_signal={"type": "virtual", "name": "signal-T"}); L.w.append(f"w 0 green {L.at[-80, -8]} {L.at[-81, -13]}"); L.line((-79, -19), (-77, -9), tag="white.line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); [L.even(r) for r in (R, K, B, W)]; L.powered(); L.check(g.blocking())
