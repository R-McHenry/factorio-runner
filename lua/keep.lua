-- takes back every order to take a chest down: on=
for _,e in pairs(game.surfaces[ARGS.kv.on].find_entities_filtered{type={"container","logistic-container","inserter","roboport"},to_be_deconstructed=true,force="player"}) do e.cancel_deconstruction("player") rcon.print("kept "..e.name.." "..e.position.x..","..e.position.y) end
