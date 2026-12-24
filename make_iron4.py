"""Stage 7a: the last of the iron. Both rows beside the first mine missed the ore row y=37 by half a tile;
six drills take it, and the shore strip x=-52, once the dead ones are out of the way."""
from isle import *
OLD = rect(-52, 32, -35, 38)
W = drop(world("raft"), OLD | rect(-52, 39, -32, 41)); dr = Draw("m_")
for x in (-50, -47, -44, -41, -38): dr.put("iron4", "electric-mining-drill", x, 36, "S", "resource=iron-ore")
dr.put("iron4", "electric-mining-drill", -50, 33, "W", "resource=iron-ore")
for x in range(-37, -53, -1): dr.put("iron4", "transport-belt", x, 38, "W")
for y in range(33, 38): dr.put("iron4", "transport-belt", -52, y, "S")
for x in (-48, -41): dr.put("iron4", "medium-electric-pole", x, 34)
finish("iron4", W, dr.layout(), {"iron4": lambda k: k.startswith("m_")}, keep=hubs_ground())
# the ore turned from the steel line into the plate line: across the first mine's old belt, east and up to the first row of furnaces
t = Draw("t_"); t.put("ore_turn", "transport-belt", -53, 41, "S"); t.put("ore_turn", "transport-belt", -53, 42, "E")
for x in range(-52, -39): t.put("ore_turn", "transport-belt", x, 42, "E")
save(t.layout(), "ore_turn")
