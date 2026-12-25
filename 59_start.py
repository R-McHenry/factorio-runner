"""Step 59: the Vulcanus base comes alive. Rocks give tungsten, iron and copper ore; a drill beside its own solar panel fills a chest with calcite; every unlock (carbide, calcite, foundry, big drill, plates, packs) is a deed here, and its order goes out when it is known."""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *
L = importlib.import_module("58_landing"); V, SP, walk = L.V, L.SP, L.walk; X, Y = SITE; HOME = (X+4, Y+4)
NET = f"{V}.find_entities_filtered{{name='roboport',force=F}}[1].logistic_network"
def net(g, *k): return {n: int(g.lua(f"local n={NET} rcon.print(n and n.get_item_count('{n}') or 0)")) for n in k}
def known(g, t): return g.lua(f"rcon.print(tostring(F.technologies['{t}'].researched))") == "true"
def wait(g, t, limit=1800): ok = g.until(f"F.technologies['{t}'].researched", limit, 10, t); print(g.clock(), "KNOWN" if ok else "not yet", t, flush=True); return ok
def has(g, *k): return {n: int(g.lua(f"rcon.print({SP}.get_inventory(defines.inventory.spider_trunk).get_item_count('{n}'))")) for n in k}
def unload(g):
    """home, and all but its robots goes to the network's chests"""
    walk(g, *HOME); spid(g, "requests", "clear", "construction-robot=10:10", "trash=yes"); g.until(f"(function() local e={SP} return e.get_inventory(defines.inventory.spider_trash).is_empty() and e.get_inventory(defines.inventory.spider_trunk).count_empty_stacks()>=78 end)()", 400, 5, "unloaded")
def robots(g, n=10):
    g.lua(f"local e={V}.find_entities_filtered{{name='roboport',force=F}}[1] {V}.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='logistic-robot'}},items={{in_inventory={{{{inventory=defines.inventory.roboport_robot,stack=1-{int(n==10)},count={n}}}}}}}}}}}}}")
    print("robots in the port", g.until(f"#{V}.find_entities_filtered{{type='item-request-proxy'}}==0", 120, 5, "port"))
def gather(g, want, stops=40, r=20):
    """from rock field to rock field, nearest first, until the trunk holds `want` tungsten ore"""
    spid(g, "requests", "clear", "construction-robot=10:10", "trash=no")
    for _ in range(stops):
        n = has(g, "tungsten-ore", "copper-ore", "iron-ore")
        if n["tungsten-ore"] >= want or int(g.lua(f"rcon.print({SP}.get_inventory(defines.inventory.spider_trunk).count_empty_stacks())")) < 8: break
        p = g.lua(f"""local s={V} local e={SP} local c={{}} local function terr(x,y) return s.get_territory_for_chunk({{math.floor(x/32),math.floor(y/32)}}) end local function safe(x,y) for i=-32,32,32 do for j=-32,32,32 do if terr(x+i,y+j) then return false end end end return true end
local function way(a,b) for i=0,8 do local x,y=a.x+(b.x-a.x)*i/8,a.y+(b.y-a.y)*i/8 if terr(x-10,y-10) or terr(x+10,y+10) or terr(x+10,y-10) or terr(x-10,y+10) then return false end end return true end for _,k in pairs(s.find_entities_filtered{{type='simple-entity',position={{{X},{Y}}},radius=230}}) do if k.name:find('volcanic') and k.position.y>-150 and safe(k.position.x,k.position.y) and way(e.position,k.position) then local q=math.floor(k.position.x/24)..','..math.floor(k.position.y/24) c[q]=c[q] or {{0,0,0}} local w=k.name:find('huge') and 9 or 5 c[q][1]=c[q][1]+w c[q][2]=c[q][2]+k.position.x*w c[q][3]=c[q][3]+k.position.y*w end end
local b,bv=nil,-1e9 for _,v in pairs(c) do local x,y=v[2]/v[1],v[3]/v[1] local d=((x-e.position.x)^2+(y-e.position.y)^2)^.5 local val=v[1]/(25+d) if v[1]>=9 and val>bv then b,bv={{x,y,v[1]}},val end end if b then rcon.print(math.floor(b[1])..' '..math.floor(b[2])..' '..b[3]) end""").split()
        if not p: print("no rocks left"); break
        walk(g, int(p[0]), int(p[1])); L.rocks(g, int(p[0]), int(p[1]), r)
    print(g.clock(), "gathered", has(g, "tungsten-ore", "copper-ore", "iron-ore", "stone"), flush=True)
CALCITE = (158, 72)
def mine(g, x, y, name):
    """a drill, a chest and a solar panel on far ore; the spider fetches the chest's goods by taking the chest up and setting it again"""
    b = BP(); E(b, "electric-mining-drill", x, y, 4, w=3, h=3); E(b, "steel-chest", x+3, y+1); E(b, "solar-panel", x, y-4, w=3, h=3); E(b, "medium-electric-pole", x+3, y); walk(g, x+6, y); print(paste_on(g, "vulcanus", b)); return L.ghosts(g, 60)
def fetchchest(g, x, y, least, limit=3600):
    p = f"{V}.find_entity('steel-chest',{{{x+3.5},{y+1.5}}})"; print("chest", g.until(f"{p} and {p}.get_item_count()>={least}", limit, 20, "chest")); walk(g, x+6, y); spid(g, "requests", "clear", "construction-robot=10:10", "trash=no")
    g.lua(f"{p}.order_deconstruction(F)"); g.until(f"{p}==nil", 200, 5, "chest up"); L.calm(g, 60); b = BP(); E(b, "steel-chest", x+3, y+1); paste_on(g, "vulcanus", b); L.ghosts(g, 60)
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    robots(g); goods = {"electric-mining-drill": 1, "solar-panel": 1, "steel-chest": 1, "medium-electric-pole": 2}
    gather(g, 170); wait(g, "tungsten-carbide", 30)
    mine(g, *CALCITE, "calcite"); wait(g, "calcite-processing", 1200); gather(g, 330); fetchchest(g, *CALCITE, 100); unload(g); print(net(g, "calcite", "tungsten-ore", "carbon", "steel-plate"), flush=True)
    vset(g, 0, steam=15000); vset(g, 5, tungsten_carbide=70, lubricant=20)
    g.until(f"{NET}.get_item_count('tungsten-carbide')>=50", 1800, 10, "50 carbide"); print(g.clock(), net(g, "tungsten-carbide", "carbon"), flush=True); vset(g, 5, foundry=1)
    for _ in range(40):
        g.run(10)
        if g.lua(f"local a={V}.find_entities_filtered{{name='assembling-machine-2',force=F}}[1] rcon.print(a.get_recipe() and a.get_recipe().name or '-')") == "foundry": door(g); g.run(5)
        if net(g, "foundry")["foundry"]: break
    wait(g, "foundry", 60); vset(g, 5, foundry=0, lubricant=0); b = works(True); print(paste_on(g, "vulcanus", b)); spid(g, "requests", "clear", "construction-robot=10:10", "foundry=1:1"); L.ghosts(g, 200);  spid(g, "requests", "clear", "construction-robot=10:10")
    vset(g, 0, steam=15000, carbon=60); vset(g, 5, tungsten_carbide=60); vset(g, 15, molten_iron=2000, molten_copper=4000, big_mining_drill=1); wait(g, "big-mining-drill", 60)
    for _ in range(24):      # the machine pushes its rest of lubricant back into the door when the recipe goes: flush after that, not before
        g.run(5)
        if g.lua(f"local a={V}.find_entities_filtered{{name='assembling-machine-2',force=F}}[1] rcon.print(a.get_recipe() and a.get_recipe().name or '-')") == "tungsten-carbide": g.run(1); door(g, lube=True); break
    wait(g, "tungsten-steel", 1800)
    vset(g, 15, big_mining_drill=0, tungsten_plate=40); wait(g, "metallurgic-science-pack", 1800); vset(g, 15, metallurgic_science_pack=500)
    print(g.clock(), net(g, "metallurgic-science-pack", "calcite", "tungsten-ore", "copper-ore", "carbon"))
