from grow import *
d, lay, j = main("s17", 16, research="rocket-silo", groups=[("water3",)], start="s16", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s17a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
