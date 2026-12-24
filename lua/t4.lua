for _, p in pairs(game.forces.player.platforms) do local s = p.surface
 for y = 1, 5 do local r = "" for x = -30, -6 do local t = s.get_tile(x, y).name r = r .. (t == "space-platform-foundation" and "#" or t == "empty-space" and "." or "?") end rcon.print(y .. " " .. r) end
 for y = -12, 11 do local r = "" for x = -6, 8 do local t = s.get_tile(x, y).name r = r .. (t == "space-platform-foundation" and "#" or t == "empty-space" and "." or "?") end rcon.print(y .. " " .. r) end end
