"""s27: circuits for the workshops: the shelf of copper cable (4,800 idle) takes electronic circuits instead."""
from lib import *
if __name__ == "__main__":
    L = Lay("s27_circuits"); L.ins(-27, -86, "W", kind="fast-inserter", only="electronic-circuit", **limit("electronic-circuit", 1500)); L.write()
