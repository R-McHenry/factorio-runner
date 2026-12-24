-- floor ghosts of a platform taken back (a player's cancel): a paste lays them into the collectors' mouths, which then catch nothing. ARGS SURFACE
local n = 0 for _, g in pairs(game.surfaces[ARGS.words[1]].find_entities_filtered{type = "tile-ghost"}) do g.destroy() n = n + 1 end rcon.print("floor ghosts taken back " .. n)
