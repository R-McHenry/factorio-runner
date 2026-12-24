from grow import *
d, lay, j = main("s10", 9, research="rocket-silo", groups=[("feore9", "feplate9", "coal9"), ("white", "white2"), ("pipes",), ("rocketstuff", "rfuel"), ("pu",)], start="s09", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("coal9", "feore9", "feplate9", "pipes"))
without(lay, "s10a", ["lab1in", "b1", "b2", "b3", "b4", "b5", "silo", "pad"]); split(lay, "s10silo", ["silo"]); split(lay, "s10pad", ["pad"])
