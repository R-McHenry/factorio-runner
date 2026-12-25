"""Step 80 (249h): the big mining drill goes to the calcite, two of the base's solar panels beside it; its chest and the coal chest are fetched by the spider. 80_mines.py GAME [set] [calcite] [coal]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
O = importlib.import_module("79_oil"); M = O.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
X, Y = 157, 83      # the 5x5 drill's corner; 70 until 310h, when the ground there was mined out (step 93)
CH = f"{V}.find_entity('steel-chest',{{{X+5.5},{Y+2.5}}})"
def aboard(g, **k): L.walk(g, *S9.HOME); P7.ask(g, **k); return g.until("(function() local i="+SP+".get_inventory(defines.inventory.spider_trunk) return "+" and ".join(f"i.get_item_count('{n.replace('_', '-')}')>={v}" for n, v in k.items())+" end)()", 300, 5, "aboard")
def fetch(g, least=300, limit=1200):
    """the far chest with all in it; a fresh one in its place"""
    print("chest", g.until(f"{CH} and {CH}.get_item_count()>={least}", limit, 20, "calcite")); L.walk(g, X+9, Y); P7.ask(g); g.lua(f"{CH}.order_deconstruction(F)"); print("up", g.until(f"{CH}==nil", 900, 5, "chest up")); L.calm(g, 60); b = BP(); E(b, "steel-chest", X+5, Y+2); paste_on(g, "vulcanus", b); L.ghosts(g, 60); print(L.trunk(g), flush=True)
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "set" in sys.argv:
        g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name='solar-panel',force=F,area={{{{13,-13}},{{18,-9}}}}}}) do e.order_deconstruction(F) end for _,e in pairs({V}.find_entities_filtered{{name='solar-panel',force=F,area={{{{10,-13}},{{13,-9}}}}}}) do e.order_deconstruction(F) end")
        M.fit(g, "steel-chest", 1); M.hand(g, M.A_, None, M.AC); print(aboard(g, big_mining_drill=1, solar_panel=2, steel_chest=1, medium_electric_pole=1), L.trunk(g))
        b = BP(); E(b, "big-mining-drill", X, Y, 4, w=5, h=5); E(b, "steel-chest", X+5, Y+2); E(b, "solar-panel", X, Y-3, w=3, h=3); E(b, "solar-panel", X+3, Y-3, w=3, h=3); E(b, "medium-electric-pole", X+5, Y); L.walk(g, X+9, Y); print(L.clear(g, b), paste_on(g, "vulcanus", b), L.ghosts(g, 100)); print(g.clock(), g.lua(f"for _,e in pairs({V}.find_entities_filtered{{name={{'big-mining-drill','entity-ghost'}}}}) do rcon.print(e.name..e.position.x..','..e.position.y..' '..(e.status or 0)) end"))
    if "calcite" in sys.argv: fetch(g)
    if "coal" in sys.argv: P7.coal(g, 200)
    if "third" in sys.argv:      # 277h: coal at nothing, plastic and with it processing units stood still for an hour. A third drill below the chest, a second panel
        M.fit(g, "electric-mining-drill", 1); M.hand(g, M.A_, None, M.AC); print(aboard(g, electric_mining_drill=1, solar_panel=1)); x, y = P7.COAL; b = BP(); E(b, "electric-mining-drill", x+2, y+2, 0, w=3, h=3); E(b, "solar-panel", x+4, y-4, w=3, h=3); L.walk(g, x+3, y-6); print(L.clear(g, b), paste_on(g, "vulcanus", b), L.ghosts(g, 60)); P7.coal(g, 50)
    L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
