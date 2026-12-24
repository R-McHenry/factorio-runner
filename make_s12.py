from grow import *
d, lay, j = main("s12", 11, research="rocket-silo", groups=[("feore12",), ("feore13",), ("feore14", "coal12", "feore15", "feplate13"), ("steel9",), ("feplate3",), ("feplate7",), ("feplate11",)], start="s11", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("feplate11",))
ports = [f"rp_e{i}" for i in range(1, 6)]
without(lay, "s12a", ["lab1in", "b1", "b2", "b3", "b4", "b5"] + ports); split(lay, "s12port", ports)
