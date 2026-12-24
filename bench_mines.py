"""BENCH, free, in .game/look: N by N land mines round one gun turret, the bait, beside a demolisher. ARGS: unit columns rows step distance [technologies]"""
import sys; sys.path.insert(0, '.')
from fk.planner.game import attach
g = attach('.game/look'); T = lambda: g.tick if not callable(g.tick) else g.tick()
U, nx, ny, st, D = (int(a) for a in sys.argv[1:6]); TECH = ''.join(f"'{t}'," for t in sys.argv[6:])
print(g.lua(f"""local s,f=game.surfaces.vulcanus,game.forces.player for _,n in ipairs{{'explosives','land-mine',{TECH}}} do f.technologies[n].researched=true end
local u for _,v in pairs(s.get_segmented_units()) do if v.unit_number=={U} then u=v end end if not u then rcon.print('no unit') return end
local h=u.get_body_nodes()[1] local bx,by=math.floor(h.x)+{D},math.floor(h.y) s.request_to_generate_chunks({{bx,by}},3) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities_filtered{{area={{{{bx-50,by-50}},{{bx+50,by+50}}}},force='player'}}) do e.destroy() end
local n=0 for i=0,{nx}-1 do for j=0,{ny}-1 do local p={{bx+({st})*(i-({nx}-1)/2),by+({st})*(j-({ny}-1)/2)}} if s.can_place_entity{{name='land-mine',position=p,force=f}} then s.create_entity{{name='land-mine',position=p,force=f}} n=n+1 end end end
storage=nil local p=s.find_non_colliding_position('gun-turret',{{bx,by}},10,.5) local t=s.create_entity{{name='gun-turret',position=p,force=f}} t.insert{{name='piercing-rounds-magazine',count=10}}
rcon.print('mines '..n..' bait '..p.x..','..p.y..' unit at '..math.floor(h.x)..','..math.floor(h.y)..' health '..u.health)"""))
Q = f"local s=game.surfaces.vulcanus local u for _,v in pairs(s.get_segmented_units()) do if v.unit_number=={U} then u=v end end local h=u and u.get_body_nodes()[1] rcon.print('mines '..s.count_entities_filtered{{name='land-mine'}}..' guns '..s.count_entities_filtered{{name='gun-turret'}}..' demolisher '..(u and (math.floor(u.health)..' at '..math.floor(h.x)..','..math.floor(h.y)) or 'gone'))"
low, last = 30000, None
for i in range(150):
    g.run_to(T() + 6); r = g.lua(Q).strip()
    if 'gone' in r: print(f"{i/10:.1f} s", r); break
    h = int(r.split('demolisher ')[1].split()[0]); m = r.split(' guns')[0]
    if h < low or m != last: print(f"{i/10:.1f} s", r, flush=True)
    low, last = min(low, h), m
print('lowest', low)
