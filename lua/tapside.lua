-- tapside X Y DX ITEM N: a tap from the belt at X,Y to the store: hand one cell off in x (DX = 1 or -1), chest two cells off; takes ITEM while the store holds under N
local w=ARGS.words local s=game.surfaces.nauvis local x,y,d,it,N=tonumber(w[1])+.5,tonumber(w[2])+.5,tonumber(w[3]),w[4],tonumber(w[5])
local net=s.find_logistic_network_by_position({x+2*d,y},"player") if not net then rcon.print("out of the robots reach") return end
for _,p in pairs{{x+d,y},{x+2*d,y}} do local q=s.find_entities_filtered{position=p,radius=.4,force="player"} for _,e in pairs(q) do if e.type~="logistic-robot" and e.type~="construction-robot" then rcon.print("taken: "..e.name) return end end end
local g=s.create_entity{name="entity-ghost",inner_name="fast-inserter",position={x+d,y},direction=d==1 and 12 or 4,force="player"} g.use_filters=true g.set_filter(1,it) local b=g.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={first_signal={type="item",name=it},comparator="<",constant=N}
local c=s.create_entity{name="entity-ghost",inner_name="storage-chest",position={x+2*d,y},force="player"} c.storage_filter={name=it,quality="normal"} rcon.print("tap laid")
