"""BENCH, free: the station over Vulcanus in a game of its own (.game/look), its pack and parts given by script, to see it build itself and make packs."""
import sys; sys.path.insert(0, '.')
from fk.planner.game import attach
import subprocess
g = attach('.game/look')
print(g.lua("""local f=game.forces.player for _,n in ipairs{'rocket-silo','space-platform','space-science-pack','physical-projectile-damage-1','physical-projectile-damage-2','weapon-shooting-speed-1','weapon-shooting-speed-2'} do f.technologies[n].researched=true end
for _,p in pairs(f.platforms) do p.destroy() end
local p=f.create_space_platform{name='bench',planet='vulcanus',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() rcon.print(p.surface.name)
local h=p.hub for n,c in pairs{['space-platform-foundation']=200,['asteroid-collector']=3,crusher=2,['assembling-machine-2']=2,['solar-panel']=10,['medium-electric-pole']=9,inserter=21,['electric-furnace']=1,['gun-turret']=5,['iron-plate']=2000,carbon=100} do h.insert{name=n,count=c} end rcon.print(p.surface.name..' '..serpent.line(h.position))"""))
s = g.lua("local n for _,p in pairs(game.forces.player.platforms) do if p.surface then n=p.surface.name end end rcon.print(n)").strip()
H = "for _,p in pairs(game.forces.player.platforms) do local h=p.hub rcon.print(h and h.valid and ('hub health '..h.health..' tiles '..p.surface.count_tiles_filtered{name='space-platform-foundation'}) or 'hub gone') end"
t = g.tick if not callable(g.tick) else g.tick()
for m in (10, 30): g.run_to(t + 3600 * m); print(m, 'min bare:', g.lua(H).strip(), flush=True)
def paste(n):
    r = subprocess.run(f"python -m fk paste --sim --folder .game/look challenge/out/{n}.fkp @0,0 ghosts on {s}", shell=True, capture_output=True, text=True); print(r.stdout[-900:], r.stderr[-500:], flush=True)
paste('guns')
print(subprocess.run(f'python -m fk wire --sim --folder .game/look @-1,-1 space-platform-hub @-4,4 inserter red on {s}', shell=True, capture_output=True, text=True))
t = g.tick if not callable(g.tick) else g.tick()
g.run_to(t + 3600 * 4); paste('station'); print(g.lua("ARGS={kv={name='bench'},words={}} "+open('challenge/lua/dedup.lua').read()).strip()); t += 3600 * 4
for i in range(1, 5):
    g.run_to(t + 3600 * 8 * i)
    print(8 * i, 'min', g.lua(open('challenge/lua/plat.lua').read()).strip(), flush=True)
print(g.lua("for _,p in pairs(game.forces.player.platforms) do for _,e in pairs(p.surface.find_entities_filtered{name={'asteroid-collector','crusher','assembling-machine-2','inserter'}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(e.status)) end end for k,v in pairs(defines.entity_status) do if v==1 or v==2 or v==5 then rcon.print(k..' '..v) end end"))
