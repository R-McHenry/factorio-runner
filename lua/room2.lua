-- free slots of the hubs. ARGS x
for _, p in pairs(game.forces.player.platforms) do local h = p.hub.get_inventory(defines.inventory.hub_main) rcon.print(p.name .. " slots " .. #h .. " free " .. h.count_empty_stacks()) end
