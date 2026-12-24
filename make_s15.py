from grow import *
d, lay, j = main("s15", 14, research="rocket-silo", groups=[("feore14", "coal12", "feore15", "feplate13"), ("steel9",), ("feplate4",)], start="s14", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("coal12", "feore14", "feore15", "feplate13"), repole=(55, -46, 142, 60))
without(lay, "s15a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
