import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("for _,e in pairs(S.find_entities_filtered{area={{40,-10},{75,40}}}) do if e.name~='substation' and e.name~='electric-energy-interface' then e.destroy() end end")
b=BP()
P=b.add('constant-combinator',50.5,8.5,control_behavior=constant([('signal-P',4)]))
a=b.add('assembling-machine-2',54.5,14.5,control_behavior=dict(set_recipe=True))
r=b.add('requester-chest',51.5,14.5,control_behavior=dict(circuit_mode_of_operation=1),request_filters=dict(trash_not_requested=True))
i1=b.add('fast-inserter',52.5,14.5,12); i2=b.add('fast-inserter',56.5,14.5,12); pc=b.add('passive-provider-chest',57.5,14.5)
recs=[('iron-gear-wheel',{'iron-plate':2}),('engine-unit',{'steel-plate':1,'iron-gear-wheel':1,'pipe':2}),('copper-cable',{'copper-plate':1})]
prev=P
for k,(n,ing) in enumerate(recs):
    c=[cond('signal-P','>=',2**k),cond('signal-P','<',2**(k+1))]
    d=b.add('decider-combinator',49.5+k,18,0,control_behavior=decider(c,[out(n,1)]))
    d2=b.add('decider-combinator',49.5+k,21,0,control_behavior=decider(c,[out(i,8*q) for i,q in ing.items()]))
    b.wire(prev,1,d,1); b.wire(d,1,d2,1); prev=d
    b.wire(d,4,a,2); b.wire(d2,4,r,2)
b.add('substation',46,20); b.add('substation',58,20); b.add('roboport',64,22); b.add('storage-chest',60.5,14.5)
g.paste(b,free=True)
print(g.lua("""local rp=S.find_entity('roboport',{64,22}) rp.insert{name='logistic-robot',count=30} local s=S.find_entity('storage-chest',{60.5,14.5}) for _,n in pairs{'iron-plate','copper-plate','steel-plate','iron-gear-wheel','pipe'} do s.insert{name=n,count=400} end
local o=S.find_entities_filtered{name='decider-combinator',position={49.5,21}}[1] local cb=o.get_control_behavior() rcon.print(serpent.line(cb.parameters.outputs)) """))
Q="""local r=S.find_entity('requester-chest',{51.5,14.5}) local a=S.find_entity('assembling-machine-2',{54.5,14.5}) local h=S.find_entity('fast-inserter',{52.5,14.5})
local function inv(v) local s='' if v then for _,i in pairs(v.get_contents()) do s=s..i.name..'='..i.count..' ' end end return s end
local s='recipe='..tostring(a.get_recipe() and a.get_recipe().name)..' status='..a.status..' in['..inv(a.get_inventory(defines.inventory.crafter_input))..'] out['..inv(a.get_inventory(defines.inventory.crafter_output))..'] trash['..inv(a.get_inventory(defines.inventory.crafter_trash))..'] hand='..(h.held_stack.valid_for_read and h.held_stack.name or '-')..' chest['..inv(r.get_inventory(1))..'] prov['..inv(S.find_entity('passive-provider-chest',{57.5,14.5}).get_inventory(1))..'] req='
for _,f in pairs(r.get_logistic_point(defines.logistic_member_index.logistic_container).filters or {}) do s=s..f.name..'='..f.count..' ' end rcon.print(s)"""
import random; random.seed(3)
stuck=0
for n in range(40):
    p=[1,2,4][n%3]
    g.lua(f"local c=S.find_entity('constant-combinator',{{50.5,8.5}}).get_control_behavior() local s=c.get_section(1) s.set_slot(1,{{value={{type='virtual',name='signal-P',quality='normal'}},min={p}}})")
    g.run(20+random.random()*15)
    if n<7 or n>37: print(p,g.lua(Q))
