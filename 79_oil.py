"""Step 79 (245h): oil out of coal on Vulcanus. The refinery turns coal, calcite and acid to heavy oil; the one chemical plant moves north of the base and does all the rest by circuit: steam from acid, water from steam, both crackings, plastic, sulfur.
Water has the plant's west port. Steam, light oil, gas, heavy oil and acid share the east one: a bus with a valve for each, every valve straight under its tank. What the plant makes leaves into a second bus, where a filtered pump for each fluid lifts it back, under the first bus, to its tank.
79_oil.py GAME [draw] [brick] [parts] [lay] [go]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
M = importlib.import_module("78_grow"); from vulcan import *; import vulcan; globals().update({k: getattr(M, k) for k in ("V", "SP", "L", "S9", "P7", "hand", "fit", "vlay", "lack", "ptg", "F_", "A_", "FC", "AC", "fluid", "flush")})
st = lambda n, v: cond(n, ">=", v, R)
CHEM2 = [("acid-neutralisation", 1, 10), ("steam-condensation", 1, 1, [st("steam", 29000)]), ("plastic-bar", 1, 10, [st("petroleum-gas", 1500)]), ("sulfur", 1, 10, [st("petroleum-gas", 1500), st("water", 300)]), ("light-oil-cracking", 1, 1, [st("light-oil", 1500), st("water", 300)]), ("heavy-oil-cracking", 1, 1, [st("heavy-oil", 300), st("water", 300)])]
def oil(am2=M.AM22, chem=CHEM2, found=M.FOUND2):
    keep = vulcan.CHEM, Brain.crafter; cr = Brain.crafter
    def crafter(s, c, recipes, speed, targets, *a, **k):
        if c == 0: k["dwell_s"] = 30      # twenty seconds were too short for ten robots and one piece of calcite
        return cr(s, c, recipes, speed, M.outs(recipes) if c == 0 else targets, *a, **k)
    vulcan.CHEM, Brain.crafter = chem, crafter
    try: b = M.grown(found, am2)
    finally: vulcan.CHEM, Brain.crafter = keep
    cell = lambda x, y, n=None: next(e["entity_number"] for e in b.ents if e["position"]["x"]-.5 == x and abs(e["position"]["y"]-.5-y) <= (.5 if n else 0) and (n is None or n in e["name"]))
    dead = {cell(-10, 0, "chemical")}|{cell(x, 0) for x in (-13, -12, -8, -7)}; b.ents = [e for e in b.ents if e["entity_number"] not in dead]; b.wires = [w for w in b.wires if w[0] not in dead and w[2] not in dead]
    f1, f2, stock = cell(-15, 1, "decider"), cell(-16, 1, "decider"), cell(-15, 0); B = Brain(b); pump = lambda x, y, d, **k: b.add("pump", x, y, d, **k)
    pl = E(b, "chemical-plant", -27, -13, w=3, h=3, control_behavior=dict(set_recipe=True, read_contents=True, include_in_crafting=False, read_ingredients=True, **WORK))
    q = E(b, "requester-chest", -23, -13, **req(circuit=True)); E(b, "fast-inserter", -24, -13, 4)      # east as well: the logistic ground ends at x -23
    E(b, "fast-inserter", -24, -12, 12); E(b, "storage-chest", -23, -12)
    # poles
    P = {n: E(b, "medium-electric-pole", *p) for n, p in dict(p1=(-26, -15), p2=(-26, -9), p5=(-19, -17), p3=(-20, -12), p4=(-16, -12), p6=(-11, -17), p7=(0, -18), p8=(-4, -14), p9=(-15, -5), b1=(-17, -4), b2=(-21, -8)).items()}; P["s"] = stock
    for t in ("p1 p2", "p1 p5", "p5 p3", "p3 p4", "p5 p6", "p6 p8", "p8 p7", "p4 p9", "p9 s"): u, w = t.split(); b.wire(P[u], 5, P[w], 5)
    # the west port: water, one way in
    pump(-26.5, -14, 8, fluid_filter="water"); pipes(b, [(-30, -10), (-30, -16), (-27, -16)]); pump(-28, -9.5, 12, fluid_filter="water"); tank = lambda x, y: E(b, "storage-tank", x, y, 4, w=3, h=3); tw = tank(-30, -19)
    # the two buses
    pump(-24.5, -14, 8); pipes(b, [(-25, -16), (-9, -16)]); pipes(b, [(-27, -10), (-14, -10)]); T = {}
    for f, x in (("steam", -21), ("light-oil", -17), ("petroleum-gas", -13), ("heavy-oil", -9)):
        T[f] = tank(x, -21)
        if f != "heavy-oil": pump(x-.5, -11, 0, fluid_filter=f); ptg(b, x-1, -13, 8); ptg(b, x-1, -18, 0); E(b, "pipe", x-1, -19)
    z = [B.valve((x+.5, -17), 8, f, d, h) for f, x, d, h in (("steam", -21, (-20, -15), 2500), ("light-oil", -17, (-16, -15), 61), ("petroleum-gas", -13, (-12, -15), 61), ("heavy-oil", -9, (-9, -15), 81))]+[B.valve((-7, -15.5), 12, "sulfuric-acid", (-7, -15), 250)]
    for i in (0, 4):      # a thousand a run: no beat, the pump runs while the box has room
        k = next(e for e in b.ents if e["entity_number"] == z[i])["control_behavior"]["decider_conditions"]; k["conditions"] = [c for c in k["conditions"][:4] if c["first_signal"]["name"] != "signal-T"]
        if i == 4: k["conditions"].append(cond("signal-C", "<", 900, G))      # one or two runs a turn, 10,000 steam each: with both tanks full the rest of the steam stood in the outgoing bus and barred the light oil
    for e in b.ents:      # open for what the recipe takes (green), not for what the machine holds (red): its own steam opened the steam valve and barred the acid (249h)
        if e["entity_number"] in z:
            for k in e["control_behavior"]["decider_conditions"]["conditions"]:
                if k["comparator"] == ">" and k.get("constant") == 0 and k["first_signal"]["name"] != "signal-W": k["first_signal_networks"] = dict(red=False, green=True)
    pulse = B.pulse(-23, -15, -21, -14); b.wire(pulse, 3, z[0], 1); b.wire(pl, 1, z[0], 1)
    for u, w in zip(z, z[1:]): b.wire(u, 1, w, 1); b.wire(u, 2, w, 2)
    # recipe with the machine's contents on the b poles' red; stock red and parts green on the p poles
    b.wire(f1, 3, P["b1"], 1); b.wire(P["b1"], 1, P["b2"], 1); b.wire(P["b2"], 1, pl, 1)
    b.wire(f2, 4, P["p9"], 2)
    for u, w in (("p9", "p4"), ("p4", "p3"), ("p3", "p1")): b.wire(P[u], 1, P[w], 1); b.wire(P[u], 2, P[w], 2)
    b.wire(stock, 1, P["p9"], 1); b.wire(P["p3"], 2, q, 2); b.wire(P["p3"], 2, z[0], 2); b.wire(P["p1"], 1, tw, 1); b.wire(P["p3"], 1, T["steam"], 1)
    for u, w in zip(list(T.values()), list(T.values())[1:]): b.wire(u, 1, w, 1)
    # steam to the turbine as well, under the acid
    pump(-18.5, -8, 8, fluid_filter="steam"); pipes(b, [(-19, -7), (-19, -6), (-17, -6)]); ptg(b, -16, -6, 12); ptg(b, -12, -6, 4); pipes(b, [(-11, -6), (-9, -6), (-9, -4)])
    # acid up to its valve and to both mouths of the refinery; heavy oil from all three of its outlets
    pipes(b, [(-6, -9), (-6, -16), (-2, -16)]); pipes(b, [(-7, -22), (-1, -22)]); E(b, "oil-refinery", -5, -21, w=5, h=5, recipe="simple-coal-liquefaction", control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name="heavy-oil", type="fluid"), comparator="<", constant=1500)))
    for u, w in (("p3", "p5"), ("p5", "p6"), ("p6", "p8")): b.wire(P[u], 1, P[w], 1)
    b.wire(P["p8"], 1, cell(-3, -19, "refinery"), 1)
    E(b, "inserter", 0, -17, 4); E(b, "requester-chest", 1, -17, **req({"coal": 60, "calcite": 12}))
    # three hands empty the foundry instead of one
    for y in (14, 16): E(b, "fast-inserter", -6, y, 12); E(b, "storage-chest", -5, y)
    b.ents = [e for e in b.ents if not (e["name"] == "storage-chest" and e["position"]["y"] == 11.5 and e["position"]["x"] in (2.5, 3.5))]
    return b
def wash(g):
    """the flush button on the plant's doors, valves and both its buses"""
    g.lua(f"for _,p in pairs{{{{'pipe',-19.5,-9.5}},{{'pump',-24.5,-14}},{{'pipe',-24.5,-15.5}},{{'pump',-7,-15.5}},{{'pipe',-20.5,-9.5}},{{'pump',-20.5,-17}},{{'pump',-16.5,-17}},{{'pump',-12.5,-17}},{{'pump',-8.5,-17}}}} do local e={V}.find_entity(p[1],{{p[2]+{SITE[0]},p[3]+{SITE[1]}}}) if e then e.clear_fluid_inside() end end")
SIZE = {"storage-tank": (3, 3), "chemical-plant": (3, 3), "oil-refinery": (5, 5), "foundry": (5, 5), "lab": (3, 3), "roboport": (4, 4), "solar-panel": (3, 3), "assembling-machine-2": (3, 3), "steam-turbine": (5, 3)}
def cells(e):
    x, y = e["position"]["x"], e["position"]["y"]; d = e.get("direction", 0)
    w, h = SIZE.get(e["name"]) or ((1, 2) if e["name"] in ("pump", "decider-combinator", "arithmetic-combinator") else (1, 1))
    if d in (4, 12): w, h = h, w
    return [(int(x-w/2+i+1000)-1000, int(y-h/2+j+1000)-1000) for i in range(w) for j in range(h)]
def clash(b):
    seen = {}
    for e in b.ents:
        for c in cells(e):
            if c in seen: print("  !! two on", c, seen[c], e["name"])
            seen[c] = e["name"]
if __name__ == "__main__":
    b0 = None
    g = Game(sys.argv[1]); know(g); g.studies = False; d = oil(); clash(d); d.check(); b = at(d); need = lack(g, b); need.pop("x"); print(need, flush=True)
    LOCAL = lambda x, y: (x+.5+SITE[0], y+.5+SITE[1])
    def aboard(**k): L.walk(g, *S9.HOME); P7.ask(g, **k); return g.until("(function() local i="+SP+".get_inventory(defines.inventory.spider_trunk) return "+" and ".join(f"i.get_item_count('{n.replace('_', '-')}')>={v}" for n, v in k.items())+" end)()", 300, 5, "aboard")
    def up(*spots):
        """robots take these up: (name, local x, y)"""
        for n, x, y in spots: g.lua(f"local e={V}.find_entity('{n}',{{{x+SITE[0]},{y+SITE[1]}}}) if e then e.order_deconstruction(F) end")
        print("up", g.until(" and ".join(f"{V}.find_entity('{n}',{{{x+SITE[0]},{y+SITE[1]}}})==nil" for n, x, y in spots), 400, 5, "up"))
    if "hands" in sys.argv:      # the foundry's two further hands and the shorter feed
        up(("storage-chest", 2.5, 11.5), ("storage-chest", 3.5, 11.5)); hand(g, F_, "casting-steel", FC); fit(g, "fast-inserter", 2); hand(g, A_, None, AC); print(aboard(fast_inserter=2, storage_chest=2))
        h = at(oil()).part(lambda x, y, n: (n == "decider-combinator" and -4 < x < -2 and -13 < y < -11) or (n in ("fast-inserter", "storage-chest") and -5 < x < -2 and -20.6 < y < -16.4)); print(len(h.ents), paste_on(g, "vulcanus", h), L.ghosts(g, 100)); flush(g); hand(g, F_, None, FC); flush(g)
    if "brick" in sys.argv:
        hand(g, A_, None, AC); print(aboard(stone_furnace=1, inserter=2, steel_chest=1)); h = BP(); E(h, "inserter", 13, 15, 12); E(h, "stone-furnace", 14, 15, w=2, h=2); E(h, "inserter", 14, 14, 8); E(h, "steel-chest", 14, 13)
        E(h, "requester-chest", 12, 15, **req({**{f"{k}-science-pack": 10 for k in ("automation", "logistic", "chemical", "space", "metallurgic")}, "stone": 50, "coal": 10})); print(paste_on(g, "vulcanus", at(h)), L.ghosts(g, 100))
    if "parts" in sys.argv:
        vset(g, 15, steel_plate=200, pipe=200, iron_gear_wheel=100)
        for i, n in (("iron-stick", 48), ("medium-electric-pole", 13), ("engine-unit", 12), ("pump", 12), ("pipe-to-ground", 8), ("storage-tank", 5), ("electronic-circuit", 160), ("decider-combinator", 14), ("constant-combinator", 1), ("inserter", 6), ("fast-inserter", 4), ("stone-furnace", 1), ("steel-chest", 1)): fit(g, i, n)
        hand(g, A_, None, AC)
    if "refinery" in sys.argv:
        print("brick", g.until(f"{V}.find_entity('steel-chest',{{{14.5+SITE[0]},{13.5+SITE[1]}}}).get_item_count('stone-brick')>=10", 900, 5, "brick")); up(("steel-chest", 14.5, 13.5)); L.calm(g, 60); h = BP(); E(h, "steel-chest", 14, 13); paste_on(g, "vulcanus", at(h)); L.ghosts(g, 60)
        fit(g, "oil-refinery", 1); hand(g, A_, None, AC)
    if "lay" in sys.argv:
        up(("chemical-plant", -9.5, .5), ("requester-chest", -12.5, .5), ("fast-inserter", -11.5, .5), ("fast-inserter", -7.5, .5), ("storage-chest", -6.5, .5), ("requester-chest", 12.5, 15.5)); L.calm(g, 100)
        need = lack(g, b); need.pop("x"); need["requester-chest"] = 2; need["pipe"] += 4; print(need, aboard(**{k.replace("-", "_"): v for k, v in need.items()}), L.trunk(g)); L.clear(g, b)
        hand(g, F_, None, FC); hand(g, A_, None, AC); vlay(g, b, r0={"steam": 30500, "water": 2500, "light-oil": 8000, "petroleum-gas": 8000, "plastic-bar": 300, "sulfur": 100}, r5={"advanced-circuit": 100})
        for p in ((-14, -34), (-22, -36), (-22, -44), (-14, -44), (-6, -46), (0, -46), (-4, -40), (-6, -24), S9.HOME): L.walk(g, *p); g.run(8); L.calm(g, 100)
        flush(g); print(g.clock(), lack(g, b))
    if "chest" in sys.argv:
        up(("requester-chest", -28.5, -11.5), ("fast-inserter", -27.5, -11.5)); L.calm(g, 60); h = b.part(lambda x, y, n: (n == "requester-chest" and (x, y) == (-20.5, -46.5)) or (n == "fast-inserter" and (x, y) == (-21.5, -46.5)) or (n == "medium-electric-pole" and (x, y) == (-17.5, -45.5)) or n in ("oil-refinery", "medium-electric-pole") and y < -40); print(len(h.ents), aboard(requester_chest=1, fast_inserter=1), paste_on(g, "vulcanus", h)); L.walk(g, -14, -40); L.ghosts(g, 60); g.run(5); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
    if "row0" in sys.argv: sys.argv.append("valves"); h = b.part(lambda x, y, n: x < -11.9 and -36.1 < y < -31.4 and "combinator" in n); print(len(h.ents)); old = {"steam": 30500, "water": 2500, "light-oil": 8000, "petroleum-gas": 8000, "plastic-bar": 300, "sulfur": 100}; paste_on(g, "vulcanus", h); vset(g, 0, **{k.replace("-", "_"): v for k, v in old.items()})
    if "valves" in sys.argv or "flush" in sys.argv:      # the valves' combinators anew, then the flush button on the plant's two doors and its bus
        h = b.part(lambda x, y, n: n == "decider-combinator" and x < -3 and -50 < y < -46); print(len(h.ents), paste_on(g, "vulcanus", h)) if "flush" not in sys.argv else 0; g.run(1)
        wash(g)
