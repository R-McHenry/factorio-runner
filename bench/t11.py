"""bench (free): step 9 on a copy of the real base, everything researched, parts lent"""
import sys; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
import importlib; m=importlib.import_module('09_fluids'); from brain import *
g=Game('b2'); h=Hand(g); learn(g); g.lua("F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{name='oil-refinery'}) do e.set_recipe('advanced-oil-processing') end")
g.lua("for _,p in pairs{{-9.5,10.5}} do end"); b=m.whole()
# pipes of step 8 that the new drawing does not hold
g.lua("for _,p in pairs{{1.5,-2.5},{1.5,-3.5},{2.5,-3.5},{3.5,-3.5},{4.5,-3.5},{5.5,-3.5},{6.5,-3.5},{7.5,-3.5}} do local e=S.find_entity('pipe',p) if e then e.destroy() end end"); g.lua("for _,p in pairs{{-7.5,10.5},{-6.5,10.5}} do for _,e in pairs(S.find_entities_filtered{position=p,force=F}) do e.destroy() end end S.find_entity('assembling-machine-2',{-9.5,10.5}).direction=4"); g.paste(b,free=True); tidy(g,b); g.run(5)
g.lua("for _,a in pairs{{{1.1,-8.9},{1.9,-4.1}},{{-5.9,8.1},{1.9,10.9}}} do for _,e in pairs(S.find_entities_filtered{name='pipe',area=a}) do e.destroy() end end"); print('relaid',g.paste(b,free=True))
print(g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print('GHOST '..e.ghost_name..' '..e.position.x..','..e.position.y) end"))
g.lua("local c=S.find_entities_filtered{name='storage-chest'} for _,i in pairs{'iron-plate','copper-plate','steel-plate','electronic-circuit','advanced-circuit','engine-unit','stone-brick','sulfur'} do c[1].insert{name=i,count=800} c[2].insert{name=i,count=400} end")
targets(g,10,processing_unit=20,electric_engine_unit=20,rocket_fuel=10,concrete=100,low_density_structure=3); targets(g,0,electric_engine_unit=20)
for k in range(16):
    g.run(150); st=h.stock(); print(g.clock(), {k:st.get(k,0) for k in ('solid-fuel','processing-unit','electric-engine-unit','rocket-fuel','concrete','low-density-structure','sulfuric-acid')})
    print('  ',g.lua("""local function t(e) return tostring(e.get_recipe() and e.get_recipe().name)..' '..e.status..' '..e.products_finished..serpent.line(e.get_fluid_contents()):gsub('%s+','') end local function f(x,y) local p=S.find_entities_filtered{position={x+.5,y+.5},name={'pipe','storage-tank'}}[1] return p and serpent.line(p.get_fluid_contents()):gsub('%s+','') or '-' end
rcon.print('CHEM '..t(S.find_entity('chemical-plant',{0.5,-0.5}))..' AM2 '..t(S.find_entity('assembling-machine-2',{-9.5,10.5}))..' REF '..t(S.find_entity('oil-refinery',{9.5,-16.5}))..' Mchem '..f(1,-6)..' Mam '..f(-5,8)..' lube '..f(5,5)..' light '..f(-4,11)..' tank '..f(-3,3))"""))
