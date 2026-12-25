"""Step 81 (251h): the Vulcanus base goes on by itself. Every ten minutes a look at the stock: calcite under 150 or coal under 500 sends the spider to the far chests. 81_on.py GAME [lab] [hours]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
N = importlib.import_module("80_mines"); O, M = N.O, N.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
KEYS = ("automation-science-pack", "logistic-science-pack", "chemical-science-pack", "electronic-circuit", "advanced-circuit", "plastic-bar", "sulfur", "engine-unit", "processing-unit", "electric-engine-unit", "low-density-structure", "rocket-fuel", "concrete", "steel-plate", "copper-cable", "calcite", "coal", "stone", "landfill")
def line(g):
    n = S9.net(g, *KEYS); fl = g.lua(f"local t='' for _,e in pairs({V}.find_entities_filtered{{name='storage-tank',force=F}}) do for f,n in pairs(e.get_fluid_contents()) do t=t..f..'='..math.floor(n)..' ' end end rcon.print(t..(F.current_research and F.current_research.name..string.format(' %.2f',F.research_progress) or '- no study'))")
    print(g.clock(), " ".join(f"{k.replace('-science-pack', '').replace('advanced-circuit', 'red-c').replace('electronic-circuit', 'green-c')}={v}" for k, v in n.items()), fl, flush=True); return n
DOORS = (("chemical-plant", (-22.5, -48), (-22.5, -49.5)), ("assembling-machine-2", (-7.5, -31), (-6.5, -32.5)), ("foundry", (-5.5, -15), (-5.5, -13.5)))
def unbar(g):
    """a look at the three doors: a fluid that the machine's recipe does not take, with the machine short of its own, goes by the flush button of that door"""
    for m, p, q in DOORS:
        r = g.lua(f"local m={V}.find_entities_filtered{{name='{m}',force=F}}[1] local p,q={V}.find_entity('pump',{{{p[0]},{p[1]}}}),{V}.find_entity('pipe',{{{q[0]},{q[1]}}}) local r=m.get_recipe() if not r then return end local use={{}} for _,i in pairs(r.ingredients) do use[i.name]=true end for _,e in pairs{{p,q}} do for f,n in pairs(e.get_fluid_contents()) do if not use[f] and n>0.5 and m.status==defines.entity_status.fluid_ingredient_shortage then e.clear_fluid_inside() rcon.print(f..' '..math.floor(n)) end end end")
        if r.strip(): print(g.clock(), "flushed at the", m, r.replace("\n", ", "), flush=True)
def care(g):
    unbar(g)
    n = line(g); far = lambda c: int(g.lua(f"local c={c} rcon.print(c and c.get_item_count() or 0)"))
    if n["calcite"] < 150 and far(N.CH) >= 200: N.fetch(g, 200, 1500); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")      # one trip a round: with the trunk still full of calcite the coal chest could not come up (260h)
    elif n["coal"] < 700 and far(P7.CH) >= 400: P7.coal(g, 400); L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "lab" in sys.argv:
        M.fit(g, "requester-chest", 1); M.hand(g, M.A_, None, M.AC); print(N.aboard(g, requester_chest=1)); h = at(O.oil()).part(lambda x, y, n: n == "requester-chest" and (x, y) == (14.5, -18.5)); print(len(h.ents), paste_on(g, "vulcanus", h), L.ghosts(g, 60)); P7.ask(g, trash="yes")
    end = float(sys.argv[-1]) if sys.argv[-1].isdigit() else 1e9; t0 = float(g.lua("rcon.print(game.tick)").split()[-1])/216000
    while float(g.lua("rcon.print(game.tick)").split()[-1])/216000 < t0+end: care(g); [(g.run(120), unbar(g)) for _ in range(5)]
