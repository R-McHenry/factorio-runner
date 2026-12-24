"""bench (free): the oil step on a copy of the real base, everything researched"""
import sys; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge')
import importlib; m=importlib.import_module('08_oil'); from brain import *
g=Game('b2'); h=Hand(g); learn(g); g.lua("F.research_all_technologies()"); b=m.whole(); g.paste(b,free=True); tidy(g,b)
g.lua("local c=S.find_entities_filtered{name='storage-chest'} for _,i in pairs{'iron-plate','copper-plate','steel-plate','electronic-circuit'} do c[1].insert{name=i,count=400} end")
print(h.status())
for k in range(5):
    g.run(120); st=h.stock(); print(g.clock(), st.get('plastic-bar'), st.get('sulfur'), g.lua("local c=S.find_entity('chemical-plant',{0.5,-0.5}) local r=S.find_entity('oil-refinery',{9.5,-16.5}) rcon.print(tostring(c.get_recipe() and c.get_recipe().name)..' '..c.status..' '..c.products_finished..' '..serpent.line(c.get_fluid_contents())..' ref '..r.products_finished..' '..r.status..serpent.line(r.get_fluid_contents()))"))
