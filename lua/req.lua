-- every requester chest: where, what it asks for, what it holds
local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name="requester-chest"}) do local r={} for _,sc in pairs(e.get_logistic_sections().sections) do for _,f in pairs(sc.filters) do if f.value then r[#r+1]=f.value.name.."="..f.min end end end local h={} for _,i in pairs(e.get_inventory(1).get_contents()) do h[#h+1]=i.name.."="..i.count end
o[#o+1]=math.floor(e.position.x)..","..math.floor(e.position.y).." asks "..table.concat(r," ").." | holds "..table.concat(h," ") end rcon.print(table.concat(o,"\n"))
