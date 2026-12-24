"""bench (free): which pipe port each chemical recipe uses: both arrangements stand side by side, which one works?"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("""F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{area={{60,-60},{140,60}}}) do e.destroy() end
S.create_entity{name='electric-energy-interface',position={77,27},force=F}
rows={} local x=72
local R={{'sulfur','water','petroleum-gas'},{'heavy-oil-cracking','water','heavy-oil'},{'light-oil-cracking','water','light-oil'},{'sulfuric-acid','water'},{'plastic-bar','petroleum-gas'},{'battery','sulfuric-acid'},{'lubricant','heavy-oil'}}
for k,r in pairs(R) do for v=1,2 do local y=20+(v-1)*14 local cx=72+k*8
 S.create_entity{name='substation',position={cx+4,y},force=F}
 local c=S.create_entity{name='chemical-plant',position={cx+.5,y+.5},force=F} c.set_recipe(r[1])
 for _,i in pairs(c.get_recipe().ingredients) do if i.type=='item' then c.insert{name=i.name,count=50} end end
 local a,b=r[2],r[3] if v==2 then a,b=b,a end
 if a then local p=S.create_entity{name='infinity-pipe',position={cx-.5,y-1.5},force=F} p.set_infinity_pipe_filter{name=a,percentage=1} end
 if b then local p=S.create_entity{name='infinity-pipe',position={cx+1.5,y-1.5},force=F} p.set_infinity_pipe_filter{name=b,percentage=1} end
 S.create_entity{name='pipe',position={cx-.5,y+2.5},force=F} S.create_entity{name='pipe',position={cx+1.5,y+2.5},force=F}
end end""")
g.run(20)
print(g.lua("""for _,c in pairs(S.find_entities_filtered{name='chemical-plant',area={{60,0},{140,60}}}) do local function f(dx) local p=S.find_entity('pipe',{c.position.x+dx,c.position.y+2}) local s='' for n,a in pairs(p.get_fluid_contents()) do s=s..n..'='..math.floor(a) end return s end
rcon.print(c.get_recipe().name..' '..(c.position.y<30 and 'first left' or 'first right')..' done='..c.products_finished..' outL['..f(-1)..'] outR['..f(1)..']') end"""))
print(g.lua("""local r=S.create_entity{name='oil-refinery',position={100.5,50.5},force=F} S.create_entity{name='substation',position={104,46},force=F} S.create_entity{name='substation',position={90,40},force=F} r.set_recipe('advanced-oil-processing') local cb=r.get_or_create_control_behavior() cb.circuit_read_contents=true
for _,k in pairs{{-1,'water'},{1,'crude-oil'}} do local p=S.create_entity{name='infinity-pipe',position={100.5+k[1],53.5},force=F} p.set_infinity_pipe_filter{name=k[2],percentage=1} end
local d=S.create_entity{name='medium-electric-pole',position={97.5,53.5},force=F} r.get_wire_connector(1,true).connect_to(d.get_wire_connector(1,true))"""))
g.run(120)
print(g.lua("""local r=S.find_entity('oil-refinery',{100.5,50.5}) rcon.print(r.products_finished..' '..r.status) for _,z in pairs(r.get_circuit_network(1).signals or {}) do rcon.print(z.signal.name..'='..z.count) end rcon.print(serpent.line(r.get_fluid_contents()))"""))
