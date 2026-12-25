"""The highway to the coal: nine ports up the coal belt from 8,-42 to the mine at 40,-420, each on the belt's own line of small poles."""
from lib import *
L = Lay("way_coal"); Y = [-88, -130, -172, -214, -256, -298, -340 - 13]
for y in Y:
    L.put("small-electric-pole", 1, y); m = 2 if y == -88 else 4; L.put("medium-electric-pole", m, y); L.put("roboport", m + 1, y - 1); L.w.append(("copper", L.at[1, y], L.at[m, y]))
for (px, py), (qx, qy), k, (x, y) in (((39, -386), (36, -388), "small-electric-pole", (32, -392)), ((39, -426), (36, -427), "medium-electric-pole", (32, -430))):
    L.put(k, px, py); L.put("medium-electric-pole", qx, qy); L.put("roboport", x, y); L.w.append(("copper", L.at[px, py], L.at[qx, qy]))
L.save()
# the ports at -297 and -352 stand 55 apart, carriers and builders cross 50: the two at the mine were a net of their own without a robot. One between them
L = Lay("way_coal_gap"); y = -326
L.put("small-electric-pole", 1, y); L.put("medium-electric-pole", 4, y); L.put("roboport", 5, y - 1); L.w.append(("copper", L.at[1, y], L.at[4, y]))
L.save()
