-- what the robots of a planet's network are doing: on=vulcanus
local s=game.surfaces[ARGS.kv.on] local c,far,n={},0,0
for _,r in pairs(s.find_entities_filtered{type={"logistic-robot","construction-robot"},force="player"}) do local k="idle" local o=r.robot_order_queue and r.robot_order_queue[1] if o then local i=o.target_item k=tostring(o.type)..":"..(i and (type(i)=="table" and (type(i.name)=="string" and i.name or i.name.name) or tostring(i)) or "?") local t=o.target if t then k=k.."->"..t.name.."@"..math.floor(t.position.x)..","..math.floor(t.position.y) end end c[r.name.." "..k]=(c[r.name.." "..k] or 0)+1 end
for k,v in pairs(c) do rcon.print(v.." "..k) end
for k,v in pairs(defines.robot_order_type or {}) do rcon.print("("..k.."="..v..")") end
