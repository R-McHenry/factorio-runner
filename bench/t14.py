"""bench (free): step 9 on a copy of the real base, everything researched, parts lent"""
import sys; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
import importlib; m=importlib.import_module('09_fluids'); from brain import *
g=Game('b2'); h=Hand(g); learn(g); g.lua("F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{name='oil-refinery'}) do e.set_recipe('advanced-oil-processing') end")
g.lua("for _,p in pairs{{-9.5,10.5}} do end"); b=m.whole()
# pipes of step 8 that the new drawing does not hold
g.lua("for x=2,3 do local e=S.find_entity('pipe',{x+.5,-3.5}) if e then e.destroy() end end"); g.paste(b,free=True); tidy(g,b)
print(g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print('GHOST '..e.ghost_name..' '..e.position.x..','..e.position.y) end"))
g.lua("local c=S.find_entities_filtered{name='storage-chest'} for _,i in pairs{'iron-plate','copper-plate','steel-plate','electronic-circuit','advanced-circuit','engine-unit','stone-brick','sulfur'} do c[1].insert{name=i,count=800} c[2].insert{name=i,count=400} end")
targets(g,10,processing_unit=20,electric_engine_unit=20,rocket_fuel=10,concrete=100,low_density_structure=3)
T="""local c=S.find_entity('chemical-plant',{0.5,-0.5}) local M=S.find_entity('pipe',{1.5,-5.5}) local s=game.tick..' '..tostring(c.get_recipe() and c.get_recipe().name)..' st'..c.status..' box'..serpent.line(c.get_fluid_contents()):gsub('%s+','')..' M'..serpent.line(M.get_fluid_contents()):gsub('%s+','')
for _,y in pairs{-3.5,-5.5,-7.5} do local p=S.find_entity('pump',{3,y}) local V=0 for _,z in pairs(p.get_circuit_network(1).signals or {}) do V=z.count end s=s..' | p'..p.status..' V'..V..serpent.line(p.get_fluid_contents()):gsub('%s+','') end
local n=c.get_circuit_network(1) for _,z in pairs(n.signals or {}) do if z.signal.type=='fluid' or z.signal.type=='virtual' then s=s..' '..z.signal.name..'='..z.count end end rcon.print(s)"""
g.until("S.find_entity('chemical-plant',{0.5,-0.5}).get_recipe() and S.find_entity('chemical-plant',{0.5,-0.5}).get_recipe().name=='solid-fuel-from-heavy-oil'",900,.25,"heavy")
last=None
for k in range(150):
    r=g.lua(T); key=r.split(' ',1)[1].split('signal-T')[0]
    if key!=last: print(r)
    last=key; g.lua("game.tick_paused=true game.ticks_to_run=1")
