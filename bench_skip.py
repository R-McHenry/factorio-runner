"""BENCH, free: skip.py's ship built over Vulcanus from parts given by script, then flown to Nauvis and on to Fulgora."""
import sys, subprocess; sys.path.insert(0, '.')
from fk.planner.game import attach
g = attach('.game/look')
T = lambda: g.tick if not callable(g.tick) else g.tick()
def lua(f, **kv): return g.lua("ARGS={words={},kv={" + ",".join(f"{k}='{v}'" for k, v in kv.items()) + "}} " + open(f'challenge/{f}').read()).strip()
H = "local h for _,p in pairs(game.forces.player.platforms) do if p.name=='bench' and p.hub and p.hub.valid then h=p.hub end end "
def give(**kv): g.lua(H + "".join(f"h.insert{{name='{k.replace('_', '-')}',count={v}}} " for k, v in kv.items()))
print(g.lua("""local f=game.forces.player for _,n in ipairs{'construction-robotics','rocket-silo','space-platform','space-science-pack','space-platform-thruster','planet-discovery-vulcanus','planet-discovery-fulgora','advanced-circuit','fluid-handling'} do f.technologies[n].researched=true end
for l=1,5 do f.technologies['physical-projectile-damage-'..l].researched=true f.technologies['weapon-shooting-speed-'..l].researched=true end
for _,p in pairs(f.platforms) do p.destroy(1) end"""))
g.run_to(T() + 120)
s = g.lua("local p=game.forces.player.create_space_platform{name='bench',planet='vulcanus',starter_pack='space-platform-starter-pack'} p.apply_starter_pack() rcon.print(p.surface.name)").strip()
def paste(n):
    print(lua(f'out/{n}_floor.lua', name='bench')); r = subprocess.run(f"python -m fk paste --sim --folder .game/look challenge/out/{n}.fkp @0,0 ghosts on {s}", shell=True, capture_output=True, text=True); print(r.stdout, r.stderr[-300:], flush=True)
OUT = ['']
def status(): OUT.append(g.lua(H + """if not h then rcon.print('LOST') return end local s=h.surface local p=s.platform local n={} local en=0 for _,e in pairs(s.find_entities_filtered{force='player'}) do if e.type~='entity-ghost' then n[e.name]=(n[e.name] or 0)+1 end end
local t={} for _,e in pairs(s.find_entities_filtered{name={'storage-tank','thruster'}}) do t[#t+1]=e.name..serpent.line(e.get_fluid_contents()) end
rcon.print('state '..p.state..' at '..(p.space_location and p.space_location.name or 'space '..string.format('%.2f',p.distance or 0))..' speed '..string.format('%.2f',p.speed or 0)..' weight '..p.weight..' guns '..(n['gun-turret'] or 0)..' ghosts '..s.count_entities_filtered{type={'entity-ghost','tile-ghost'}}..' '..table.concat(t,' ')..' | '..serpent.line(h.get_inventory(1).get_contents()):gsub('quality = "normal"',''):gsub('count = ',''):gsub('name = ',''))""")[:420]); print(T(), OUT[-1], flush=True)
if __name__ == '__main__':
    g.run_to(T() + 600)
    P = int(sys.argv[1]); give(piercing_rounds_magazine=P, iron_plate=800, space_platform_foundation=430, gun_turret=14, inserter=18, medium_electric_pole=16, solar_panel=5, assembling_machine_2=1, transport_belt=24, repair_pack=50); paste('skip1')
    subprocess.run(f'python -m fk wire --sim --folder .game/look @-1,-1 space-platform-hub @-1,-5 inserter red on {s}', shell=True, capture_output=True)
    g.run_to(T() + 3600 * 5); status()
    give(space_platform_foundation=140, inserter=11, solar_panel=11, crusher=2, asteroid_collector=2, chemical_plant=3, storage_tank=2, thruster=2, pipe=42, pipe_to_ground=4, carbon=900, iron_plate=600); paste('skip')
    for i in range(int(sys.argv[2])): g.run_to(T() + 3600 * 5); status(); give(iron_plate=100, piercing_rounds_magazine=P // 5)
    for to in ('nauvis', 'fulgora'):
        print(g.lua("ARGS={words={'go'},kv={name='bench',to='%s'}} " % to + open('fk/library/platform.lua').read())[:200])
        for i in range(40):
            g.run_to(T() + 1200); status()
            if 'LOST' in OUT[-1]: raise SystemExit
            if g.lua(H + f"rcon.print(h.surface.platform.space_location and h.surface.platform.space_location.name or '')").strip() == to: break
