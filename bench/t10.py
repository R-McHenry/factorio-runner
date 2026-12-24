"""bench (free): one chemical plant, three fluids at one port, a valve pump each and NO flush pump.
A valve opens while its fluid is asked, the plant holds little of it, and the clock is not in its last 5 s."""
import sys; sys.path.insert(0,'challenge/lib')
from fac import *
g=Game('bench')
g.lua("F.research_all_technologies() for _,e in pairs(S.find_entities_filtered{area={{60,-60},{140,60}}}) do e.destroy() end S.create_entity{name='electric-energy-interface',position={77,27},force=F}")
b=BP(); rs=lambda n:dict(name=n,type='recipe')
for x,y in ((80,20),(92,20)): b.add('substation',x,y)
c=b.add('chemical-plant',84.5,24.5,control_behavior=dict(set_recipe=True,read_contents=True,include_in_crafting=False))
# M: column x=85.5 from y=22.5 up to 16.5
for y in range(16,23): b.add('pipe',85.5,y+.5)
want=b.add('constant-combinator',87.5,26.5)
for k,(f,y) in enumerate((('petroleum-gas',21),('light-oil',19),('heavy-oil',17))):
    b.add('infinity-pipe',88.5,y+.5)
    p=b.add('pump',87,y+.5,12,fluid_filter=f,control_behavior=dict(circuit_enabled=True,circuit_condition=dict(first_signal=sig('signal-V'),comparator='>',constant=0)))
    d=b.add('decider-combinator',88.5+k,24,0,control_behavior=decider([cond(f,'>',0,G),cond(f,'<',60,R),cond('signal-S','=',0,G)],[out('signal-V',1)]))
    b.wire(d,3,p,1); b.wire(c,1,d,1); b.wire(want,2,d,2)
b.wire(want,1,c,1)
g.paste(b,free=True)
g.lua("for _,p in pairs(S.find_entities_filtered{name='infinity-pipe',area={{80,10},{95,30}}}) do local f={[21.5]='petroleum-gas',[19.5]='light-oil',[17.5]='heavy-oil'} p.set_infinity_pipe_filter{name=f[p.position.y],percentage=1} end S.find_entity('chemical-plant',{84.5,24.5}).insert{name='coal',count=100}")
def setw(rec,fl,s):
    g.lua(f"local w=S.find_entity('constant-combinator',{{87.5,26.5}}).get_or_create_control_behavior().get_section(1) w.set_slot(1,{{value={{type='recipe',name='{rec}',quality='normal'}},min=1000000}}) w.set_slot(2,{{value={{type='fluid',name='{fl}',quality='normal'}},min=20}}) "+(f"w.set_slot(3,{{value={{type='virtual',name='signal-S',quality='normal'}},min=1}})" if s else "w.clear_slot(3)"))
Q="local c=S.find_entity('chemical-plant',{84.5,24.5}) local o=c.get_inventory(defines.inventory.crafter_output) o.clear() c.get_inventory(7).clear() if c.get_recipe() and c.get_recipe().name==[[plastic-bar]] and c.get_item_count([[coal]])<20 then c.insert{name='coal',count=80} end local p=S.find_entity('pipe',{85.5,18.5}) rcon.print(tostring(c.get_recipe() and c.get_recipe().name)..' done='..c.products_finished..' box='..serpent.line(c.get_fluid_contents())..' M='..serpent.line(p.get_fluid_contents()))"
R=[('plastic-bar','petroleum-gas'),('solid-fuel-from-light-oil','light-oil'),('solid-fuel-from-heavy-oil','heavy-oil')]
for n in range(12):
    r,f=R[n%3]; setw(r,f,0); g.run(.2); g.lua(Q); g.run(3); a=g.lua(Q); g.run(5 if n<6 else 1); g.lua(Q); setw(r,f,1); g.run(5); print(a,'|| before switch:',g.lua(Q)[-60:])
print(g.lua("""local c=S.find_entity('chemical-plant',{84.5,24.5}) for k,v in pairs(defines.entity_status) do if v==c.status then rcon.print(k) end end for i=1,8 do local v=c.get_inventory(i) if v then rcon.print(i..' '..serpent.line(v.get_contents())) end end for id=1,2 do for _,z in pairs(c.get_circuit_network(id) and c.get_circuit_network(id).signals or {}) do rcon.print(id..' '..serpent.line(z)) end end local cb=c.get_control_behavior() rcon.print(tostring(cb.circuit_set_recipe)..tostring(cb.circuit_read_contents))
local w=S.find_entity('constant-combinator',{87.5,26.5}).get_or_create_control_behavior().get_section(1) for i=1,3 do rcon.print(serpent.line(w.get_slot(i))) end"""))
