"""bench (free): the Vulcanus base put down whole, its goods laid in by script. What does it make in an hour?"""
import sys; sys.path[:0]=['challenge/lib','challenge/bench']
from vulcan import *
g=Game('space'); g.studies=False; know(g)
b=at(base()); n={}
for e in b.ents: n[e["name"]]=n.get(e["name"],0)+1
print(n)
V="game.surfaces.vulcanus"
print(g.lua(f"F.research_all_technologies() local s={V} for _,e in pairs(s.find_entities_filtered{{area={{{{-20,-90}},{{75,-30}}}}}}) do if e.valid and e.type~='resource' then e.destroy() end end for _,c in pairs(s.find_tiles_filtered{{area={{{{-20,-90}},{{75,-30}}}},collision_mask='player',limit=5}}) do rcon.print(c.name) end"))
print(paste_on(g,"vulcanus",b,free=True))
X,Y=SITE
print(g.lua(f"""local s={V} local p=s.create_entity{{name='infinity-pipe',position={{{X}-4.5,{Y}-7.5}},force=F}} p.set_infinity_pipe_filter{{name='sulfuric-acid',percentage=1}}
s.create_entity{{name='pipe',position={{{X}-5.5,{Y}-7.5}},force=F}}
local r=s.find_entities_filtered{{name='roboport'}}[1] r.insert{{name='logistic-robot',count=10}} r.insert{{name='construction-robot',count=10}}
local c=s.find_entities_filtered{{name='storage-chest'}} local function put(i,t) for k,v in pairs(t) do c[i].insert{{name=k,count=v}} end end put(1,{{['tungsten-ore']=1000}}) put(2,{{['copper-ore']=1500,['iron-ore']=500}}) put(3,{{calcite=300,coal=300,carbon=40,['electric-mining-drill']=1,['advanced-circuit']=20,['electric-engine-unit']=20}}) put(4,{{['steel-plate']=50,['electronic-circuit']=30,['refined-concrete']=20,['lubricant-barrel']=1}})
rcon.print(s.count_entities_filtered{{type='entity-ghost'}})"""))
vset(g,15,big_mining_drill=1)
