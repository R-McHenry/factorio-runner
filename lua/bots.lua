-- what the carrier robots carry, and what waits for them
local s=game.surfaces.nauvis local c,n={},0
for _,r in pairs(s.find_entities_filtered{type={"logistic-robot","construction-robot"}}) do local i=r.get_inventory(defines.inventory.robot_cargo) local k=r.type:sub(1,3).." " ..(i and i[1].valid_for_read and i[1].name or "empty") c[k]=(c[k] or 0)+1 end
local o={} for k,v in pairs(c) do o[#o+1]=k.."="..v end
for _,p in pairs(s.find_entities_filtered{type="roboport"}) do o[#o+1]=("port %d,%d charging %d waiting %d"):format(p.position.x,p.position.y,p.logistic_cell.charging_robot_count,p.logistic_cell.to_charge_robot_count) end
rcon.print(table.concat(o,"\n"))
