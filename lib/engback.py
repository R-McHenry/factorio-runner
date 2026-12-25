"""The engine belts of the blue block are fed at their heads from the robots' stock: the two provider chests there became requesters and their hands were turned round."""
from balance import *
g=main(); print(want(g,[(608,140),(590,150)],'engine-unit',300))
print(g.lua("local s=game.surfaces.nauvis for _,p in pairs{{607.5,140.5},{589.5,150.5}} do local e=s.find_entities_filtered{position=p,type='inserter'}[1] e.direction=4 rcon.print(e.name..e.pickup_position.x..'->'..e.drop_position.x) end"))
