-- pause.lua on|off RECIPE[@W|@E]...: a player's own setting on the machines: "work only while the network holds a thousand cars" (never), or no condition
local s=game.surfaces.nauvis local w=ARGS.words local n=0
for i=2,#w do local rn,side=w[i]:match("^([^@]+)@?(%a*)$") for _,e in pairs(s.find_entities_filtered{type="assembling-machine",force="player"}) do local r=e.get_recipe() if r and r.name==rn and (side=="" or (side=="E")==(e.position.x>165)) then local c=e.get_or_create_control_behavior()
 c.connect_to_logistic_network=(w[1]=="on") if w[1]=="on" then c.logistic_condition={comparator=">",first_signal={type="item",name="car"},constant=1000} end n=n+1 end end end
rcon.print(w[1].." "..n)
