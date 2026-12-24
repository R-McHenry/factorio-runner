-- ghosts of a kind on Nauvis taken back (a player's cancel). ARGS x NAME
local n = 0 for _, g in pairs(game.surfaces.nauvis.find_entities_filtered{type = "entity-ghost", ghost_name = ARGS.words[2]}) do g.destroy() n = n + 1 end rcon.print("taken back " .. n)
