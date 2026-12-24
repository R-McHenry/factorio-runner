-- order out one thing on another planet by name: surface= name= x= y=
for _,e in pairs(game.surfaces[ARGS.kv.surface].find_entities_filtered{name=ARGS.kv.name,position={tonumber(ARGS.kv.x)+.5,tonumber(ARGS.kv.y)+.5},radius=1.5}) do rcon.print(e.name..' '..tostring(e.order_deconstruction('player'))) end
