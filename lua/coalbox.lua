-- coalbox: two drills on the last coal by the ore belt, each into a chest beside it (43,62 -> 41,62; 46,62 -> 48,62); robots fetch it. Gate: store coal < 400.
local s=game.surfaces.nauvis local L=defines.wire_connector_id.pole_copper
for _,q in pairs{{43.5,62.5,12,41.5,41.5,36.5,61.5},{46.5,62.5,4,48.5,48.5,50.5,58.5}} do
 rcon.print("reach "..tostring(s.find_logistic_network_by_position({q[4],62.5},"player")~=nil))
 local d=s.create_entity{name="entity-ghost",inner_name="electric-mining-drill",position={q[1],q[2]},direction=q[3],force="player"} local b=d.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={first_signal={type="item",name="coal"},comparator="<",constant=400}
 local c=s.create_entity{name="entity-ghost",inner_name="storage-chest",position={q[4],62.5},force="player"} c.storage_filter={name="coal",quality="normal"}
 local p=s.create_entity{name="entity-ghost",inner_name="medium-electric-pole",position={q[5],61.5},force="player"} local o=s.find_entities_filtered{name="medium-electric-pole",position={q[6],q[7]},radius=.5}[1] p.get_wire_connector(L,true).connect_to(o.get_wire_connector(L,true)) end
