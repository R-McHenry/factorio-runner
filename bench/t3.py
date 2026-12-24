"""bench (free): P-bit choice with constants, and a recipe switch while hands are moving: is anything stuck?"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("for _,e in pairs(S.find_entities_filtered{area={{49,-10},{57,40}}}) do if e.name~='substation' and e.name~='electric-energy-interface' then e.destroy() end end")
b=BP()
P=b.add('constant-combinator',50.5,8.5,control_behavior=constant([('signal-P',4)]))
a=b.add('assembling-machine-2',54.5,14.5,control_behavior=dict(set_recipe=True))
r=b.add('requester-chest',52.5,12.5+2,control_behavior=dict(circuit_mode_of_operation=1),request_filters=dict(trash_not_requested=True))
b.add('fast-inserter',53.5-1+1,12.5,8) and None
i1=b.add('requester-chest',50.5,20.5)
recs=[('iron-gear-wheel',{'iron-plate':2}),('engine-unit',{'steel-plate':1,'iron-gear-wheel':1,'pipe':2}),('copper-cable',{'copper-plate':1})]
prev=P
for k,(n,ing) in enumerate(recs):
    d=b.add('decider-combinator',49.5+k,17,0,control_behavior=decider([cond('signal-P','>=',2**k),cond('signal-P','<',2**(k+1))],[out(n,1)]))
    d2=b.add('decider-combinator',49.5+k,20,0,control_behavior=decider([cond('signal-P','>=',2**k),cond('signal-P','<',2**(k+1))],[out(i,8*c) for i,c in ing.items()]))
    b.wire(prev,1,d,1); b.wire(d,1,d2,1); prev=d
    b.wire(d,4,a,2); b.wire(d2,4,r,2)
b.ents=[e for e in b.ents if not(e['name']=='fast-inserter') and e['entity_number']!=i1]
g.paste(b,free=True)
g.lua("""S.create_entity{name='fast-inserter',position={52.5,13.5},direction=0,force=F}""")
print(g.lua("""local c=S.find_entity('constant-combinator',{50.5,8.5}) local r=S.find_entity('requester-chest',{52.5,14.5}) local a=S.find_entity('assembling-machine-2',{54.5,14.5}) rcon.print(tostring(a.get_recipe()and a.get_recipe().name)) local o=S.find_entities_filtered{name='decider-combinator',area={{49,16},{53,22}}} rcon.print(serpent.line(o[1].get_control_behavior().parameters))"""))
print(g.lua("""rcon.print(serpent.line(S.find_entity('requester-chest',{52.5,14.5}).get_logistic_point(defines.logistic_member_index.logistic_container).filters))"""))
