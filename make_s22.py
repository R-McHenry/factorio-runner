"""s22: the kit's uranium does not last: two boilers on rocket fuel in the places of the two heat exchangers, on the same water and steam."""
from lib import *
if __name__ == "__main__":
    L = Lay("_s22_boilers")
    for x in (-29, -25): L.add("boiler", x, -109, "S"); L.ins(x, -110, "N"); L.add(REQ, x, -111, **reqs(rocket_fuel=10))
    L.write()
