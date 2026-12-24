"""The coal mine's belts go red (one shaft carried all a yellow belt can)."""
from g import *; from cluster import *; g=main()
print(g.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name={'transport-belt','underground-belt'},force='player',area={{329,97},{425,193}}}) do if e.order_upgrade{target='fast-'..e.name,force='player'} then n=n+1 end end rcon.print(n)"))
