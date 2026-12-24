-- reading: electric networks: poles, machines and their energy, wires near the kit
local s=game.surfaces.nauvis local n={} for _,e in pairs(s.find_entities_filtered{type="electric-pole"}) do local k=e.electric_network_id n[k]=n[k] or {} n[k][#n[k]+1]=math.floor(e.position.x)..","..math.floor(e.position.y) end
for k,v in pairs(n) do rcon.print("net "..k..": "..table.concat(v," ")) end
local o={} for _,e in pairs(s.find_entities_filtered{type={"assembling-machine","roboport","solar-panel"}}) do o[#o+1]=e.name.." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..math.floor(e.energy).."/"..math.floor(e.electric_buffer_size).." net "..tostring(e.electric_network_id).." st "..e.status end rcon.print(table.concat(o,"\n"))
