-- at=X,Y dir=N: the machine on that cell turned to face dir (0 north, 4 east, 8 south, 12 west), as the player's R key does
local x,y=ARGS.kv.at:match("(-?%d+),(-?%d+)") for _,e in pairs(game.surfaces.gleba.find_entities_filtered{type="assembling-machine",position={x+0.5,y+0.5},radius=0.4}) do e.direction=tonumber(ARGS.kv.dir) rcon.print(e.name.." faces "..e.direction) end
