from grow import *
d, lay, j = main("s11", 10, research="rocket-silo", groups=[("acid",), ("circuit11",), ("feore11", "coal11"), ("feplate4",), ("cuplate9",), ("feplate11",), ("cable11",), ("rcirc",), ("pu",)], start="s10", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s11a", ["lab1in", "b1", "b2", "b3", "b4", "b5", "rp_w1", "rp_w2", "rp_w3"]); split(lay, "s11port", ["rp_w1", "rp_w2", "rp_w3"])
