-- every storage and provider chest: where and what it holds
local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={"storage-chest","passive-provider-chest","active-provider-chest","buffer-chest","iron-chest","steel-chest","wooden-chest"}}) do local h={} for _,i in pairs(e.get_inventory(1).get_contents()) do h[#h+1]=i.name.."="..i.count end
o[#o+1]=e.name:sub(1,4).." "..math.floor(e.position.x)..","..math.floor(e.position.y).." "..table.concat(h," ") end rcon.print(table.concat(o,"\n"))
