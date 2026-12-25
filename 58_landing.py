"""Step 58: the landing. The spidertron and all goods come down in pods from the ship's hub over Vulcanus; the spider's ten robots build the base, take ore out of volcanic rocks and calcite out of a drill's chest."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *
SPOT = (-19.5, -47.5); V = "game.surfaces.vulcanus"; X, Y = SITE
EXTRA = {"steel-plate": 50, "electronic-circuit": 30, "refined-concrete": 20, "lubricant-barrel": 1, "electric-mining-drill": 3, "advanced-circuit": 10, "electric-engine-unit": 10, "carbon": 120, "construction-robot": 10, "logistic-robot": 10, "solar-panel": 1, "medium-electric-pole": 2, "steel-chest": 1}
def cargo(g): n = bill(works()); return {k: n.get(k, 0)+EXTRA.get(k, 0) for k in [*n, *EXTRA]}
SP = "(function() for _,s in pairs(game.surfaces) do local e=s.find_entities_filtered{name='spidertron'}[1] if e then return e end end end)()"
def still(g, limit=300): return g.until(f"(function() local e={SP} return e and not e.autopilot_destination end)()", limit, 5, "walk")
def walk(g, x, y): spid(g, "go", f"{x:g},{y:g}"); return still(g)
def ghosts(g, limit=300): ok = g.until(f"{V}.count_entities_filtered{{type='entity-ghost'}}==0", limit, 10, "ghosts"); return ok
def calm(g, limit=300): return g.until(f"(function() local e={SP} for _,r in pairs(e.surface.find_entities_filtered{{name='construction-robot',position=e.position,radius=60}}) do return false end return true end)()", limit, 5, "robots in")
def fromtrash(g):
    """the player's click in the spider's window: robots from the trash slots back to the trunk (they were unrequested for a moment after the landing and lay there, 199h)"""
    return g.lua(f"local e={SP} local a,b=e.get_inventory(defines.inventory.spider_trash),e.get_inventory(defines.inventory.spider_trunk) for i=1,#a do if a[i].valid_for_read then a[i].count=a[i].count-b.insert(a[i]) end end rcon.print(b.get_item_count('construction-robot'))")
def down(g, plat, goods):
    """the hub window's drop: pods of ten stacks. The spider with its robots first, then all goods beside it"""
    h = g.lua(f"for _,p in pairs(F.platforms) do if p.name=='{plat}' then local o={{}} for _,c in pairs(p.hub.get_inventory(1).get_contents()) do o[c.name]=(o[c.name] or 0)+c.count end rcon.print(helpers.table_to_json(o)) end end", js=True)
    stack = g.lua("local o={} for _,n in pairs{"+",".join(f"'{k}'" for k in goods)+"} do o[n]=prototypes.item[n].stack_size end rcon.print(helpers.table_to_json(o))", js=True)
    if h.get("spidertron"):
        print(spid(g, "drop", f"platform={plat}", f"x={SPOT[0]}", f"y={SPOT[1]}", "construction-robot=10")); g.run(30)
        print(spid(g, "deploy", "surface=vulcanus", f"x={SPOT[0]}", f"y={SPOT[1]}", "radius=8", "label=kit-spider")); spid(g, "requests", "construction-robot=10:10", "trash=no"); g.run(5); spid(g, "equip"); spid(g, "requests", "construction-robot=10:10", "trash=no"); fromtrash(g)
    lots, cur, room = [], [], 10
    for k, v in goods.items():
        v = min(v, h.get(k, 0)) if k != "construction-robot" else 0; need = -(-v//stack[k])
        while v > 0:
            if room == 0: lots.append(cur); cur, room = [], 10
            m = min(v, room*stack[k]); cur.append(f"{k}={m}"); room -= -(-m//stack[k]); v -= m
    if cur: lots.append(cur)
    for i, c in enumerate(lots): print(spid(g, "drop", f"platform={plat}", f"x={SPOT[0]+4*(i%4)-6}", f"y={SPOT[1]+5}", "spiders=0", *c)); g.run(8)
    g.run(20); print(spid(g, "empty", "radius=14")); print("emptied", g.until(f"{V}.count_entities_filtered{{name='cargo-pod-container'}}==0", 300, 5, "pods"), g.clock(), flush=True)
def clear(g, b):
    """rocks, chimneys and cliffs under the drawing go; what they hold comes along"""
    t = ",".join(f"{{{e['position']['x']},{e['position']['y']}}}" for e in b.ents)
    return g.lua(f"local s={V} local n=0 for _,p in pairs{{{t}}} do for _,e in pairs(s.find_entities_filtered{{position=p,radius=2.5,type={{'simple-entity','tree'}}}}) do if not e.to_be_deconstructed() then e.order_deconstruction(F) n=n+1 end end end rcon.print(n)")
def rocks(g, x, y, r=20):
    """the red planner over the volcanic rocks round the spider"""
    n = int(g.lua(f"local s={V} local n=0 for _,e in pairs(s.find_entities_filtered{{position={{{x},{y}}},radius={r},type='simple-entity'}}) do if e.name:find('volcanic') and not s.get_territory_for_chunk({{math.floor(e.position.x/32),math.floor(e.position.y/32)}}) then e.order_deconstruction(F) n=n+1 end end rcon.print(n)"))
    if n: g.until(f"(function() for _,e in pairs({V}.find_entities_filtered{{position={{{x},{y}}},radius={r},type='simple-entity'}}) do if e.to_be_deconstructed() then return false end end return true end)()", 400, 5, f"rocks at {x},{y}"); calm(g, 60)
    return n
def trunk(g): return g.lua(f"local e={SP} local o='' for _,c in pairs(e.get_inventory(defines.inventory.spider_trunk).get_contents()) do o=o..c.name..'='..c.count..' ' end rcon.print(math.floor(e.position.x)..','..math.floor(e.position.y)..' '..o)")
def build(g):
    b = works(); print("clear", clear(g, b)); print("paste", paste_on(g, "vulcanus", b))
    for p in [(X+x, Y+y) for x, y in ((-24, -4), (-6, -4), (8, -4), (8, 14), (-8, 14), (-24, 14), (-38, 14), (-38, -2))]+[(24, -38), (44, -34), (62, -34), (78, -34)]+[(X+4, Y+4)]: walk(g, *p); g.run(8); calm(g, 200); print(p, g.clock(), g.lua(f"rcon.print({V}.count_entities_filtered{{type='entity-ghost'}})"), flush=True)
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; plat = sys.argv[2] if len(sys.argv) > 2 else "Ship"
    if "build" not in sys.argv: down(g, plat, cargo(g))
    else: walk(g, *SPOT); spid(g, "requests", "construction-robot=10:10", "trash=no"); print("robots", fromtrash(g), spid(g, "empty", "radius=14")); print("emptied", g.until(f"{V}.count_entities_filtered{{name='cargo-pod-container'}}==0", 300, 5, "pods"))
    print(trunk(g)); build(g); print(trunk(g), g.clock())
