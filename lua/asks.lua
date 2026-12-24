-- a requester chest's asking switched: x= y= on=yes|no [s=SURFACE]
local kv=ARGS.kv local s=game.surfaces[kv.s or "vulcanus"] local e=s.find_entity("requester-chest",{tonumber(kv.x)+0.5,tonumber(kv.y)+0.5}) if not e then rcon.print("no chest") return end
for _,x in pairs(e.get_logistic_sections().sections) do x.active=(kv.on=="yes") end rcon.print("asks "..kv.on)
