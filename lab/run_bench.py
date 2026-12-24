import sys, json; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from gm import G; import bench_rail as B
g = G(".game/scout")
print(g.lua("""local s=game.surfaces.lab or game.create_surface('lab') s.generate_with_lab_tiles=true s.request_to_generate_chunks({64,0},9) s.force_generate_chunk_requests()
for _,e in pairs(s.find_entities()) do if e.valid and e.type~='character' then e.destroy() end end game.forces.player.research_all_technologies() game.forces.player.chart(s,{{-200,-100},{360,100}}) rcon.print('clean')"""))
print(g.lay(B.s, "lab", True)); print(g.lay(B.tr, "lab", True))
print(g.lua("""local s=game.surfaces.lab
s.create_entity{name='electric-energy-interface',position={64,60},force='player'}
for x=-120,320,30 do s.create_entity{name='substation',position={x,40},force='player'} end
for _,r in pairs(s.find_entities_filtered{type='radar'}) do for i=1,0 do end s.create_entity{name='electric-energy-interface',position={r.position.x,r.position.y+(r.position.y>0 and 4 or -4)},force='player'} for _,dx in pairs{-3,3} do s.create_entity{name='substation',position={r.position.x+dx,r.position.y},force='player'} end end
for _,b in pairs(s.find_entities_filtered{name='substation'}) do for _,p in pairs(s.find_entities_filtered{name='medium-electric-pole',position=b.position,radius=9}) do b.get_wire_connector(defines.wire_connector_id.pole_copper,true).connect_to(p.get_wire_connector(defines.wire_connector_id.pole_copper,true)) end end
local n=0 for _,l in pairs(s.find_entities_filtered{name='locomotive'}) do l.train.manual_mode=false n=n+1 end
rcon.print(n..' locos')"""))
