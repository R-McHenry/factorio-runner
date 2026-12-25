"""Step 70 (200h): metallurgic packs in number. The calcite drill's chest comes in once (enough for all), then drill, panel and chest go to the coal at (-44,64), a second drill beside them; carbon comes from that coal. Ores out of the rocks, trip after trip. 70_packs.py GAME [packs]"""
import os, sys, importlib; os.environ["KEEP"] = "1"; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); V, SP, walk = L.V, L.SP, L.walk; COAL = (-44, 64); CH = f"{V}.find_entity('steel-chest',{{{COAL[0]+3.5},{COAL[1]+1.5}}})"
def ask(g, trash="no", **k): return spid(g, "requests", "clear", "construction-robot=10:10", f"trash={trash}", *[f"{n.replace('_', '-')}={c}:{c}" for n, c in k.items()])
def move(g):
    x, y = S9.CALCITE; walk(g, x+6, y); ask(g)
    g.lua(f"for _,e in pairs({V}.find_entities_filtered{{force=F,area={{{{{x-1},{y-5}}},{{{x+5},{y+4}}}}},name={{'electric-mining-drill','steel-chest','solar-panel','medium-electric-pole'}}}}) do e.order_deconstruction(F) end")
    print("calcite in", g.until(f"{V}.count_entities_filtered{{force=F,area={{{{{x-1},{y-5}}},{{{x+5},{y+4}}}}},name={{'electric-mining-drill','steel-chest','solar-panel'}}}}==0", 400, 5, "calcite up")); L.calm(g, 100); print(L.trunk(g), flush=True)
    walk(g, *S9.HOME); ask(g, electric_mining_drill=2, solar_panel=1, steel_chest=1, medium_electric_pole=1); g.until(f"{SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('electric-mining-drill')>=2", 100, 5, "second drill")
    x, y = COAL; b = BP(); E(b, "electric-mining-drill", x, y, 4, w=3, h=3); E(b, "electric-mining-drill", x+4, y, 12, w=3, h=3); E(b, "steel-chest", x+3, y+1); E(b, "solar-panel", x, y-4, w=3, h=3); E(b, "medium-electric-pole", x+3, y); walk(g, x+3, y-3); print("coal", paste_on(g, "vulcanus", b), L.ghosts(g, 60), flush=True)
def coal(g, least):
    """the chest's coal: the spider's robots take the chest up with all in it, however long it takes, and set it again (a half-emptied chest left standing cost an hour of carbon at 227h)"""
    if int(g.lua(f"local c={CH} rcon.print(c and (c.to_be_deconstructed() and 9999 or c.get_item_count()) or 0)")) < least: return
    walk(g, COAL[0]+3, COAL[1]-3); ask(g); g.lua(f"local c={CH} if c then c.cancel_deconstruction(F) c.order_deconstruction(F) end for _,e in pairs({V}.find_entities_filtered{{name='entity-ghost',ghost_name='steel-chest'}}) do e.destroy() end")
    print("coal", g.until(f"{CH}==nil", 900, 5, "chest up"), g.clock(), flush=True); L.calm(g, 60); b = BP(); E(b, "steel-chest", COAL[0]+3, COAL[1]+1); paste_on(g, "vulcanus", b); L.ghosts(g, 60)
def unload(g):
    """only what the works need goes to the network's ten robots; stone and iron stay aboard until the trunk is short of room, then go too"""
    free = int(g.lua(f"rcon.print({SP}.get_inventory(defines.inventory.spider_trunk).count_empty_stacks())")); walk(g, *S9.HOME)
    if free < 30: return S9.unload(g)
    n = S9.has(g, "stone", "iron-ore"); spid(g, "requests", "clear", "construction-robot=10:10", "trash=yes", *[f"{k}={v}:{v}" for k, v in n.items() if v])
    g.until(f"{SP}.get_inventory(defines.inventory.spider_trash).is_empty() and {SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('tungsten-ore')==0", 400, 5, "unloaded")
def made(g): return int(g.lua("rcon.print(F.get_item_production_statistics('vulcanus').get_input_count('metallurgic-science-pack'))"))
K = ("metallurgic-science-pack", "calcite", "tungsten-ore", "tungsten-carbide", "tungsten-plate", "copper-ore", "iron-ore", "coal", "carbon")
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; goal = int(sys.argv[2]) if len(sys.argv) > 2 else 500
    if g.lua(f"rcon.print({CH} and 1 or 0)") != "1": move(g)
    vset(g, 0, steam=15000, carbon=200); vset(g, 5, tungsten_carbide=150); vset(g, 15, molten_iron=4000, molten_copper=12000, tungsten_plate=100, metallurgic_science_pack=goal+100)
    for k in range(60):
        S9.gather(g, 450, stops=12); coal(g, 200); unload(g); print(g.clock(), "packs", made(g), S9.net(g, *K), flush=True)
        if made(g) >= goal: break
