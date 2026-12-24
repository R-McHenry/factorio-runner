-- what an entity hears: x= y= ; its red and green signals, and its gate
local e for _,q in pairs(game.surfaces.nauvis.find_entities_filtered{position={tonumber(ARGS.kv.x)+.5,tonumber(ARGS.kv.y)+.5}}) do if q.type~="resource" then e=q end end
for n,id in pairs{red=1,green=2} do local t={} for _,c in pairs(defines.wire_connector_id) do if c==id then end end local s=e.get_signals(n=="red" and defines.wire_connector_id.circuit_red or defines.wire_connector_id.circuit_green) for _,x in pairs(s or {}) do t[#t+1]=x.signal.name.."="..x.count end rcon.print(e.name.." "..n..": "..table.concat(t," ")) end
local b=e.get_control_behavior() if b then local ok,c=pcall(function() return b.circuit_condition end) if ok then rcon.print(serpent.line(c)) end end
