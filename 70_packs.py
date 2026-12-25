"""Step 70 (200h): metallurgic packs in number. The calcite drill's chest comes in once (enough for all), then drill, panel and chest go to the coal at (-44,64), a second drill beside them; carbon comes from that coal. Ores out of the rocks, trip after trip. 70_packs.py GAME [packs]"""
import os, sys, importlib; os.environ["KEEP"] = "1"; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); V, SP, walk = L.V, L.SP, L.walk; COAL = (-40, 81); CH = f"{V}.find_entity('steel-chest',{{{COAL[0]+3.5},{COAL[1]+1.5}}})"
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
    """only what the works need goes to the network's ten robots; stone and iron stay aboard (6,000 iron ore and the stone filled every chest at 231h and nothing more got in; the foundry melts iron into its tank to make room)"""
    walk(g, *S9.HOME)
    n = S9.has(g, "stone", "iron-ore"); spid(g, "requests", "clear", "construction-robot=10:10", "trash=yes", *[f"{k}={v}:{v}" for k, v in n.items() if v])
    g.until(f"{SP}.get_inventory(defines.inventory.spider_trash).is_empty() and {SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('tungsten-ore')==0", 400, 5, "unloaded")
WAY = [(230, 20), (230, 110), (200, 180), (110, 200), (20, 200), (-60, 190), (260, -60), (250, -120), (300, 0), (300, 100), (260, 200), (180, 260), (80, 280), (-20, 270), (340, 60), (340, -40)]      # open ground east and south, seen or called into being on the way
def far(g, want, least=5):
    """rocks near and far, nearest and richest first, the spider never within 8 tiles of a demolisher's ground, nor across it (its robots do take rocks from beyond the border); when none are left, a walk to the next waypoint shows new ones"""
    ask(g)
    for _ in range(40):
        n = S9.has(g, "tungsten-ore")["tungsten-ore"]
        if n >= want or int(g.lua(f"rcon.print({SP}.get_inventory(defines.inventory.spider_trunk).count_empty_stacks())")) < 6: break
        r = g.lua(f"""local s={V} local e=({SP}).position local function terr(x,y) return s.get_territory_for_chunk({{math.floor(x/32),math.floor(y/32)}}) end
local function safe(x,y) for i=-8,8,8 do for j=-8,8,8 do if terr(x+i,y+j) then return false end end end return true end
local function way(x,y) local n=math.ceil(((x-e.x)^2+(y-e.y)^2)^.5/10) for i=1,n do if not safe(e.x+(x-e.x)*i/n,e.y+(y-e.y)*i/n) then return false end end return true end
local c={{}} for _,k in pairs(s.find_entities_filtered{{type='simple-entity'}}) do local x,y=k.position.x,k.position.y if k.name:find('volcanic') then local w=k.name:find('huge') and 9 or 5 for i=math.floor((x-13)/9),math.floor((x+13)/9) do for j=math.floor((y-13)/9),math.floor((y+13)/9) do local q=i..','..j c[q]=c[q] or {{0,i*9+4,j*9+4}} c[q][1]=c[q][1]+w end end end end
local b,bv=nil,-1 for _,v in pairs(c) do local x,y=v[2],v[3] local val=v[1]/(40+((x-e.x)^2+(y-e.y)^2)^.5) if v[1]>={least} and val>bv and safe(x,y) and way(x,y) then b,bv={{x,y,v[1]}},val end end if b then rcon.print(math.floor(b[1])..' '..math.floor(b[2])) else local t='' for i,p in pairs{{{",".join(f"{{{x},{y}}}" for x, y in WAY)}}} do if not s.is_chunk_generated({{math.floor(p[1]/32),math.floor(p[2]/32)}}) and way(p[1],p[2]) then rcon.print('go '..p[1]..' '..p[2]) return end end end""").split()
        if not r: print("no rocks and no way left", flush=True); return False
        if r[0] == "go":      # in short steps: the ground two chunks ahead is there before each
            x, y = map(float, g.lua(f"local e={SP} rcon.print(e.position.x..' '..e.position.y)").split()); tx, ty = float(r[1]), float(r[2]); d = ((tx-x)**2+(ty-y)**2)**.5; f = min(1, 40/max(d, 1)); L.walk(g, int(x+(tx-x)*f), int(y+(ty-y)*f)); g.run(3); continue
        L.walk(g, int(r[0]), int(r[1])); L.rocks(g, int(r[0]), int(r[1]), 20)
    print(g.clock(), "gathered", S9.has(g, "tungsten-ore", "copper-ore"), flush=True); return True
def made(g): return int(g.lua("rcon.print(F.get_item_production_statistics('vulcanus').get_input_count('metallurgic-science-pack'))"))
K = ("metallurgic-science-pack", "calcite", "tungsten-ore", "tungsten-carbide", "tungsten-plate", "copper-ore", "iron-ore", "coal", "carbon")
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; goal = int(sys.argv[2]) if len(sys.argv) > 2 else 500
    if g.lua(f"rcon.print({CH} and 1 or 0)") != "1": move(g)
    vset(g, 0, steam=15000, carbon=200); vset(g, 5, tungsten_carbide=150); vset(g, 15, molten_iron=24000, molten_copper=12000, tungsten_plate=100, metallurgic_science_pack=goal+100)
    for k in range(60):
        ok = far(g, 450); S9.net(g, 'coal')['coal'] < 400 and coal(g, 200); unload(g); print(g.clock(), "packs", made(g), S9.net(g, *K), flush=True)
        if made(g) >= goal or not ok: break
