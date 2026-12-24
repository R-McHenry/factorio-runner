"""Stage 3d: the second iron mine runs dry about 5:40. Eight drills on the thick ore north of the first mine; their belt goes round the west shore into the old mine's belt."""
from isle import *
W = drop(world("north"), rect(-53, 47, -51, 49)); dr = Draw("m_")
for x in (-48, -45, -42, -39, -36): dr.put("iron3", "electric-mining-drill", x, 34, "N", "resource=iron-ore")
for x in (-47, -44, -41): dr.put("iron3", "electric-mining-drill", x, 30, "S", "resource=iron-ore")
for x in range(-35, -51, -1): dr.put("iron3", "transport-belt", x, 32, "W")
for y in range(32, 37): dr.put("iron3", "transport-belt", -51, y, "S")
for x in (-51, -52): dr.put("iron3", "transport-belt", x, 37, "W")
for y in range(37, 50): dr.put("iron3", "transport-belt", -53, y, "S")
finish("iron3", W, dr.layout(), {"iron3": lambda k: k.startswith("m_")}, keep=hubs_ground())
