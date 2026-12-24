"""Free bench (.game/scout): does the spider clear a nest with plain rockets, with no bonus learned? lab/bench_rockets.py x y"""
import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from gm import G
g = G(".game/scout"); X, Y = int(sys.argv[1]), int(sys.argv[2]); n = int(sys.argv[3]) if len(sys.argv) > 3 else 300
print(g.lua(f"""local S=game.surfaces.nauvis local f=game.forces.player for k,t in pairs(f.technologies) do if k:find('stronger%-explosives') or k:find('refined') then t.researched=false end end game.forces.enemy.set_evolution_factor(0.4,S)
S.request_to_generate_chunks({{{X},{Y}}},4) S.force_generate_chunk_requests() rcon.print('nests '..S.count_entities_filtered{{type='unit-spawner',position={{{X},{Y}}},radius=45}}..' worms '..S.count_entities_filtered{{type='turret',force='enemy',position={{{X},{Y}}},radius=45}})"""))
print(g.lua(f"""local S=game.surfaces.nauvis for _,v in pairs(S.find_entities_filtered{{name='spidertron'}}) do v.destroy() end local v=S.create_entity{{name='spidertron',position={{{X}+90,{Y}-60}},force='player'}} rcon.print(v and 'spider' or 'no') v.insert{{name='rocket',count={n}}} for i=1,4 do v.get_inventory(defines.inventory.spider_ammo)[i].set_stack{{name='rocket',count=100}} end"""))
look = f"""local S=game.surfaces.nauvis local v=S.find_entities_filtered{{name='spidertron'}}[1] if not v then rcon.print('GONE 0 0 0') return end local a=0 local i=v.get_inventory(defines.inventory.spider_ammo) for k=1,#i do a=a+(i[k].valid_for_read and i[k].count or 0) end local c=S.find_nearest_enemy{{position=v.position,max_distance=200,force='player'}} local t={{}} for _,e in pairs(S.find_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',position={{{X},{Y}}},radius=45}}) do local d=(e.position.x-v.position.x)^2+(e.position.y-v.position.y)^2 if not t.d or d<t.d then t={{d=d,x=e.position.x,y=e.position.y}} end end rcon.print(string.format('hp %d ammo %d left %d at %d,%d next %s %s d %s',v.health,a,S.count_entities_filtered{{type={{'unit-spawner','turret'}},force='enemy',position={{{X},{Y}}},radius=45}},v.position.x,v.position.y,t.x or 0,t.y or 0,t.d and math.floor(t.d^.5) or 0))"""
t0 = g.g.tick()
for k in range(40):
    s = g.lua(look); print((g.g.tick() - t0) // 60, s)
    if "GONE" in s or "left 0" in s: break
    w = s.split(); nx, ny, sx, sy, d = float(w[w.index("next") + 1]), float(w[w.index("next") + 2]), *map(float, w[w.index("at") + 1].split(",")), float(w[-1])
    if d > 35: u = (sx - nx) / max(d, 1), (sy - ny) / max(d, 1); g.lua(f"local v=game.surfaces.nauvis.find_entities_filtered{{name='spidertron'}}[1] v.autopilot_destination={{{nx + u[0] * 33},{ny + u[1] * 33}}} rcon.print(1)")
    g.g.run_to(g.g.tick() + 300)
