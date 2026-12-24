"""s24: solid fuel from the petroleum the full refinery cannot get rid of; it burns in the boilers of s22 and goes into the rockets' fuel."""
from lib import *
if __name__ == "__main__":
    L = Lay("s24_solidfuel")
    L.add(CHEM, -32, -121, "W", recipe="solid-fuel-from-petroleum-gas")
    L.add(PIPE, -34, -122); L.ins(-33, -123, "S"); L.add(PASS, -33, -124)
    L.write()
