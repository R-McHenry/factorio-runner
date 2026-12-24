local s = game.surfaces.fulgora
for _, r in pairs(s.find_entities_filtered{name = "roboport"}) do rcon.print("robots " .. r.get_inventory(defines.inventory.roboport_robot).get_item_count() .. " inserted " .. r.insert{name = "construction-robot", count = 20} .. " now " .. r.get_inventory(defines.inventory.roboport_robot).get_item_count() .. " energy " .. r.energy) end
