"""bench (free): 20 units in a shared pipe of n tiles before a machine with room for them: how long till the pipe is empty"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("""F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{area={{60,-60},{200,60}}}) do e.destroy() end S.create_entity{name='electric-energy-interface',position={77,27},force=F}
local k=0 for _,r in pairs{{'chemical-plant','plastic-bar','petroleum-gas',1},{'chemical-plant','lubricant','heavy-oil',1},{'assembling-machine-2','rocket-fuel','light-oil',0},{'assembling-machine-2','electric-engine-unit','lubricant',0}} do for _,n in pairs{1,2,5,12} do k=k+1 local x=70+k*5 local c=S.create_entity{name=r[1],position={x+.5,34.5},force=F} c.set_recipe(r[2])
for i=1,n do S.create_entity{name='pipe',position={x+.5+r[4],33.5-i},force=F} end S.find_entity('pipe',{x+.5+r[4],32.5}).insert_fluid{name=r[3],amount=20} end end""")
def look(): return g.lua("""local s='' local k=0 for _,r in pairs{{1},{1},{0},{0}} do for _,n in pairs{1,2,5,12} do k=k+1 local x=70+k*5 local p=S.find_entity('pipe',{x+.5+r[1],32.5}) local a=0 for _,v in pairs(p.get_fluid_contents()) do a=v end s=s..string.format('%.2f ',a) end s=s..' | ' end rcon.print(s)""")
print('n = 1 2 5 12 for plastic, lubricant, rocket fuel, electric engine')
t=0
for d in (.05,.2,.25,.5,1,2,4,8): g.run(d); t+=d; print(f"{t:5.2f}s", look())
