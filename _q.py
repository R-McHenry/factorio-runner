import sys
from s17_order import *
r=Run(log=False)
for n in sys.argv[1:]:
    r.load(n); print(n, r.clock(), r.lua("local v=game.surfaces.nauvis.find_entities_filtered{type='spider-vehicle',force='player'}[1] rcon.print(v and (v.position.x..','..v.position.y..' hp '..v.health) or 'none')"), "spidertron stock", r.stock("spidertron"), r.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='pumpjack',force='player'}) do n=n+1 end rcon.print('jacks '..n)"), "ghosts", dict(r.ghosts()))
