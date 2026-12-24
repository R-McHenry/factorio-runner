for _,g in pairs(game.surfaces.nauvis.find_entities_filtered{type="entity-ghost"}) do rcon.print(g.ghost_name.." "..g.position.x..","..g.position.y) end
