-- which electric network each pole stands in, and what the recyclers and generators say: on=
local s=game.surfaces[ARGS.kv.on]
for _,e in pairs(s.find_entities_filtered{type="electric-pole",force="player"}) do local t={} for _,c in pairs(e.get_wire_connector(defines.wire_connector_id.pole_copper).connections) do local p=c.target.owner.position t[#t+1]=p.x..","..p.y end rcon.print(e.position.x..","..e.position.y.." net "..e.electric_network_id.." -> "..table.concat(t," ")) end
local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
for _,e in pairs(s.find_entities_filtered{name={"recycler","steam-engine","boiler","solar-panel","big-mining-drill","chemical-plant","electromagnetic-plant"},force="player"}) do rcon.print(e.name.." "..e.position.x..","..e.position.y.." "..tostring(st[e.status]).." en "..math.floor((e.energy or 0)/1000).." kJ") end
