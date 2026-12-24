"""BENCH, free: the station over Vulcanus in a game of its own (.game/look), its pack and parts given by script, to see it build itself and make packs."""
import sys; sys.path.insert(0, '.')
from fk.planner.game import attach
import subprocess
g = attach('.game/look')
print(g.lua("""local f=game.forces.player for _,n in ipairs{'rocket-silo','space-platform','space-science-pack'} do f.technologies[n].researched=true end
for _,p in pairs(f.platforms) do p.destroy() end
local p=f.create_space_platform{name='bench',planet='vulcanus',starter_pack='space-platform-starter-pack'} p.apply_starter_pack()
local h=p.hub for n,c in pairs{['space-platform-foundation']=160,['asteroid-collector']=3,crusher=1,['assembling-machine-2']=2,['solar-panel']=8,['medium-electric-pole']=8,inserter=15,['gun-turret']=5,['iron-plate']=400,carbon=100} do h.insert{name=n,count=c} end rcon.print(p.surface.name..' '..serpent.line(h.position))"""))
s = g.lua("for _,p in pairs(game.forces.player.platforms) do rcon.print(p.surface.name) end").strip().split()[0]
r = subprocess.run(f"python -m fk paste --sim --folder .game/look challenge/out/station.fkp @0,0 ghosts on {s}", shell=True, capture_output=True, text=True); print(r.stdout[-900:], r.stderr[-500:])
print(subprocess.run(f'python -m fk wire --sim --folder .game/look @-1,-1 space-platform-hub @-4,4 inserter red on {s}', shell=True, capture_output=True, text=True))
t = g.tick if not callable(g.tick) else g.tick()
for i in range(1, 7):
    g.run_to(t + 3600 * 5 * i)
    print(5 * i, 'min', g.lua(open('challenge/lua/plat.lua').read()).strip())
print(g.lua("for _,p in pairs(game.forces.player.platforms) do for _,e in pairs(p.surface.find_entities_filtered{name={'asteroid-collector','crusher','assembling-machine-2','inserter'}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..tostring(e.status)) end end for k,v in pairs(defines.entity_status) do if v==1 or v==2 or v==5 then rcon.print(k..' '..v) end end"))
