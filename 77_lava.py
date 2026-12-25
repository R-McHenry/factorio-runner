"""Step 77 (232h47): copper from lava. The rocks within reach are eaten (422 packs, 7 copper ore left), and lava lies forty tiles north of the base. The foundry casts pipes and gears by hand order, assembler 2 makes the one offshore pump of this surface,
a pipe leads the lava round the west to the foundry's left port, whose iron line is cut (110 tungsten plates are in stock); its pump now lets lava in. From then on the foundry is ordered by hand: lava, packs, lava ... 77_lava.py GAME make|line|packs"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); P7 = importlib.import_module("70_packs"); V, SP = L.V, L.SP
F_, A_ = f"{V}.find_entities_filtered{{name='foundry',force=F}}[1]", f"{V}.find_entities_filtered{{name='assembling-machine-2',force=F}}[1]"
def hand(g, m, recipe, chest=None, **parts):
    """the machine's window: circuit recipe off, this recipe; its request chest likewise asks for just these parts"""
    g.lua(f"local e={m} local k=e.get_or_create_control_behavior() k.circuit_set_recipe=false " + (f"e.set_recipe('{recipe}')" if recipe else "k.circuit_set_recipe=true"))
    if chest: g.lua(f"local c={V}.find_entity('requester-chest',{{{chest[0]},{chest[1]}}}) local k=c.get_or_create_control_behavior() k.set_requests={'false' if recipe else 'true'} local p=c.get_logistic_point(defines.logistic_member_index.logistic_container) local s for _,q in pairs(p.sections) do if q.is_manual then s=q end end s=s or p.add_section() for i=1,s.filters_count do s.clear_slot(i) end " + (" ".join(f"s.set_slot({i+1},{{value={{type='item',name='{n.replace('_', '-')}',quality='normal'}},min={c}}})" for i, (n, c) in enumerate(parts.items())) if recipe else ""))
def got(g, n, c, limit=600): return g.until(f"{S9.NET}.get_item_count('{n}')>={c}", limit, 5, n)
FC, AC = (-10.5, -18.5), (-10.5, -28.5)
def make(g):
    hand(g, F_, "casting-pipe", FC); print("pipes", got(g, "pipe", 100, 900)); hand(g, F_, "casting-iron-gear-wheel", FC); print("gears", got(g, "iron-gear-wheel", 2)); hand(g, F_, "tungsten-plate", FC)
    hand(g, A_, "offshore-pump", AC, iron_gear_wheel=2, pipe=3); print("pump", got(g, "offshore-pump", 1)); hand(g, A_, None, AC)
def line():
    b = BP(); pipes(b, [(-8, -11), (-8, -9), (-30, -9), (-30, -70), (-27, -70)]); b.add("offshore-pump", -26.5, -70.5, 0); b.add("pump", -7.5, -15, 0, fluid_filter="lava"); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "make" in sys.argv: make(g)
    if "line" in sys.argv:
        n = sum(e["name"] == "pipe" for e in line().ents); print(n, "pipes"); L.walk(g, *S9.HOME); P7.ask(g, pipe=n, offshore_pump=1); print(g.until(f"{SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('pipe')>={n} and {SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('offshore-pump')==1", 300, 5, "aboard"))
        g.lua(f"{V}.find_entity('pipe',{{-8.5,-11.5}}).order_deconstruction(F)"); b = line(); print(paste_on(g, "vulcanus", b), len(b.ents)); g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name='entity-ghost',ghost_name='offshore-pump',position={{-25.5,-71.5}},radius=.4}}) do e.destroy() end")
        for p in ((-10, -10), (-28, -14), (-30, -34), (-30, -54), (-28, -62)): L.walk(g, *p); g.run(10); L.calm(g, 100)
        g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name={{'pipe','pump'}},area={{{{-9,-16}},{{-7,-8}}}}}}) do e.clear_fluid_inside() end")      # the flush button: the rest of the iron
        print(g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name='entity-ghost'}}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end local o={V}.find_entities_filtered{{name='offshore-pump'}}[1] rcon.print(o and o.status or 'no pump')"))
    if "packs" in sys.argv:
        goal = int(sys.argv[-1]); vset(g, 15, molten_iron=0, molten_copper=0, tungsten_plate=0, big_mining_drill=0, metallurgic_science_pack=goal+200); vset(g, 5, tungsten_carbide=150); vset(g, 0, steam=15000, carbon=200)
        tank = lambda: int(float(g.lua(f"rcon.print({V}.get_total_fluid_count and 0 or 0) local n=0 for _,t in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do n=n+(t.get_fluid_contents()['molten-copper'] or 0) end rcon.print(math.floor(n))").split()[-1]))
        for k in range(20):
            hand(g, F_, "molten-copper-from-lava", FC, calcite=20); print(g.clock(), "copper", g.until(f"(function() local n=0 for _,t in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do n=n+(t.get_fluid_contents()['molten-copper'] or 0) end return n>=14000 end)()", 3600, 10, "molten copper"), tank(), flush=True)
            hand(g, F_, None, FC); g.run(20)
            while tank() > 600 and P7.made(g) < goal and S9.net(g, "tungsten-carbide")["tungsten-carbide"] > 4 and S9.net(g, "tungsten-plate")["tungsten-plate"] > 4: g.run(60)
            print(g.clock(), "packs", P7.made(g), S9.net(g, *P7.K), g.lua("rcon.print(F.current_research and F.current_research.name..' '..F.research_progress or '-')"), flush=True)
            if P7.made(g) >= goal or S9.net(g, "tungsten-plate")["tungsten-plate"] < 5: break
