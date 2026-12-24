for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{name=ARGS.kv.name,force="player"}) do rcon.print(e.name.." "..e.position.x..","..e.position.y) end
