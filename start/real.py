"""The run itself, as a player's actions. python real.py FOLDER STEP... : each step reads the game, does what a player would do by hand (paste, ask for goods, wire, set a route) and prints what the game says.
   Nothing here makes an item: after kit.lua everything is built by robots, silos and the platform's hub from what the base holds."""
import json, os, subprocess, sys; ROOT = "/home/runner/factorio-toolkit"; HERE = os.path.dirname(os.path.abspath(__file__))
F = sys.argv[1]
def fk(*w): r = subprocess.run([sys.executable, "-m", "fk", *w], cwd=ROOT, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
def lua(t):
    f = f"/tmp/real.{os.path.basename(F)}.lua"; open(f, "w").write(t); return fk("game", "--file", f, "x", "--sim", "--folder", F)
def go(t): fk("sim", "run", t, "--folder", F)
PASTE = r'''local s=%s local F=game.forces.player local inv=game.create_inventory(1) inv.insert("blueprint") local b=inv[1] b.import_stack([==[%s]==]) local dx,dy=0,0
local function put(at) return b.build_blueprint{surface=s,force=F,position=at,build_mode=defines.build_mode.forced,skip_fog_of_war=false} end
-- a blueprint is held by its middle: paste once, see how far off it lies, take the ghosts away, paste where it belongs
local mine={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do mine[e.unit_number or 0]=true end
local g=put({0,0}) local vote,best={},nil for _,w in ipairs(b.get_blueprint_entities()) do if w.name=="fusion-reactor" or w.name=="rocket-silo" or w.name=="roboport" then for _,e in pairs(g) do if e.valid and e.type=="entity-ghost" and e.ghost_name==w.name then local k=(e.position.x-w.position.x)..","..(e.position.y-w.position.y) vote[k]=(vote[k] or 0)+1 if not best or vote[k]>best[3] then best={e.position.x-w.position.x,e.position.y-w.position.y,vote[k]} end end end end end
for _,e in pairs(g) do if e.valid then e.destroy() end end if not best then rcon.print("could not be placed: "..#g) return end
g=put({-best[1],-best[2]}) rcon.print("pasted "..#g.." ghosts, moved "..-best[1]..","..-best[2]) inv.destroy()'''
SHIP = 'local p for _,q in pairs(game.forces.player.platforms) do if q.name=="Dart" then p=q end end if not (p and p.hub) then rcon.print("no hub yet") return end '
def paste(f, where='game.surfaces.nauvis'): return lua(PASTE % (where, open(f).read().strip()))
LEFT = r'''local s=%s local c={} local n=0 for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost","item-request-proxy"}}) do local k=e.type=="item-request-proxy" and "requests" or e.ghost_name c[k]=(c[k] or 0)+1 n=n+1 end
local F=game.forces.player local net=F.logistic_networks.nauvis local st={} for k,v in pairs(defines.entity_status) do st[v]=k end local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={"rocket-silo","fusion-reactor","fusion-generator"}}) do local k=e.name.." "..(st[e.status] or "?") o[k]=(o[k] or 0)+1 end
rcon.print("tick "..game.tick.." left "..n.." "..serpent.line(c,{comment=false}).." | "..serpent.line(o,{comment=false}).." launched "..F.rockets_launched)'''
def left(where='game.surfaces.nauvis'): return lua(LEFT % where)
STEPS = {}
def step(f): STEPS[f.__name__] = f; return f
@step
def power(): print(paste(HERE + "/out/power.txt"))
@step
def silos(): print(paste(HERE + "/out/silos.txt"))
@step
def look(): print(left())
@step
def run(): go(sys.argv[3]); print(left())
@step
def platform(): print(lua('local p=game.forces.player.create_space_platform{name="Dart",planet="nauvis",starter_pack="space-platform-starter-pack"} rcon.print(p and "asked for" or "refused")'))
ORDER = r'''local h=p.hub local L=h.get_logistic_sections() local sec=L.get_section(1) or L.add_section() for i=1,sec.filters_count do sec.clear_slot(i) end local n=0
for i,w in ipairs(helpers.json_to_table('%s')) do sec.set_slot(i,{value={type="item",name=w.name,quality=w.quality,comparator="="},min=w.want,import_from="nauvis",minimum_delivery_count=math.min(w.per,w.want)}) n=n+1 end rcon.print("asked for "..n.." things")'''
@step
def order():
    o = json.load(open(HERE + "/out/orders.json")); which = o[sys.argv[3]]; print(lua(SHIP + ORDER % json.dumps([dict(w, want=w["count"]) for w in which])))
@step
def hull(): print(paste(HERE + "/../ship/out/" + sys.argv[3] + ".txt", '(function() for _,q in pairs(game.forces.player.platforms) do if q.name=="Dart" then return q.surface end end end)()'))
HUB = SHIP + r'''local s=p.surface local c={} local n=0 for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost","item-request-proxy"}}) do local k=e.type=="item-request-proxy" and "requests" or e.ghost_name c[k]=(c[k] or 0)+1 n=n+1 end
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end local o={} for _,e in pairs(s.find_entities_filtered{name={"fusion-reactor","fusion-generator","solar-panel","cryogenic-plant","assembling-machine-3"}}) do local k=e.name.." "..(st[e.status] or "?") o[k]=(o[k] or 0)+1 end
local i={} for _,x in pairs(p.hub.get_inventory(1).get_contents()) do i[#i+1]=x.name..x.count end rcon.print("tick "..game.tick.." at "..tostring(p.space_location and p.space_location.name).." tiles "..s.count_tiles_filtered{name="space-platform-foundation"}.." left "..n.." "..serpent.line(c,{comment=false}).."\n  "..serpent.line(o,{comment=false}).."\n  hub free "..p.hub.get_inventory(1).count_empty_stacks()..": "..table.concat(i," "))'''
@step
def hub(): print(lua(HUB)); print(left())
if __name__ == "__main__": STEPS[sys.argv[2]]()
