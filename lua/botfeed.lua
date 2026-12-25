-- The belt from the robot maker into the port (botline) runs only while home has fewer builders than ARGS [n=80].
local s=game.surfaces.nauvis local i=s.find_entities_filtered{name="fast-inserter",position={84.5,23.5}}[1] local h=s.find_logistic_network_by_position({18,48},"player")
if i and h then local on=h.all_construction_robots<tonumber(ARGS.kv.n or 80) local b=i.get_or_create_control_behavior() b.connect_to_logistic_network=true
 b.logistic_condition={comparator=on and ">" or "<",constant=0,first_signal={type="item",name="construction-robot"}} rcon.print((on and "on" or "off").." at "..h.all_construction_robots) end
