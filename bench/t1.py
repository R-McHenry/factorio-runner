"""bench (free): does a pasted blueprint land on its tiles; what an assembler does with recipe signals"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("F.research_all_technologies() S.create_entity{name='electric-energy-interface',position={50,0},force=F} S.create_entity{name='substation',position={48,5},force=F} S.create_entity{name='substation',position={58,5},force=F}")
b=BP()
def cc(x,y,sig):
    return b.add('constant-combinator',x+.5,y+.5,control_behavior=dict(sections=dict(sections=[dict(index=1,filters=[dict(index=i+1,type=k[2] if len(k)>2 else 'item',name=k[0],quality='normal',comparator='=',count=k[1]) for i,k in enumerate(sig)])])))
c=cc(50,10,[('copper-cable',5),('iron-gear-wheel',9),('pipe',7)])
a=b.add('assembling-machine-2',53.5,10.5,control_behavior=dict(circuit_condition={},set_recipe=True,read_ingredients=True))
b.wire(c,1,a,1)
i=b.add('fast-inserter',51.5,10.5,12)
r=b.add('requester-chest',51.5,12.5,control_behavior=dict(circuit_mode_of_operation=1),request_filters=dict(trash_not_requested=True))
b.wire(a,2,r,2)
print(g.paste(b,free=True)); g.run(1)
q="""for _,e in pairs(S.find_entities_filtered{area={{49,9},{60,14}}}) do local s=e.name..' '..e.position.x..','..e.position.y
if e.type=='assembling-machine' then s=s..' recipe='..tostring(e.get_recipe() and e.get_recipe().name) end
for _,k in pairs{1,2} do local n=e.get_circuit_network(k) if n and n.signals then for _,z in pairs(n.signals) do s=s..' '..k..':'..z.signal.name..'='..z.count end end end
rcon.print(s) end"""
print(g.lua(q))
