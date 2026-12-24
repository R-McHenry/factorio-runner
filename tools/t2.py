"""bench: miner rows and a smelter line on free goods, on the real patches"""
from g import G
from organs import *
import sys, time
SETUP="""local f=game.forces.player for _,t in pairs{'automation','logistics','electric-mining-drill','recursive-blueprints'} do f.technologies[t].researched=true end
 local s=game.surfaces.nauvis
 s.create_entity{name='electric-energy-interface',position={12,24},force='player'}
 local inv={['transport-belt']=2000,['electric-mining-drill']=200,['stone-furnace']=200,['inserter']=250,['long-handed-inserter']=250,['blueprint-deployer']=100,['area-scanner']=100,['constant-combinator']=100,['decider-combinator']=100,['medium-electric-pole']=100}
 for i=0,3 do s.create_entity{name='storage-chest',position={4.5+i,12.5},force='player'} end
 for n,k in pairs(inv) do for _,c in pairs(s.find_entities_filtered{name='storage-chest'}) do k=k-(k>0 and c.insert{name=n,count=k} or 0) end end
 for _,p in pairs{{-1,40},{-1,48},{0,56},{0,64},{0,32},{5,28},{8,23},{0,72},{-2,76}} do s.create_entity{name='medium-electric-pole',position={p[1]+.5,p[2]+.5},force='player'} end
 s.create_entity{name='roboport',position={6,40},force='player'}  s.create_entity{name='medium-electric-pole',position={3.5,36.5},force='player'} s.create_entity{name='medium-electric-pole',position={3.5,44.5},force='player'}
 rcon.print(1)"""
FEED="""local s=game.surfaces.nauvis
local function mk(n,x,y,d) return s.create_entity{name=n,position={x+.5,y+.5},direction=d or 0,force='player'} end
local function inf(x,y,item) mk('infinity-chest',x,y).set_infinity_container_filter(1,{name=item,count=200,index=1}) end
for x=-2,3 do mk('transport-belt',x,52,12) end
for y=46,51 do mk('transport-belt',3,y,8) end for y=53,58 do mk('transport-belt',3,y,0) end
for i=46,49 do inf(1,i,'iron-ore') mk('bulk-inserter',2,i,12) inf(5,i,'iron-ore') mk('bulk-inserter',4,i,4) end
for i=55,58 do inf(1,i,'coal') mk('bulk-inserter',2,i,12) end
mk('fast-inserter',-1,53,12) mk('infinity-chest',0,53).remove_unfiltered_items=true mk('fast-inserter',-2,54,0) mk('infinity-chest',-2,55).remove_unfiltered_items=true
mk('medium-electric-pole',2,51) mk('medium-electric-pole',2,54) rcon.print(1)"""
COUNT="""local s=game.surfaces.nauvis local o={} for _,n in pairs{'electric-mining-drill','stone-furnace','blueprint-deployer','entity-ghost'} do o[#o+1]=n..' '..s.count_entities_filtered{name=n} end rcon.print(table.concat(o,', '))"""
if __name__ == "__main__":
    g=G("bench",fresh=True)
    g.lua(SETUP); g.lua(FEED)
    m,md,_=miner(1,"iron-ore",linked=False); m2,md,_=miner(1,"iron-ore")
    s1,sd,_=smelter(2,"iron-ore","iron-plate",linked=False); s2,sd,_=smelter(2,"iron-ore","iron-plate")
    gen=encode(book([m2.page("miner",md),s2.page("smelter",sd)]))
    g.lay(encode(m.page("root")),-9,77); g.lay(encode(s1.page("root")),-9,52)
    g.run(.7); print(g.genome(-9,75,gen), g.genome(-9,50,gen))
    t=time.time()
    for i in range(12):
        g.run(1); print(i+1, g.lua(COUNT))
    print("12 game minutes in",round(time.time()-t,1),"s")
