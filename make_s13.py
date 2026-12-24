from grow import *
d, lay, j = main("s13", 12, research="rocket-silo", groups=[("cuore13", "coal5", "stone5"), ("cuplate9",), ("cuplate6",)], start="s12", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("coal5", "stone5"))
ports = [f"rp_n{i}" for i in range(1, 4)]
without(lay, "s13a", ["lab1in", "b1", "b2", "b3", "b4", "b5"] + ports); split(lay, "s13port", ports)
