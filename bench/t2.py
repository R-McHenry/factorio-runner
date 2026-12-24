"""bench (free): recipe choice among several signals, ingredient read-back on the other wire, requests by wire, leftovers on a switch"""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("for _,e in pairs(S.find_entities_filtered{area={{40,-10},{110,40}}}) do if e.type=='tree' or e.type=='simple-entity' or e.name=='entity-ghost' or e.name=='assembling-machine-2' or e.name=='requester-chest' or e.name=='fast-inserter' or e.name=='constant-combinator' then e.destroy() end end")
print(g.lua("rcon.print(helpers.table_to_json(defines.control_behavior.logistic_container or {}) .. helpers.table_to_json(defines.control_behavior.inserter or {}))"))
def cc(b,x,y,sig):
    return b.add('constant-combinator',x+.5,y+.5,control_behavior=dict(sections=dict(sections=[dict(index=1,filters=[dict(index=i+1,type=k[2] if len(k)>2 else 'item',name=k[0],quality='normal',comparator='=',count=k[1]) for i,k in enumerate(sig)])])))
tests=[[('copper-cable',5),('iron-gear-wheel',9),('pipe',7)],[('copper-cable',9),('iron-gear-wheel',5),('pipe',7)],[('pipe',1),('copper-cable',1),('iron-gear-wheel',1)],[('engine-unit',50)]]
b=BP(); ids=[]
for n,sig in enumerate(tests):
    y=10+n*5
    c=cc(b,50,y,sig)
    a=b.add('assembling-machine-2',53.5,y+.5,control_behavior=dict(set_recipe=True,read_ingredients=True))
    b.wire(c,1,a,1)
    i=b.add('fast-inserter',51.5,y+.5,12)
    r=b.add('requester-chest',51.5,y+2.5,control_behavior=dict(circuit_mode_of_operation=1),request_filters=dict(trash_not_requested=True))
    b.wire(a,2,r,2)
g.paste(b,free=True); g.run(2)
q="""for _,e in pairs(S.find_entities_filtered{area={{49,9},{60,30}}}) do local s=e.name..' '..e.position.x..','..e.position.y
if e.type=='assembling-machine' then s=s..' recipe='..tostring(e.get_recipe() and e.get_recipe().name) end
if e.type=='logistic-container' then local p=e.get_logistic_point(defines.logistic_member_index.logistic_container) for _,f in pairs(p.filters or {}) do s=s..' REQ '..f.name..'='..f.count end end
for _,k in pairs{1,2} do local n=e.get_circuit_network(k) if n and n.signals then for _,z in pairs(n.signals) do s=s..' '..k..':'..z.signal.name..'='..z.count end end end
rcon.print(s) end"""
print(g.lua(q))
