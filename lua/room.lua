-- free slots in the storage chests. No ARGS
for _, s in pairs(game.surfaces) do for _, e in pairs(s.find_entities_filtered{name = "storage-chest"}) do rcon.print(s.name .. " " .. e.position.x .. "," .. e.position.y .. " free slots " .. e.get_inventory(1).count_empty_stacks()) end end
