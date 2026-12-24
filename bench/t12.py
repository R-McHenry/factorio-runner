"""bench (free): how much fluid each recipe's own box takes from a full pipe, and what is in it after one 20-unit pulse at a time"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("""F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{area={{60,-60},{200,60}}}) do e.destroy() end S.create_entity{name='electric-energy-interface',position={77,27},force=F}
local R={{'chemical-plant','plastic-bar','petroleum-gas'},{'chemical-plant','sulfur','petroleum-gas'},{'chemical-plant','lubricant','heavy-oil'},{'chemical-plant','solid-fuel-from-light-oil','light-oil'},{'chemical-plant','solid-fuel-from-heavy-oil','heavy-oil'},{'chemical-plant','battery','sulfuric-acid'},
{'assembling-machine-2','processing-unit','sulfuric-acid'},{'assembling-machine-2','electric-engine-unit','lubricant'},{'assembling-machine-2','rocket-fuel','light-oil'},{'assembling-machine-2','concrete','water'}}
for k,r in pairs(R) do local x=78+k*8 S.create_entity{name='substation',position={x+4,20},force=F} local c=S.create_entity{name=r[1],position={x+.5,24.5},force=F} c.set_recipe(r[2])
local px=r[1]=='chemical-plant' and x+1.5 or x+.5 S.create_entity{name='infinity-pipe',position={px,22.5},force=F}.set_infinity_pipe_filter{name=r[3],percentage=1} end""")
g.run(10)
print(g.lua("for _,c in pairs(S.find_entities_filtered{type='assembling-machine',area={{60,20},{200,30}}}) do rcon.print(c.get_recipe().name..' '..serpent.line(c.get_fluid_contents())) end"))
