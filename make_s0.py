"""s0: lightning rods, accumulators and the poles that join them to the kit's."""
from lib import *
L = Lay("s0_power")
for x, y in [(-60, -103), (-38, -88), (-54, -87), (-57, -115)]: L.add("lightning-rod", x, y)
L.pole((-39, -90), (-55, -111))
for y in (-113, -111, -109):
    for x in (-66, -64, -61, -59): L.add("accumulator", x, y)
for x in (-56, -53):
    for y in (-112, -109): L.add("accumulator", x, y)
L.write()
