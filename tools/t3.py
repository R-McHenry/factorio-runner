"""bench: one assembler whose recipe is the wire's: which signal wins, and does it hold on"""
from g import G
from cells import *
import t2
g=G("b3",fresh=True)
g.lua(t2.SETUP)
c=Cell()
c.add("rq","requester-chest",0,1,request_filters={"sections":[{"index":1,"filters":[{"index":i+1,"name":n,"quality":"normal","comparator":"=","count":k} for i,(n,k) in enumerate({"iron-plate":40,"iron-gear-wheel":30,"electronic-circuit":20,"copper-cable":20}.items())]}]})
c.add("in","inserter",1,1,W)
c.add("am","assembling-machine-1",2,0,control_behavior={"set_recipe":True})
c.add("out","inserter",5,1,W)
c.add("pr","passive-provider-chest",6,1)
c.add("pole","medium-electric-pole",1,0)
c.add("want","constant-combinator",1,2,**constant({"transport-belt":20,"inserter":10,"electric-mining-drill":4,"stone-furnace":0}))
c.add("neg","arithmetic-combinator",7,0,S,control_behavior={"arithmetic_conditions":{"first_signal":{"type":"virtual","name":"signal-each"},"second_constant":-1,"operation":"*","output_signal":{"type":"virtual","name":"signal-each"}}})
c.add("port","roboport",9,0,control_behavior={"read_items_mode":1})
c.copper("pole","pole2") if 0 else None
c.red("port","neg"); c.wire("neg",OGREEN,"am",GREEN); c.green("want","am")
print(g.lay(encode(c.page("mall")),20,24,ghosts=False))
print(g.lua("""local S=game.surfaces.nauvis for _,p in pairs{{20.5,22.5},{28.5,23.5}} do S.create_entity{name='medium-electric-pole',position=p,force='player'} end
 for _,c in pairs(S.find_entities_filtered{name='storage-chest'}) do c.clear_items_inside() end
 local c=S.find_entities_filtered{name='storage-chest'} c[1].insert{name='iron-plate',count=2000} c[2].insert{name='iron-gear-wheel',count=500} c[3].insert{name='electronic-circuit',count=500} c[4].insert{name='copper-cable',count=500} rcon.print(1)"""))
for i in range(16):
    g.run(.25)
    print(g.lua("""local S=game.surfaces.nauvis local a=S.find_entity('assembling-machine-1',{23.5,25.5}) local p=S.find_entity('passive-provider-chest',{26.5,25.5}) local r=S.find_entity('requester-chest',{20.5,25.5}) rcon.print(tostring(a.get_recipe() and a.get_recipe().name)..' '..a.products_finished..' out '..serpent.line(p.get_inventory(1).get_contents())..' st '..a.status)
     if """+str(int(i==2))+"""==1 then rcon.print(serpent.line(a.get_signals(defines.wire_connector_id.circuit_green)).. serpent.line(r.get_inventory(1).get_contents())) end""").replace('quality = "normal"',''))
