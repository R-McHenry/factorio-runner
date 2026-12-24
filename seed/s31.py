"""The water main goes under the street in one jump (a joint of it stood on the track)."""
from cluster import *; from g import *
g=main(); print(decon(g,125,-48,146,-48,['pipe-to-ground'])); run(g,1); L=Layout()
for a,b in ((125,132),(133,141),(142,146)): L.at('pipe-to-ground',a,-48,d=W); L.at('pipe-to-ground',b,-48,d=E)
L.at('straight-rail',136,-48,2,2); print(L.paste(g)); run(g,1.5); print(ghosts(g)); print(g.lua("for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{136,-48.9},{138,-46}}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y) end"))
