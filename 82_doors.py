"""Step 82 (256h): all that a rocket silo takes. Assembler 2 gets a door for four fluids where the plant once stood: acid (processing units), water (concrete), lubricant (electric engines), light oil (rocket fuel), a valve for each.
The plant makes lubricant and solid fuel as well. 82_doors.py GAME [parts] [lay]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
O = importlib.import_module("79_oil"); M = O.M; from vulcan import *; import vulcan; V, SP, L, S9, P7, ptg, st, aboard = O.V, O.SP, O.L, O.S9, O.P7, O.ptg, O.st, importlib.import_module('80_mines').aboard
CHEM3 = O.CHEM2[:4]+[("battery", 1, 10), ("lubricant", 1, 1, [st("heavy-oil", 300)]), ("solid-fuel-from-light-oil", 1, 1, [st("light-oil", 1200)])]+O.CHEM2[4:]
AM23 = [("landfill", 20, 4), ("concrete", 1, 10, [st("water", 1000)]), ("low-density-structure", 1, 3), ("rocket-fuel", 1, 5, [st("light-oil", 300)]), ("processing-unit", 1, 4), ("electric-engine-unit", 1, 5, [st("lubricant", 200)]), "chemical-science-pack", "logistic-science-pack", "automation-science-pack", "advanced-circuit", "inserter", "transport-belt", "electronic-circuit"]      # engines: 43 in stock are enough for the silo; their column went to landfill, all chests stood full of stone at 268h
def doors(am2=AM23, chem=CHEM3):
    b = O.oil(am2, chem); at_ = lambda x, y: [e for e in b.ents if (x, y) in O.cells(e)]
    gone = [(-13, 2), (-12, 2), (-11, 2), (-13, 3), (-12, 3), (-10, 3), (-8, 3)]+[(x, 3) for x in range(-7, -2)]+[(-3, 4), (-3, 5), (-5, 6), (-6, 7), (-6, 8), (-7, 7), (-8, 7), (-9, 7), (-10, 7), (-9, -2)]
    dead = {e["entity_number"] for p in gone for e in at_(*p) if e["name"] != "medium-electric-pole"}; b.ents = [e for e in b.ents if e["entity_number"] not in dead]; b.wires = [w for w in b.wires if w[0] not in dead and w[2] not in dead]
    one = lambda x, y: at_(x, y)[0]["entity_number"]; B = Brain(b); pump = lambda x, y, d, **k: b.add("pump", x, y, d, **k)
    zh = at_(-9, -15)[0]; zh["position"]["x"] = -10.5      # room for the lubricant's tank
    # heavy and light oil each serve a big recipe and a small one: how full the box may be follows what the row asks for (a run of 10 takes 40 at most, and the rest barred the door at 259h)
    for (x, y), f, qs in (((-12, -15), "petroleum-gas", (20, 30)), ((-11, -15), "heavy-oil", (40, 10)), ((-16, -15), "light-oil", (30, 10))): M.measured(b, one(x, y), f, qs, cond("signal-S", "=", 0, G))
    pump(-9.5, 3, 8); pipes(b, [(-11, 1), (-7, 1)])
    v = [B.valve((-12, 1.5), 4, "sulfuric-acid", (-12, -1), 6), B.valve((-10.5, 0), 8, "water", (-10, -1), 250), B.valve((-8.5, 0), 8, "lubricant", (-8, -1), 30), B.valve((-6.5, 0), 8, "light-oil", (-6, -1), 20)]; t = B.pulse(-5, -1, -4, -1)
    m = one(-10, 5); next(e for e in b.ents if e["entity_number"] == m)["control_behavior"].update(read_contents=True, include_in_crafting=False, read_ingredients=True)
    p = E(b, "medium-electric-pole", -12, 3); b.wire(p, 5, one(-15, 5), 5); b.wire(one(-13, 5), 2, v[0], 2); b.wire(m, 1, v[1], 1); b.wire(t, 3, v[3], 1)
    for u, w in zip(v, v[1:]): b.wire(u, 1, w, 1); b.wire(u, 2, w, 2)
    next(e for e in b.ents if e["entity_number"] == one(12, 15)).update(req({**{f"{k}-science-pack": 10 for k in ("automation", "logistic", "chemical", "space", "metallurgic")}, "stone": 200, "coal": 10}))      # the brick furnace beside the lab eats from its chest
    # water from its tank, round the west of row 0
    pipes(b, [(-30, -9), (-30, -4)]); ptg(b, -29, -4, 12); ptg(b, -19, -4, 4); ptg(b, -18, -4, 12); ptg(b, -12, -4, 4); pipes(b, [(-11, -4), (-11, -2)])
    # light oil: a tank of its own near the door, filled through a second mouth in the outgoing bus (a pump at (-23.5,-8), taken up at 269h: 11,000 stand there, enough for 1,100 rocket fuel, and half of all light oil was lost to the cracking)
    pipes(b, [(-24, -7), (-24, -5)]); ptg(b, -23, -5, 12); ptg(b, -13, -5, 4); ptg(b, -12, -5, 12); ptg(b, -8, -5, 4); E(b, "pipe", -7, -5); E(b, "storage-tank", -6, -7, 4, w=3, h=3); ptg(b, -7, -4, 0); ptg(b, -7, -2, 8)
    # lubricant
    pump(-12, -9.5, 4, fluid_filter="lubricant"); pipes(b, [(-11, -10), (-11, -12)]); tl = E(b, "storage-tank", -10, -14, 4, w=3, h=3); pipes(b, [(-10, -11), (-9, -11)]); ptg(b, -9, -10, 0); ptg(b, -9, -2, 8); b.wire(tl, 1, one(-9, -21), 1)
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; d = doors(); O.clash(d); d.check(); b = at(d); need = M.lack(g, b); need.pop("x"); print(need, flush=True)
    TA = {"concrete": 0, "low-density-structure": 0, "rocket-fuel": 0, "processing-unit": 0, "electric-engine-unit": 0}
    print([RECIPES[r]["fl"] for r in ("concrete", "low-density-structure", "rocket-fuel", "processing-unit", "electric-engine-unit", "lubricant", "solid-fuel-from-light-oil")])
    import leak
    for q in leak.groups(d, O.cells): print(q["at"], q["n"], "in:", ",".join(q["gives"]), " out:", ",".join(q["takes"]))
    if "parts" in sys.argv:
        vset(g, 15, molten_copper=5000, molten_iron=12000, copper_cable=600); M.hand(g, M.A_, None, M.AC)
        for i, n in (("pump", 5), ("pipe-to-ground", 12), ("storage-tank", 2), ("electronic-circuit", 80), ("decider-combinator", 13), ("inserter", 5)): M.fit(g, i, n)
        M.hand(g, M.A_, None, M.AC); print(g.clock(), S9.net(g, "pump", "pipe-to-ground", "storage-tank", "decider-combinator", "medium-electric-pole", "pipe", "constant-combinator"))
    if "lay" in sys.argv:
        key = lambda e: (e["name"], e["position"]["x"], e["position"]["y"]); new = {key(e) for e in b.ents}; old = [key(e) for e in at(O.oil()).ents if key(e) not in new and (e["name"] not in ("decider-combinator", "constant-combinator") or e["position"] == dict(x=-6.5, y=-48))]
        L.walk(g, *S9.HOME); P7.ask(g, trash="yes"); print("old", len(old)); t = ",".join(f"{{'{n}',{x},{y}}}" for n, x, y in old)
        g.lua(f"for _,p in pairs{{{t}}} do local e={V}.find_entity(p[1],{{p[2],p[3]}}) if e then e.order_deconstruction(F) end end"); print("up", g.until(f"(function() for _,p in pairs{{{t}}} do if {V}.find_entity(p[1],{{p[2],p[3]}}) then return false end end return true end)()", 300, 5, "up")); L.calm(g, 60)
        P7.ask(g, trash="yes"); g.run(20); need = M.lack(g, b); need.pop("x"); need.pop("solar-panel", 0); print(need, aboard(g, **{k.replace("-", "_"): v for k, v in need.items()}), L.trunk(g)); L.clear(g, b)
        M.hand(g, M.F_, None, M.FC); M.vlay(g, b, r0={"steam": 30500, "water": 4000, "light-oil": 8000, "petroleum-gas": 8000, "plastic-bar": 300, "sulfur": 100, "lubricant": 2000, "solid-fuel": 100}, r5={**TA, "electronic-circuit": 400, "advanced-circuit": 150})
        for p in ((-14, -34), (-22, -36), (-22, -44), (-10, -44), (-6, -40), S9.HOME): L.walk(g, *p); g.run(8); L.calm(g, 60)
        M.flush(g); O.wash(g); print(g.clock(), M.lack(g, b)); P7.ask(g, trash="yes")
    if "robots" in sys.argv:      # ten robots carried coal while the circuits waited (265h): batteries by the plant, twenty robots by hand orders
        h = b.part(lambda x, y, n: x < -11.9 and -36.1 < y < -31.4 and "combinator" in n); print(len(h.ents), L.walk(g, -14, -34), aboard(g, decider_combinator=2)); L.walk(g, -14, -34); print(paste_on(g, "vulcanus", h), L.ghosts(g, 60)); vset(g, 0, steam=30500, water=4000, light_oil=8000, petroleum_gas=8000, plastic_bar=300, sulfur=0, lubricant=2000, solid_fuel=500, battery=60); g.run(1); O.wash(g); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
    if "robots2" in sys.argv:
        for i, n in (("electronic-circuit", 150), ("advanced-circuit", 40), ("electronic-circuit", 60)): M.fit(g, i, n)
