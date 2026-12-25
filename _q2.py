from s22_walls import *
r=Run(log=False)
print(r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'locomotive','cargo-wagon'},area={{200,-100},{255,20}}}) do e.order_deconstruction('player') n=n+1 end rcon.print(n)"))
