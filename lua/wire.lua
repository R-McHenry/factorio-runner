-- lays copper wire between two standing poles, as a player would (wire is free): on= a=x,y b=x,y
local s=game.surfaces[ARGS.kv.on]
local function pole(t) local x,y=t:match("([^,]+),([^,]+)") return s.find_entities_filtered{type="electric-pole",position={tonumber(x),tonumber(y)},radius=1}[1] end
local a,b=pole(ARGS.kv.a),pole(ARGS.kv.b); local id=defines.wire_connector_id.pole_copper
rcon.print(tostring(a.get_wire_connector(id,true).connect_to(b.get_wire_connector(id,true))).." reach "..tostring(a.can_wires_reach(b)))
