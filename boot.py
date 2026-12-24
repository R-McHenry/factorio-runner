import base; from base import *; from bench import *
import sys
g=Game(sys.argv[1] if len(sys.argv)>1 else ROOT+'/.game/main')
kit(); print(g.check(w.stages['kit'],real=True))
plant(); benches(0,3)
g.build(w.stages['plant']); g.build(w.stages['bench0']); g.wait(120); g.say('plant stands', g.robots())
r=lambda x,y,n:f"s.find_entities_filtered{{name='{n}',position={{{x}+0.5,{y}+0.5}}}}[1]"
g.lua(f"local a={r(RX,RY,'nuclear-reactor')} local i={r(RX-3,RY,'inserter')} local c=a.get_or_create_control_behavior() c.read_temperature=true c.temperature_signal={{type='virtual',name='signal-T'}} "
 "local d=defines.wire_connector_id a.get_wire_connector(d.circuit_red,true).connect_to(i.get_wire_connector(d.circuit_red,true)) local k=i.get_or_create_control_behavior() k.circuit_enable_disable=true k.circuit_condition={comparator='<',first_signal={type='virtual',name='signal-T'},constant=650}")
print(g.carry('uranium-fuel-cell',100,RX-4,RY))
shop=Shop(g,BENCH[:3]); shop.make({'stone-furnace':38})
g.say('furnaces',g.stock().get('stone-furnace'))
g.wait(400,what=lambda:float(g.lua(f"rcon.print({r(RX,RY,'nuclear-reactor')}.temperature)"))>560); g.say('reactor warm', g.lua(f"rcon.print({r(RX,RY,'nuclear-reactor')}.temperature)"))
g.save('b0')
