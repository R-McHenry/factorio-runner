"""White science's way to the labs: a roboport by the blue block, and a chest there that asks for the packs and puts them on the free lane of the blue belt."""
from lib import *
L = Lay("whiteway"); L.put("roboport", -112, 43)
L.ask(-107, 41, {"space-science-pack": 100}); L.ins(-107, 40, "S", kind="fast-inserter")
b = cells_of("blue", "bus2")
print(b & set(L.at)); st = [p for p in poles_of("blue") if p[1] < -100 and p[2] > 36]; print(st)
L.save(pole="medium-electric-pole", stand=st, off=b)
