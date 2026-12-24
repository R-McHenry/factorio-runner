for _, p in pairs(game.forces.player.platforms) do local s = p.surface local t = {} for _, e in pairs(s.find_entities_filtered{type = {"tile-ghost"}}) do t[#t + 1] = math.floor(e.position.x) .. "," .. math.floor(e.position.y) end
 rcon.print("floor " .. s.count_tiles_filtered{name = "space-platform-foundation"} .. " wait " .. #t .. ": " .. table.concat(t, " "):sub(1, 600)) end
