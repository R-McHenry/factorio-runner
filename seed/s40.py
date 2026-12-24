"""Robots again: the seed's acid plant gets sulfur (from the city's sulfur stop, four of whose chests become provider chests) and plates by a requester chest."""
from cluster import *; from g import *
g=main(); L=Layout(); L.at('requester-chest',21,-28,request_filters=reqs({'sulfur':100,'iron-plate':40})); print(L.paste(g)); run(g,3,stop=False); print(have(g,'sulfur','requester-chest'))
print(g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={21.5,-27.5}}[1] rcon.print(e and serpent.line(e.get_inventory(1).get_contents()) or 'none')"))
# Later (24 Dec, 22:15): that chest went to (12,-25) to bring coal to the seed's plastic plant; without it petroleum fills the refinery and lubricant, frames and robots stop.
