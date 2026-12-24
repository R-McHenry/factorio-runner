"""bench (free): step 12 on a copy of the real base that was jammed with the wrong fluid in the pipes: must clear itself, then make everything"""
import sys; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
import importlib; s=importlib.import_module('12_relief'); from brain import *
g=Game('b2'); h=Hand(g); learn(g); g.lua("F.research_all_technologies()"); b=s.s11.s9.whole(); g.paste(b,free=True); tidy(g,b); g.run(5)
g.lua("local c=S.find_entities_filtered{name='storage-chest'} for _,i in pairs{'iron-plate','copper-plate','steel-plate','electronic-circuit','engine-unit','stone-brick'} do c[1].insert{name=i,count=800} c[2].insert{name=i,count=400} end")
targets(g,0,solid_fuel=40000,electric_engine_unit=20); targets(g,10,processing_unit=20,electric_engine_unit=20,rocket_fuel=10,concrete=100,low_density_structure=3)
purge(g); bad=0
for k in range(int(sys.argv[1])):
    for _ in range(30):
        g.run(10); f=foul(g); bad+=bool(f)
        if f and bad<8: print('FOUL',g.clock(),f)
    st=h.stock(); print(g.clock(), {k:st.get(k,0) for k in ('plastic-bar','sulfur','advanced-circuit','solid-fuel','processing-unit','electric-engine-unit','rocket-fuel','concrete','low-density-structure','chemical-science-pack')})
    print('  ',g.lua("""local function c(e) return serpent.line(e.get_fluid_contents()):gsub('%s+','') end local function t(e) return tostring(e.get_recipe() and e.get_recipe().name)..' '..e.products_finished..c(e) end local function f(x,y,n) return c(S.find_entity(n or 'pipe',{x,y})) end
rcon.print('CHEM '..t(S.find_entity('chemical-plant',{0.5,-0.5}))..' AM2 '..t(S.find_entity('assembling-machine-2',{-9.5,10.5}))..' REF '..t(S.find_entity('oil-refinery',{9.5,-16.5}))..' pipe '..f(1.5,-5.5)..' door '..f(1.5,-3,'pump')..' am2 pipe '..f(-4.5,8.5)..' door '..f(-7,10.5,'pump'))"""), flush=True)
print('looks with foul pipes',bad)
