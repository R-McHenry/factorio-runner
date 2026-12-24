-- stops the play unless the ship is at PLANET. ARGS name=ship PLANET
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name then local at = p.space_location and p.space_location.name local w for _, q in ipairs(ARGS.words) do if not q:find("=") then w = q end end
 if at ~= w then error(p.name .. " is at " .. tostring(at) .. ", not at " .. tostring(w)) end rcon.print(p.name .. " at " .. at) end end
