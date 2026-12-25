"""Step 78 (239h): Vulcanus lives on lava. The foundry's list becomes copper and iron out of lava, cable, gears, pipes, plates, steel; assembler 2's list circuits, belts, inserters, engines, packs, and landfill (50 stone in one: the sink for lava's stone).
Lava keeps the foundry's left port; molten iron and copper share the right one, each behind a valve (Brain.valve), a one-way pump at the port. The iron dives under the lava pipe.
The first combinators, pumps and pipes are made by hand orders, the foundry's left port on iron for that hour. 78_grow.py GAME [copper] [cable] [iron] [parts] [lay] [go]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
import vulcan; from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); P7 = importlib.import_module("70_packs"); S7 = importlib.import_module("77_lava"); V, SP, hand, got, F_, A_, FC, AC = S7.V, S7.SP, S7.hand, S7.got, S7.F_, S7.A_, S7.FC, S7.AC
mi, mc = [cond("molten-iron", ">=", 300, R)], [cond("molten-copper", ">=", 300, R)]
FOUND2 = [("molten-copper-from-lava", 1, 1), ("iron-ore-melting", 8, 1), ("molten-iron-from-lava", 1, 1), ("casting-pipe", 1, 1, mi), ("casting-iron-gear-wheel", 1, 1, mi), ("casting-copper-cable", 1, 1, mc), ("casting-copper", 1, 1, mc), ("casting-iron", 1, 1, mi), ("casting-steel", 1, 1, mi), ("casting-iron-stick", 1, 1, mi)]
AM22 = [("landfill", 40, 4), "oil-refinery", ("stone-furnace", 1, 1), "chemical-science-pack", "logistic-science-pack", "automation-science-pack", "advanced-circuit", "engine-unit", "inserter", "transport-belt", "electronic-circuit", "medium-electric-pole"]
def outs(l): return {RECIPES[n[0] if isinstance(n, tuple) else n]["out"]: 0 for n in l}
def grown(found=FOUND2, am2=AM22):
    """the base's drawing with the new lists and the foundry's new door"""
    keep = vulcan.AM2, vulcan.FOUNDRY, Brain.row; row = Brain.row
    def wide(s, c, recipes, speed, targets, **k): return row(s, c, recipes, speed, outs(recipes), **k)
    vulcan.AM2, vulcan.FOUNDRY, Brain.row = am2, found, wide
    try: b = base(True)
    finally: vulcan.AM2, vulcan.FOUNDRY, Brain.row = keep
    cell = lambda x, y: next(e for e in b.ents if e["position"] == dict(x=x+.5, y=y+.5)); dead = [cell(x, y)["entity_number"] for x, y in ((-6, 20), (-7, 20), (-8, 20), (-11, 22))]
    pump = lambda x, y: next(e for e in b.ents if e["name"] == "pump" and e["position"] == dict(x=x, y=y))
    pump(-9.5, 19)["fluid_filter"] = "lava"; pump(-7.5, 19).pop("fluid_filter")
    b.ents = [e for e in b.ents if e["entity_number"] not in dead]
    pipes(b, [(-10, 23), (-10, 25), (-32, 25)]); E(b, "pipe", -8, 20)
    ptg(b, -12, 23, 0); ptg(b, -12, 26, 8); pipes(b, [(-12, 27), (-8, 27), (-8, 23)])
    B = Brain(b); z1 = B.valve((-6, 20.5), 12, "molten-copper", (-6, 21), 45); z2 = B.valve((-7.5, 22), 0, "molten-iron", (-5, 21), 61); t = B.pulse(-4, 21, -4, 23)
    # they feed for the first part of a turn only, and never more than one run ahead: what the box cannot take stays in the door and bars the other metal (244h, 261h)
    measured(b, z1, "molten-copper", (5, 20), [cond("signal-C", "<", 1100, G), cond("signal-C", ">", 20, G)]); measured(b, z2, "molten-iron", (10, 20, 30), [cond("signal-C", "<", 1100, G), cond("signal-C", ">", 20, G)])      # not in the first ticks either: the old recipe's parts still stand on the wire then
    p = E(b, "medium-electric-pole", -5, 23); p0 = cell(-9, 20)["entity_number"]; f = next(e for e in b.ents if e["name"] == "foundry"); f["control_behavior"].update(read_contents=True, include_in_crafting=False, read_ingredients=True); q = cell(-13, 15)["entity_number"]
    b.wire(p, 5, p0, 5); b.wire(q, 2, p0, 2); b.wire(p0, 2, z1, 2); b.wire(z1, 2, z2, 2); b.wire(f["entity_number"], 1, z1, 1); b.wire(z1, 1, z2, 1); b.wire(t, 3, z2, 1)
    return b
def measured(b, z, f, qs, stop):
    """a valve whose measure follows the recipe: for each size of run q the box holds at most q before the next pulse"""
    cs = []
    for q in qs:
        for last in (cond("signal-C", "<", 110, G), cond(f, ">", f, R, G), cond("signal-W", ">", 0, R)): cs += [cond(f, "=", q, G, kind="or" if cs else "and"), cond(f, "<", 2*q+1, R)]+(stop if isinstance(stop, list) else [stop])+[cond("signal-T", "=", 1, R), last]
    next(e for e in b.ents if e["entity_number"] == z)["control_behavior"] = decider([dict(c) for c in cs], [out("signal-V", 1)])
def ptg(b, x, y, d): return E(b, "pipe-to-ground", x, y, d)
def lack(g, b):
    """what of the (moved) drawing does not stand yet, by item"""
    k = ",".join(f"{{'{e['name']}',{e['position']['x']},{e['position']['y']}}}" for e in b.ents)
    return g.lua(f"local o={{x=0}} for _,p in pairs{{{k}}} do if not {V}.find_entity(p[1],{{p[2],p[3]}}) then o[p[1]]=(o[p[1]] or 0)+1 end end rcon.print(helpers.table_to_json(o))", js=True)
def vlay(g, b, rows=(0, 5, 15), **new):
    """paste over what stands there, keep the targets, order out the columns the drawing no longer holds"""
    X, Y = SITE; at_ = lambda r: f"{V}.find_entity('constant-combinator',{{{TX+X},{r+.5+Y}}})"
    old = {r: g.lua(f"local o={{x=0}} local k={at_(r)} if k then for _,f in pairs(k.get_or_create_control_behavior().get_section(1).filters) do if f.value then o[f.value.name]=f.min end end end rcon.print(helpers.table_to_json(o))", js=True) for r in rows}
    for r in rows: old[r].pop("x")
    n = paste_on(g, "vulcanus", b); keep = " ".join(f"['{e['name']} {e['position']['x']:g} {e['position']['y']:g}']=1," for e in b.ents)
    print("pasted", n, "tidied", g.lua(f"local K={{{keep}}} local n=0 for _,e in pairs({V}.find_entities_filtered{{area={{{{-50,-38}},{{-12.1,-10}}}},force=F,type={{'decider-combinator','arithmetic-combinator','constant-combinator'}}}}) do if not K[string.format('%s %g %g',e.name,e.position.x,e.position.y)] then e.order_deconstruction(F) n=n+1 end end rcon.print(n)"))
    for r in rows:
        o = {**old[r], **new.get(f"r{r}", {})}
        if o: vset(g, r, **o)
def flush(g):
    """the flush button on the foundry's right door, the shared pipe and its two valves: a paste over live valves opens them for a moment and floods the door"""
    g.lua(f"for _,p in pairs{{{{'pump',-5.5,-15}},{{'pipe',-5.5,-13.5}},{{'pump',-4,-13.5}},{{'pump',-5.5,-12}}}} do local e={V}.find_entity(p[1],{{p[2],p[3]}}) if e then e.clear_fluid_inside() end end")
def fluid(g, f): return int(float(g.lua(f"local n=0 for _,t in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do n=n+(t.get_fluid_contents()['{f}'] or 0) end rcon.print(math.floor(n))").split()[-1]))
def cast(g, recipe, item, n, **k):
    if S9.net(g, item)[item] >= n: return
    hand(g, F_, recipe, FC, **k); print(g.clock(), item, got(g, item, n, 1800), S9.net(g, item), flush=True)
def unhand(g, parts=()):
    """the feeding hand of assembler 2 holds a part of the last order and waits for ever: robots take it up and set it again"""
    h = f"{V}.find_entity('fast-inserter',{{-9.5,-28.5}})"; n = g.lua(f"local e={h} rcon.print(e and e.held_stack.valid_for_read and e.held_stack.name or '-')")
    if n == "-" or n in parts: return
    hand(g, A_, "iron-stick", AC); g.run(3); g.lua(f"{h}.order_deconstruction(F)"); g.until(f"{h}==nil", 200, 3, "hand up"); b = BP(); E(b, "fast-inserter", INS_X, 5, 12); paste_on(g, "vulcanus", at(b)); P7.ask(g, fast_inserter=1); L.ghosts(g, 60); print("hand emptied of", n)
def fit(g, item, n):
    """assembler 2 by hand order: n more of item"""
    r = RECIPES[item]; have = S9.net(g, item)[item]
    if have >= n: return
    unhand(g, r["ing"])
    hand(g, A_, item, AC, **{p.replace("-", "_"): min(200, q*(n-have), max(q*2, q*10)) for p, q in r["ing"].items()}); print(g.clock(), item, got(g, item, n, 1500), S9.net(g, item), flush=True)
def door(g, iron):
    """the foundry's left port: iron for the bootstrap hour, else lava. The pipe window's flush each time"""
    X, Y = SITE; pc = lambda x, y: f"{V}.find_entity('pipe',{{{x+.5+X},{y+.5+Y}}})"
    fl = f"for _,e in pairs({V}.find_entities_filtered{{name={{'pipe','pump'}},area={{{{-8,-16}},{{-7,-11}}}}}}) do e.clear_fluid_inside() end"
    L.walk(g, *S9.HOME); out_, in_ = ((-10, 23), (-11, 22)) if iron else ((-11, 22), (-10, 23))
    hand(g, F_, "casting-steel", FC); g.lua(f"local e={pc(*out_)} if e then e.order_deconstruction(F) end"); print("cut", g.until(f"{pc(*out_)}==nil", 200, 5, "cut")); g.lua(fl)
    b = BP(); E(b, "pipe", *in_); b.add("pump", -9.5, 19, 0, fluid_filter="molten-iron" if iron else "lava"); print(paste_on(g, "vulcanus", at(b)), L.ghosts(g, 100))      # no flush after this: the pipe then belongs to the tank's line, and the button empties all of it (23,000 iron at 240h)
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; b = at(grown()); print([e["control_behavior"] for e in b.ents if e["position"] == dict(x=-3.5, y=-12)]); b.check() if hasattr(b, "check") else 0; need = lack(g, b); need.pop("x"); print(need, flush=True)
    if "copper" in sys.argv: hand(g, F_, "molten-copper-from-lava", FC, calcite=20); g.until(f"(function() local n=0 for _,t in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do n=n+(t.get_fluid_contents()['molten-copper'] or 0) end return n>=9000 end)()", 1800, 10, "copper"); print(g.clock(), fluid(g, "molten-copper"))
    if "cable" in sys.argv: spid(g, "requests", "clear", "construction-robot=10:10", "trash=yes"); cast(g, "casting-copper-cable", "copper-cable", 1300)
    if "iron" in sys.argv:
        hand(g, A_, None, AC); door(g, True) if 'ironagain' not in sys.argv else hand(g, F_, 'iron-ore-melting', FC, iron_ore=200, calcite=10); g.until(f"(function() local n=0 for _,t in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do n=n+(t.get_fluid_contents()['molten-iron'] or 0) end return n>=12000 end)()", 1200, 10, 'iron'); cast(g, "casting-steel", "steel-plate", 60); cast(g, "casting-pipe", "pipe", 60); cast(g, "casting-iron-gear-wheel", "iron-gear-wheel", 40); cast(g, "casting-iron", "iron-plate", 400)
    if "parts" in sys.argv:
        for i, n in (("electronic-circuit", 200), ("iron-stick", 8), ("engine-unit", 2), ("pump", 2), ("pipe-to-ground", 2), ("medium-electric-pole", 4), ("decider-combinator", 30), ("constant-combinator", 1)): fit(g, i, n)
    if "lay" in sys.argv:
        L.walk(g, *S9.HOME); P7.ask(g, **{k.replace("-", "_"): v+(k == "pipe") for k, v in need.items()}); print("aboard", g.until("(function() local i="+SP+".get_inventory(defines.inventory.spider_trunk) return "+" and ".join(f"i.get_item_count('{k}')>={v}" for k, v in need.items())+" end)()", 300, 5, "aboard"), L.trunk(g))
        if g.lua(f"rcon.print({V}.find_entity('pipe',{{-8.5,-11.5}}) and 1 or 0)") == "1": door(g, False)
        cells = "{{-3.5,-13.5},{-4.5,-13.5},{-5.5,-13.5}}"
        if g.lua(f"rcon.print({V}.find_entity('pipe',{{-4.5,-13.5}}) and 1 or 0)") == "1":
            g.lua(f"for _,p in pairs{cells} do local e={V}.find_entity('pipe',p) if e then e.order_deconstruction(F) end end"); print("cut", g.until(f"{V}.find_entity('pipe',{{-3.5,-13.5}})==nil and {V}.find_entity('pipe',{{-4.5,-13.5}})==nil and {V}.find_entity('pipe',{{-5.5,-13.5}})==nil", 200, 5, "cut")); g.lua(f"{V}.find_entity('pump',{{-5.5,-15}}).clear_fluid_inside()")
        hand(g, F_, None, FC); hand(g, A_, None, AC); vlay(g, b, r5={"landfill": 100000, "automation-science-pack": 200, "logistic-science-pack": 200, "inserter": 20, "transport-belt": 20, "electronic-circuit": 200}, r15={"molten-copper": 12000, "molten-iron": 12000, "pipe": 50, "iron-gear-wheel": 60, "copper-cable": 400, "copper-plate": 100, "iron-plate": 300, "steel-plate": 100, "metallurgic-science-pack": 0, "tungsten-plate": 0, "big-mining-drill": 0})
        for p in ((-14, -20), (-14, -32), (-24, -18), (-22, -30), S9.HOME): L.walk(g, *p); g.run(8); L.calm(g, 100)
        flush(g); print(g.clock(), lack(g, b), g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name='entity-ghost'}}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end"))
