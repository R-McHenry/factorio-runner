-- biters in the air of the base: units by 20-tile cell, spawners near, turrets and their kills
local s=game.surfaces.nauvis local c={} for _,e in pairs(s.find_entities_filtered{force="enemy",type="unit"}) do local k=math.floor(e.position.x/20)*20 ..","..math.floor(e.position.y/20)*20 c[k]=(c[k] or 0)+1 end
local n={} for _,e in pairs(s.find_entities_filtered{force="enemy",type={"unit-spawner","turret"}}) do n[#n+1]=e.name.."@"..math.floor(e.position.x)..","..math.floor(e.position.y) end
local t={} for _,e in pairs(s.find_entities_filtered{force="player",type="ammo-turret"}) do t[#t+1]=math.floor(e.position.x)..","..math.floor(e.position.y).." k"..e.kills.." a"..e.get_inventory(1).get_item_count() end
rcon.print("units "..serpent.line(c).."\nnests "..table.concat(n," ").."\nturrets "..table.concat(t,"; "))
