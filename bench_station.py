"""BENCH, free: the station over Vulcanus in a game of its own (.game/look), its pack and parts given by script, to see it build itself,
hold out against asteroids and make packs. The timing is the real one's: a bare hub first, then the guns, then the rest."""
import sys, subprocess; sys.path.insert(0, '.')
from fk.planner.game import attach
g = attach('.game/look')
T = lambda: g.tick if not callable(g.tick) else g.tick()
def lua(f, **kv): return g.lua("ARGS={words={},kv={" + ",".join(f"{k}='{v}'" for k, v in kv.items()) + "}} " + open(f'challenge/{f}').read()).strip()
def give(**kv): g.lua("local h for _,p in pairs(game.forces.player.platforms) do if p.name=='bench' and p.hub and p.hub.valid then h=p.hub end end " + "".join(f"h.insert{{name='{k.replace('_', '-')}',count={v}}} " for k, v in kv.items()))
print(g.lua("""local f=game.forces.player for _,n in ipairs{'construction-robotics','rocket-silo','space-platform','space-science-pack','physical-projectile-damage-1','physical-projectile-damage-2','weapon-shooting-speed-1','weapon-shooting-speed-2'} do f.technologies[n].researched=true end
for _,p in pairs(f.platforms) do p.destroy(1) end"""))
g.run_to(T() + 120)
s = g.lua("local p=game.forces.player.create_space_platform{name='bench',planet='vulcanus',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() rcon.print(p.surface.name)").strip()
def paste(n):
    print(lua(f'out/{n}_floor.lua', name='bench')); r = subprocess.run(f"python -m fk paste --sim --folder .game/look challenge/out/{n}.fkp @0,0 ghosts on {s}", shell=True, capture_output=True, text=True); print(r.stdout.split("\n")[1], r.stderr[-300:], flush=True)
g.run_to(T() + 3600 * 15); print('bare 15 min', flush=True)
give(iron_plate=1000, space_platform_foundation=150, gun_turret=5, inserter=8, medium_electric_pole=8, solar_panel=4, assembling_machine_2=1); paste('guns')
subprocess.run(f'python -m fk wire --sim --folder .game/look @-1,-1 space-platform-hub @-4,4 inserter red on {s}', shell=True, capture_output=True)
g.run_to(T() + 3600 * 12); print('guns 12 min', lua('lua/plat.lua')[:300], flush=True)
give(iron_plate=1000, carbon=200, space_platform_foundation=250, inserter=24, medium_electric_pole=6, solar_panel=11, assembling_machine_2=2, asteroid_collector=5, crusher=3, electric_furnace=2, gun_turret=3, repair_pack=100); paste('station')
STAT = "for _,p in pairs(game.forces.player.platforms) do if p.name=='bench' and p.surface then local st=game.forces.player.get_item_production_statistics(p.surface) local r={} for _,n in ipairs{'ice','iron-ore','space-science-pack','firearm-magazine','oxide-asteroid-chunk','metallic-asteroid-chunk'} do r[#r+1]=n..' '..(st.input_counts[n] or 0)..'/'..(st.output_counts[n] or 0) end rcon.print('made/used '..table.concat(r,', ')) for _,e in pairs(p.surface.find_entities_filtered{type={'asteroid-collector','furnace','assembling-machine'}}) do r=r end end end"
for i in range(9):
    if i % 2 == 1: give(iron_plate=1000)          # a rocket of iron every twenty minutes
    g.run_to(T() + 3600 * 10); print(10 * i + 10, 'min', lua('lua/plat.lua')[:330], '|', g.lua(STAT).strip(), flush=True)
