for _,p in pairs(game.forces.player.platforms) do rcon.print(p.name..' '..p.index..' '..tostring(p.surface and p.surface.name)) end for _,s in pairs(game.surfaces) do rcon.print(s.name) end
