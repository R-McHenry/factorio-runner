from grow import *
d, lay, j = main("s15", 14, research="rocket-silo", groups=[("coal12",), ("steel9",), ("feplate4",)], start="s14", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s15a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
