-- steeltap: two hands off the full steel belt (y=80) into the store while it holds under 800 steel; a pole beside them
local s=game.surfaces.nauvis local a=s.find_entities_filtered{name="medium-electric-pole",position={86.5,76.5},radius=.5}[1]
local p=s.create_entity{name="entity-ghost",inner_name="medium-electric-pole",position={90.5,81.5},force="player"} rcon.print(tostring(p.get_wire_connector(5,true).connect_to(a.get_wire_connector(5,true))))
for _,x in pairs{88.5,89.5} do local g=s.create_entity{name="entity-ghost",inner_name="fast-inserter",position={x,81.5},direction=0,force="player"} g.use_filters=true g.set_filter(1,"steel-plate") local b=g.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={first_signal={type="item",name="steel-plate"},comparator="<",constant=800}
local c=s.create_entity{name="entity-ghost",inner_name="storage-chest",position={x,82.5},force="player"} c.storage_filter={name="steel-plate",quality="normal"} end
