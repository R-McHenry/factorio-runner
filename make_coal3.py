"""The third coal pits on Vulcanus, when all 25 drills of the first two were dry (110 h): a row of 24 along a new belt y=90, which joins the old belt at (1,82). Writes out/coal3.fkp; the poles are wired in play (lua/wire.lua)."""
from isle import *
d = Draw("k4_")
for x in range(-48, 1): d.put("k", "transport-belt", x, 90, "E")
for y in range(90, 82, -1): d.put("k", "transport-belt", 1, y, "N")
for x in range(-46, 0, 4): d.put("k", "electric-mining-drill", x, 88, "S", "resource=coal"); d.put("k", "electric-mining-drill", x, 92, "N", "resource=coal")
for x in range(-44, 0, 8): d.put("k", "medium-electric-pole", x, 88)
if __name__ == "__main__": l = d.layout(); print(list(invariant_clash(l))[:3]); save(l, "coal3")
