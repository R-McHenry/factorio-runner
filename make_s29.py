"""s29: gears for the workshops: the shelf of copper plates (2,200 lie in the storage chests) takes gears instead."""
from lib import *
if __name__ == "__main__":
    L = Lay("s29_gears"); L.ins(-27, -83, "W", kind="fast-inserter", only="iron-gear-wheel", **limit("iron-gear-wheel", 600)); L.write()
