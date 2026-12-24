-- how much of ITEM the network may hold before the hand at x,y stops: on= x= y= item= n=
local kv=ARGS.kv local h=game.surfaces[kv.on].find_entities_filtered{type="inserter",position={tonumber(kv.x)+.5,tonumber(kv.y)+.5},radius=0.6}[1] if not h then rcon.print("no hand") return end
local c=h.get_or_create_control_behavior() c.connect_to_logistic_network=true c.logistic_condition={first_signal={type="item",name=kv.item},comparator="<",constant=tonumber(kv.n)} rcon.print("capped at "..kv.n)
