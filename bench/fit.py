"""BENCH: builds the ship from its own blueprint string in a private game (ghosts, all at once revived), stocks the hub, puts it on the last leg and watches.
   launch(bench, string, stock, know, at) ; look(bench) -> dict"""
import json, os, subprocess, sys
ROOT = "/home/runner/factorio-toolkit"
def fk(*w):
    r = subprocess.run([sys.executable, "-m", "fk", *w], cwd=ROOT, capture_output=True, text=True); return (r.stdout + r.stderr).strip()
def lua(bench, text, tag="f"):
    f = f"/tmp/{bench}.{tag}.lua"; open(f, "w").write(text); return fk("game", "--file", f, "x", "--sim", "--folder", f".game/{bench}")
def go(bench, t): fk("sim", "run", t, "--folder", f".game/{bench}")
BUILD = r'''
local F=game.forces.player local know=helpers.json_to_table('%s') local stock=helpers.json_to_table('%s')
if %s then for _,p in pairs(F.platforms) do p.destroy(1) end F.research_all_technologies() for k,v in pairs(know) do F.technologies[k].level=v+1 end end
local p=F.create_space_platform{name="%s",planet="nauvis",starter_pack="space-platform-starter-pack"} p.apply_starter_pack() local s=p.surface
local t={} for x=-6,6 do for y=-6,6 do if x<-4 or x>3 or y<-4 or y>3 then t[#t+1]={name="empty-space",position={x,y}} end end end s.set_tiles(t)
local inv=game.create_inventory(1) inv.insert("blueprint") local b=inv[1] b.import_stack([==[%s]==])
local tt={} local ox,oy
for _,q in pairs(b.get_blueprint_tiles()) do tt[#tt+1]={name=q.name,position=q.position} end s.set_tiles(tt)
-- where does the game put it? build once, see where the first piece lies, build again moved by that
local function build(at) return b.build_blueprint{surface=s,force=F,position=at,build_mode=defines.build_mode.forced,skip_fog_of_war=false} end
local g=build({0,0}) local d local vote={}      -- the shift most pieces agree on
for i,want in ipairs(b.get_blueprint_entities()) do if want.name=="fusion-reactor" or want.name=="railgun-turret" or want.name=="foundry" then for _,e in pairs(g) do if e.valid and e.type=="entity-ghost" and e.ghost_name==want.name then local k=(e.position.x-want.position.x)..","..(e.position.y-want.position.y) vote[k]=(vote[k] or 0)+1 if not d or vote[k]>d[3] then d={e.position.x-want.position.x,e.position.y-want.position.y,vote[k]} end end end end end
for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do e.destroy() end
g=build({-d[1],-d[2]}) local n,bad=0,{}
local wantn=#b.get_blueprint_entities() local got=#g
for _,e in pairs(g) do if e.valid and (e.type=="entity-ghost" or e.type=="tile-ghost") then local name,pos=e.ghost_name,e.position local _,plan=pcall(function() return e.insert_plan end) if type(plan)~='table' then plan={} end local _,r=e.revive{raise_revive=false}
  if r and r.valid then n=n+1 for _,i in pairs(plan) do for _,w in pairs(i.items.in_inventory) do r.get_inventory(w.inventory)[w.stack+1].set_stack{name=i.id.name,quality=i.id.quality or "normal",count=w.count or 1} end end
  else bad[name]=(bad[name] or 0)+1 end end end
local h=p.hub.get_inventory(1) for k,v in pairs(stock) do local c=h.insert{name=k,count=v} if c<v then bad["stock "..k]=v-c end end
for _,e in pairs(s.find_entities_filtered{type="entity-ghost"}) do bad["ghost "..e.ghost_name]=(bad["ghost "..e.ghost_name] or 0)+1 end
rcon.print("built "..n.." of "..wantn.." offset "..d[1]..","..d[2].." bad "..serpent.line(bad).." slots "..#h.." tiles "..s.count_tiles_filtered{name="space-platform-foundation"})
if %s>0 then p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false p.space_connection="solar-system-edge-shattered-planet" p.distance=%s end
'''
def launch(bench, string, stock, know, at=0, name="ship", fresh=True): return lua(bench, BUILD % (json.dumps(know), json.dumps(stock), "true" if fresh else "false", name, string, at, at))
LOOK = r'''local F=game.forces.player local o={}
for _,p in pairs(F.platforms) do local s=p.surface local r={name=p.name} o[#o+1]=r if not (s and p.hub) then r.lost=true else local st=F.get_item_production_statistics(s)
 r.tick=game.tick r.d=p.distance r.v=p.speed*60 r.at=p.space_location and p.space_location.name r.hub=p.hub.health r.used=st.output_counts r.made=st.input_counts r.tiles=s.count_tiles_filtered{name="space-platform-foundation"} r.n={} r.ghost={}
 for _,e in pairs(s.find_entities_filtered{force=F}) do if e.type=="entity-ghost" then r.ghost[e.ghost_name]=(r.ghost[e.ghost_name] or 0)+1 else r.n[e.name]=(r.n[e.name] or 0)+1 end end
 r.dry={} for _,e in pairs(s.find_entities_filtered{type="ammo-turret"}) do if e.get_inventory(defines.inventory.turret_ammo).is_empty() then r.dry[e.name]=(r.dry[e.name] or 0)+1 end end
 r.hold={} for _,c in pairs(p.hub.get_inventory(1).get_contents()) do r.hold[c.name]=(r.hold[c.name] or 0)+c.count end r.free=p.hub.get_inventory(1).count_empty_stacks() end end rcon.print(helpers.table_to_json(o))'''
def look(bench): return json.loads(lua(bench, LOOK, "l").splitlines()[0])
KNOW = {"railgun-damage-1": 1, "railgun-shooting-speed-1": 8, "physical-projectile-damage-7": 16, "laser-weapons-damage-7": 13, "stronger-explosives-7": 16}; KNOW.update(json.loads(os.environ.get("KNOW", "{}")))      # KNOW: other research levels to try
LEND = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="%s" then p=q end end local s=p.surface local F=game.forces.player
local want=helpers.json_to_table('%s')
for _,w in ipairs(want) do local old=s.find_entities_filtered{position={w[1]+0.5,w[2]+0.5},radius=0.2,name="pipe"}[1] if old then old.destroy() end
 local q=s.create_entity{name="infinity-pipe",position={w[1]+0.5,w[2]+0.5},force=F} q.set_infinity_pipe_filter{name=w[3],percentage=w[4],mode="exactly"} end
if %s then local e=s.create_entity{name="electric-energy-interface",position={%d,%d},force=F} e.power_production=1e9 e.electric_buffer_size=1e10 e.energy=1e10 end rcon.print("lent")'''
def lend(bench, pipes, power=None, name="ship"): return lua(bench, LEND % (name, json.dumps(pipes), "true" if power else "false", *(power or (0, 0))), "lend")
TOP = r'''for _,p in pairs(game.forces.player.platforms) do if p.hub then local h=p.hub.get_inventory(1) for k,v in pairs(helpers.json_to_table('%s')) do local c=h.get_item_count(k) if c<v then h.insert{name=k,count=v-c} end end end end'''
MEND = r'''local p for _,q in pairs(game.forces.player.platforms) do if q.name=="%s" then p=q end end if not (p and p.hub) then rcon.print("LOST") return end local s=p.surface local F=game.forces.player
local n=0 for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do if e.type=="tile-ghost" or e.ghost_name~="electric-energy-interface" then n=n+1 end e.destroy() end
local inv=game.create_inventory(1) inv.insert("blueprint") inv[1].import_stack([==[%s]==]) inv[1].build_blueprint{surface=s,force=F,position={%s},build_mode=defines.build_mode.forced,skip_fog_of_war=false} inv.destroy()
local m=0 local o={} for _,e in pairs(s.find_entities_filtered{type={"entity-ghost","tile-ghost"}}) do m=m+1 end rcon.print("ghosts "..n.." -> "..m)'''
def mend(bench, string, at="0,12", name="ship"):
    """what a player does with the blueprint in hand: takes the stale ghosts away and pastes the ship over itself"""
    return lua(bench, MEND % (name, string, at), "mend")
GO = r'''for _,p in pairs(game.forces.player.platforms) do if p.name=="%s" then p.schedule={current=1,records={{station="shattered-planet",wait_conditions={{type="inactivity",compare_type="and",ticks=3600}}}}} p.paused=false p.space_connection="solar-system-edge-shattered-planet" p.distance=%s end end'''
def depart(bench, at, name="ship"): return lua(bench, GO % (name, at), "go")
def topup(bench, stock): return lua(bench, TOP % json.dumps(stock), "top")
