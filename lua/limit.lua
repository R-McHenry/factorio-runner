-- Changes the hold's limit under which a machine works. ARGS ITEM=N ... : every machine whose condition reads ITEM
local s=game.surfaces["platform-1"]
for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","furnace"}}) do local c=e.get_control_behavior() local q=c and c.circuit_condition
 local n=q and q.first_signal and q.first_signal.name if n and ARGS.kv[n] then q.constant=tonumber(ARGS.kv[n]) c.circuit_condition=q rcon.print(e.name.." "..n.." < "..q.constant) end end
