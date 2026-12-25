-- the belts of a box on a surface ordered up with what lies on them: ARGS surface= x0= y0= x1= y1=
local k=ARGS.kv local n=0 for _,e in pairs(game.surfaces[k.surface].find_entities_filtered{name='transport-belt',area={{k.x0,k.y0},{k.x1,k.y1}}}) do if e.order_deconstruction(game.forces.player) then n=n+1 end end rcon.print(n..' belts ordered up')
