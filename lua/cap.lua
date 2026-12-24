-- at=X,Y item=I n=N [above=1]: the hand at X,Y works while the base holds fewer than N of I (the condition a player sets in its window)
local x,y=ARGS.kv.at:match("(-?%d+),(-?%d+)") local e=game.surfaces.gleba.find_entities_filtered{type="inserter",position={x+0.5,y+0.5},radius=0.4}[1]
if not e then rcon.print("no hand there") return end local b=e.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={comparator=ARGS.kv.above and ">" or "<",constant=tonumber(ARGS.kv.n),first_signal={type="item",name=ARGS.kv.item}} rcon.print("ok")
