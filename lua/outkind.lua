-- every NAME in a box ordered up: ARGS NAME x0= y0= x1= y1=
local k=ARGS.kv local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name=ARGS.words[1],force='player',area={{k.x0,k.y0},{k.x1,k.y1}}}) do e.order_deconstruction(game.forces.player) n=n+1 end rcon.print(n..' ordered up')
