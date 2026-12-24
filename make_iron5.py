"""Stage 9a: the last iron ore of the island that no drill reached: five drills in the gaps along the west shore and between the mines, each onto a belt already there."""
from isle import *
W = drop(world("iron4"), rect(-52, 43, -50, 45) | rect(-53, 43, -53, 49)); dr = Draw("n_")
for x, y, f in ((-54, 48, "S"), (-53, 44, "N"), (-51, 40, "S"), (-33, 37, "E"), (-35, 48, "S")): dr.put("iron5", "electric-mining-drill", x, y, f, "resource=iron-ore")
dr.put("iron5", "transport-belt", -54, 50, "E")
finish("iron5", W, dr.layout(), {"iron5": lambda k: k.startswith("n_")}, keep=hubs_ground())
