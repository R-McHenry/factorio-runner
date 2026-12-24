"""The run itself, as a player's actions. python real.py FOLDER STEP... : each step reads the game, does what a player would do by hand (paste, ask for goods, wire, set a route) and prints what the game says.
   Nothing here makes an item: after kit.lua everything is built by robots, silos and the platform's hub from what the base holds."""
import json, os, subprocess, sys; ROOT = "/home/runner/factorio-toolkit"; HERE = os.path.dirname(os.path.abspath(__file__))
F = sys.argv[1]
def fk(*w): r = subprocess.run([sys.executable, "-m", "fk", *w], cwd=ROOT, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
def lua(t):
    f = f"/tmp/real.{os.path.basename(F)}.{os.getpid()}.lua"; open(f, "w").write(t); return fk("game", "--file", f, "x", "--sim", "--folder", F)
def go(t): fk("sim", "run", t, "--folder", F)
PASTE = r'''local s=%s local F=game.forces.player local inv=game.create_inventory(1) inv.insert("blueprint") local b=inv[1] b.import_stack([==[%s]==]) local dx,dy=0,0
local function put(at) return b.build_blueprint{surface=s,force=F,position=at,build_mode=defines.build_mode.forced,skip_fog_of_war=false} end
-- a blueprint is held by its middle: paste once, see how far off it lies, take the ghosts away, paste where it belongs
local mine={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do mine[e.unit_number or 0]=true end
local known=%s if known then local g=put(known) rcon.print("pasted over: "..#g.." ghosts") return end local g=put({0,0}) local vote,best={},nil for _,w in ipairs(b.get_blueprint_entities()) do if w.name=="fusion-reactor" or w.name=="rocket-silo" or w.name=="roboport" then for _,e in pairs(g) do if e.valid and e.type=="entity-ghost" and e.ghost_name==w.name then local k=(e.position.x-w.position.x)..","..(e.position.y-w.position.y) vote[k]=(vote[k] or 0)+1 if not best or vote[k]>best[3] then best={e.position.x-w.position.x,e.position.y-w.position.y,vote[k]} end end end end end
for _,e in pairs(g) do if e.valid then e.destroy() end end if not best then rcon.print("could not be placed: "..#g) return end
g=put({-best[1],-best[2]}) rcon.print("pasted "..#g.." ghosts, moved "..-best[1]..","..-best[2]) inv.destroy()'''
SHIP = 'local p for _,q in pairs(game.forces.player.platforms) do if q.name=="Dart" then p=q end end if not (p and p.hub) then rcon.print("no hub yet") return end '
def paste(f, where='game.surfaces.nauvis', known='nil'): return lua(PASTE % (where, open(f).read().strip(), known))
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
ORDER = r'''local h=p.hub local L=h.get_logistic_sections() local sec for _,q in pairs(L.sections) do if q.is_manual then sec=q break end end sec=sec or L.add_section() for i=1,sec.filters_count do sec.clear_slot(i) end local n=0
for i,w in ipairs(helpers.json_to_table('%s')) do sec.set_slot(i,{value={type="item",name=w.name,quality=w.quality,comparator="="},min=w.want,import_from="nauvis",minimum_delivery_count=math.min(w.per,math.ceil(w.want/2))}) n=n+1 end rcon.print("asked for "..n.." things")'''
@step
def order():
    o = json.load(open(HERE + "/out/orders.json")); which = sum((o[k] for k in sys.argv[3].split('+')), []); print(lua(SHIP + ORDER % json.dumps([dict(w, want=w["count"]) for w in which])))
@step
def hull():
    """FOLDER hull stage1|ship: the first paste finds the offset (the bare hub is all that stands), the later ones keep it: an eye measure over standing parts goes wrong"""
    keep = f"{ROOT}/{F}/shift.txt"; first = sys.argv[3] == "stage1" and not os.path.exists(keep)
    a = paste(HERE + "/../ship/out/" + sys.argv[3] + ".txt", '(function() for _,q in pairs(game.forces.player.platforms) do if q.name=="Dart" then return q.surface end end end)()', "nil" if first else "{%s}" % open(keep).read()); print(a)
    if first: open(keep, "w").write(a.split("moved ")[1].split()[0])
BARRELS = SHIP + r'''local s=p.surface local e for _,q in pairs(s.find_entities_filtered{name="assembling-machine-3"}) do local r=q.get_recipe() if r and r.name=="empty-fluoroketone-cold-barrel" then e=q end end
if not e then rcon.print("no emptying machine") return end if #s.find_entities_filtered{type="item-request-proxy",position=e.position,radius=1}>0 then rcon.print("one is on its way") return end
local x=s.create_entity{name="item-request-proxy",position=e.position,force=p.force,target=e,modules={{id={name="fluoroketone-cold-barrel",quality="normal"},items={in_inventory={{inventory=defines.inventory.crafter_input,stack=0,count=10}}}}}} rcon.print(x and "ten barrels asked for" or "refused")'''
@step
def barrels():
    """a player's hand order: ten barrels from the hub's store into the machine that empties them, as often as told"""
    for i in range(int(sys.argv[3])): a = lua(BARRELS); go("6s")
    print(a); print(lua(HUB))
WIRE = SHIP + r'''local s=p.surface local h=p.hub local hw=h.get_wire_connector(defines.wire_connector_id.circuit_red,true) local far=0 local done={h} local subs=s.find_entities_filtered{name="substation"}
while #subs>0 do local bi,bj,bd for i,a in ipairs(subs) do for j,b in ipairs(done) do local d=(a.position.x-b.position.x)^2+(a.position.y-b.position.y)^2 if not bd or d<bd then bi,bj,bd=i,j,d end end end local a,b=subs[bi],done[bj] if not a.get_wire_connector(1,true).connect_to(b.get_wire_connector(1,true)) then far=far+1 end done[#done+1]=a table.remove(subs,bi) end
for _,e in pairs(s.find_entities_filtered{name="pump"}) do local bb,bd for _,b in ipairs(done) do local d=(e.position.x-b.position.x)^2+(e.position.y-b.position.y)^2 if not bd or d<bd then bb,bd=b,d end end if not e.get_wire_connector(1,true).connect_to(bb.get_wire_connector(1,true)) then far=far+1 end
 local c=e.get_or_create_control_behavior() c.circuit_enable_disable=true c.circuit_condition={first_signal={type="virtual",name="signal-V"},comparator="<",constant=%d} end h.get_or_create_control_behavior().read_speed=true rcon.print("speed limit %d, wires that did not reach: "..far)'''
@step
def until():
    """FOLDER until ship|pad MINUTES: runs on, a minute at a time, till nothing is left to build there"""
    for i in range(int(sys.argv[4])):
        go("60s"); a = lua(HUB) if sys.argv[3] == "ship" else left()
        if " left 0 " in a: break
    print(a); print(left())
@step
def limit(): v = int(sys.argv[3]); print(lua(WIRE % (v, v)))
ROUTE = SHIP + r'''p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="time",compare_type="and",ticks=3600}}}}} p.paused=false p.get_schedule().go_to_station(1) rcon.print("route set; "..tostring(p.state))'''
READY = SHIP + r'''local i=p.hub.get_inventory(1) local lo=1 for _,e in pairs(p.surface.find_entities_filtered{name="thruster"}) do for _,k in pairs{"thruster-fuel","thruster-oxidizer"} do lo=math.min(lo,e.get_fluid_count(k)/1000) end end local short={} local n=0
for _,w in ipairs(helpers.json_to_table('%s')) do local a=i.get_item_count{name=w.name,quality=w.quality} if a<w.want*0.95 then short[w.name]=a.."/"..w.want n=n+1 end end
rcon.print((n==0 and lo>0.8 and i.get_item_count("explosive-rocket")>=%d and "READY " or "waiting ")..game.tick.." tanks "..string.format("%%.2f",lo).." rockets "..i.get_item_count("explosive-rocket").." rounds "..i.get_item_count("railgun-ammo").." mags "..i.get_item_count("firearm-magazine").." free "..i.count_empty_stacks().." short "..serpent.line(short,{comment=false}))'''
@step
def ready():
    """FOLDER ready ROCKETS MINUTES: waits until the spares are aboard, the engines' tanks full and so many rockets made"""
    want = [dict(name=n, quality=q, want=w) for n, q, w in (("space-platform-foundation", "normal", 3400), ("stone-wall", "legendary", 1450), ("asteroid-collector", "legendary", 95), ("ice", "normal", 1), ("railgun-turret", "legendary", 190), ("repair-pack", "normal", 3200), ("carbon", "normal", 250), ("iron-ore", "normal", 550), ("railgun-ammo", "normal", 200), ("thruster", "legendary", 40))]
    for i in range(int(sys.argv[4])):
        go("60s"); a = lua(READY % (json.dumps(want), int(sys.argv[3]))); print(a, flush=True)
        if a.startswith("READY"): break
@step
def rockets(): print(lua(open(HERE + '/rockets.lua').read() % int(sys.argv[3])))
@step
def sulfur(): print(lua(open(HERE + '/sulfur.lua').read() % (int(sys.argv[3]), int(sys.argv[4]))))      # FOLDER sulfur S C: the two limits of the carbon crushers
@step
def depart(): print(lua(ROUTE))
FLY = SHIP + r'''local s=p.surface local miss={} local g,t=0,0 for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do if e.type=="tile-ghost" then t=t+1 else g=g+1 miss[#miss+1]=e.ghost_name.."@"..math.floor(e.position.x-p.hub.position.x)..","..math.floor(e.position.y-p.hub.position.y) end end local i=p.hub.get_inventory(1) local dry={} for _,e in pairs(s.find_entities_filtered{type="ammo-turret"}) do if e.get_inventory(defines.inventory.turret_ammo).is_empty() then dry[e.name]=(dry[e.name] or 0)+1 end end local c=p.space_connection
local st={} for k,v in pairs(defines.space_platform_state) do st[v]=k end rcon.print("tick "..game.tick.." "..st[p.state].." at "..tostring(p.space_location and p.space_location.name).." on "..tostring(c and c.name).." d "..string.format("%%.4f",p.distance or 0).." v "..math.floor(p.speed*60).." tiles "..s.count_tiles_filtered{name="space-platform-foundation"}.." lost "..g.."+"..t.." hub "..p.hub.health.." rounds "..i.get_item_count("railgun-ammo").." rockets "..i.get_item_count("explosive-rocket").." mags "..i.get_item_count("firearm-magazine").." Fe "..i.get_item_count("iron-ore").." C "..i.get_item_count("carbon").." Cu "..i.get_item_count("copper-ore").." floor "..i.get_item_count("space-platform-foundation").." walls "..i.get_item_count{name="stone-wall",quality="legendary"}.." coll "..i.get_item_count{name="asteroid-collector",quality="legendary"}.." rails "..i.get_item_count{name="railgun-turret",quality="legendary"}.." S "..i.get_item_count("sulfur").." free "..i.count_empty_stacks().." repair "..i.get_item_count("repair-pack").." dry "..serpent.line(dry,{comment=false})..(g>0 and " missing "..table.concat(miss," ",1,math.min(g,12)) or ""))'''
SPEED = json.loads(os.environ.get("SPEED", "[[0,300],[0.15,250],[0.3,0]]"))
LOW, HIGH = [int(x) for x in os.environ.get("BAND", "200,270").split(",")]
@step
def fly():
    """FOLDER fly STEP COUNT: lets the game run and writes a line a step to log.txt"""
    edge = False; now = 0
    for i in range(int(sys.argv[4])):
        go(sys.argv[3]); lua(open(HERE + '/tend.lua').read()); a = lua(FLY.replace("%%", "%")); print(a, flush=True); open(f"/tmp/fly.{os.path.basename(F)}", "a").write(a + "\n")
        if not edge and "on solar-system-edge-shattered-planet" in a: edge = True; print(lua(open(HERE + '/rockets.lua').read() % 2000), lua(open(HERE + '/sulfur.lua').read() % (1000, 400)), flush=True)      # rocks enough from here on: make rockets again; carbon back to its limit, or it fills the hub and the ammunition can not come in
        if "on solar-system-edge-shattered-planet" in a:        # slower where the rocks lie thicker: what the works make a second must be enough for what is met a second (NOTES, fifth round)
            d = float(a.split(" d ")[1].split()[0]); v = [s for at, s in SPEED if d >= at][-1]
            if v == 0: S = int(a.split(" S ")[1].split()[0]); v = 5 * round((LOW + (HIGH - LOW) * max(0, min(1, (850 - S) / 700))) / 5)      # steer by the sulfur in store: rocks are food as well as harm
            if v != now: now = v; print(lua(WIRE % (v, v)), flush=True)
        if "no hub" in a or "at shattered" in a: break
        if len(sys.argv) > 5 and i % int(sys.argv[5]) == int(sys.argv[5]) - 1 and int(a.split(" lost ")[1].split("+")[0]) < 9: fk("sim", "save", sys.argv[6] + "abc"[i // int(sys.argv[5]) % 3], "--folder", F)      # a player's own saves, three in turn
HUB = SHIP + r'''local s=p.surface local c={} local n=0 for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost","item-request-proxy"}}) do local k=e.type=="item-request-proxy" and "requests" or e.ghost_name c[k]=(c[k] or 0)+1 n=n+1 end
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end local o={} for _,e in pairs(s.find_entities_filtered{name={"fusion-reactor","fusion-generator","solar-panel","cryogenic-plant","assembling-machine-3"}}) do local k=e.name.." "..(st[e.status] or "?") o[k]=(o[k] or 0)+1 end
local i={} for _,x in pairs(p.hub.get_inventory(1).get_contents()) do i[#i+1]=x.name..x.count end rcon.print("tick "..game.tick.." at "..tostring(p.space_location and p.space_location.name).." tiles "..s.count_tiles_filtered{name="space-platform-foundation"}.." left "..n.." "..serpent.line(c,{comment=false}).."\n  "..serpent.line(o,{comment=false}).."\n  hub free "..p.hub.get_inventory(1).count_empty_stacks()..": "..table.concat(i," "))'''
@step
def hub(): print(lua(HUB)); print(left())
if __name__ == "__main__": STEPS[sys.argv[2]]()
