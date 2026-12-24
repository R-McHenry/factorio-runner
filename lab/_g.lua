local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost'}) do o[#o+1]=e.ghost_name..' '..e.position.x..','..e.position.y end rcon.print(table.concat(o,' ; '))
