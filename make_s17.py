from grow import *
d, lay, j = main("s17", 16, research="rocket-silo", groups=[("feplate3", "coal3", "feore3"), ("water9",)], start="s16", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("coal3", "feore3", "feplate3"))
without(lay, "s17a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
