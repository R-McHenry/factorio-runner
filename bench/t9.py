"""bench (free): which signal type sets which chemical recipe; does a pump drain a shared pipe to nothing"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
print(g.lua("""F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{area={{60,-60},{140,60}}}) do e.destroy() end
S.create_entity{name='electric-energy-interface',position={77,27},force=F} for x=80,130,10 do S.create_entity{name='substation',position={x,20},force=F} end
local k=0 for _,n in pairs{'sulfuric-acid','lubricant','solid-fuel-from-light-oil','heavy-oil-cracking'} do for _,t in pairs{'recipe','fluid'} do k=k+1
local c=S.create_entity{name='chemical-plant',position={72.5+k*6,24.5},force=F} local q=S.create_entity{name='constant-combinator',position={72.5+k*6,21.5},force=F}
local ok,err=pcall(function() q.get_or_create_control_behavior().get_section(1).set_slot(1,{value={type=t,name=n,quality='normal'},min=1}) end)
c.get_or_create_control_behavior().circuit_set_recipe=true c.get_wire_connector(1,true).connect_to(q.get_wire_connector(1,true)) rcon.print(n..' '..t..' '..tostring(ok)) end end
-- a pipe of ten between an open pump in and a filtered pump out
S.create_entity{name='infinity-pipe',position={80.5,14.5},force=F}.set_infinity_pipe_filter{name='light-oil',percentage=1}
S.create_entity{name='pump',position={82,14.5},direction=4,force=F}
for x=83,92 do S.create_entity{name='pipe',position={x+.5,14.5},force=F} end
S.create_entity{name='pump',position={83.5,13},direction=0,force=F} S.create_entity{name='pipe',position={83.5,11.5},force=F} for y=5,10 do S.create_entity{name='pipe',position={83.5,y+.5},force=F} end"""))
g.run(3)
print(g.lua("""for _,c in pairs(S.find_entities_filtered{name='chemical-plant',area={{60,0},{140,60}}}) do rcon.print(c.position.x..' '..tostring(c.get_recipe() and c.get_recipe().name)) end
local p=S.find_entity('pipe',{85.5,14.5}) rcon.print('full '..serpent.line(p.get_fluid_contents())) S.find_entity('pump',{82,14.5}).destroy()"""))
for t in (.1,.5,2): g.run(t); print(t, g.lua("local p=S.find_entity('pipe',{85.5,14.5}) rcon.print(serpent.line(p.get_fluid_contents())..serpent.line(p.get_fluid_segment_id and p.get_fluid_segment_id(1)))"))
