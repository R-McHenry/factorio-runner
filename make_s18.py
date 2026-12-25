from grow import *
d, lay, j = main("s18", 17, research="rocket-silo", groups=[("feplate13",), ("feplate4",), ("feplate11",), ("feplate7",)], start="s17", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("feplate13", "feplate4", "feplate11", "feplate7"))
without(lay, "s18a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
