local c={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type="entity-ghost"}) do c[e.ghost_name]=(c[e.ghost_name] or 0)+1 end rcon.print(serpent.line(c))
