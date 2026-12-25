-- ghosts of one name taken back in a box: ARGS NAME x0= y0= x1= y1=
local k=ARGS.kv local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',ghost_name=ARGS.words[1],area={{k.x0,k.y0},{k.x1,k.y1}}}) do e.destroy() n=n+1 end rcon.print(n..' taken back')
