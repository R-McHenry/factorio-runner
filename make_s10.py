from grow import *
d, lay, j = main("s10", 9, research="rocket-silo", groups=[("rocketstuff", "rfuel"), ("pu",), ("white",), ("white2",)], start="s09", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s10a", ["lab1in", "b1", "b2", "b3", "b4", "b5", "silo", "pad"]); split(lay, "s10silo", ["silo"]); split(lay, "s10pad", ["pad"])
