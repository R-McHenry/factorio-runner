from grow import *
d, lay, j = main("s14", 13, research="rocket-silo", groups=[("acid",), ("light",), ("rocketstuff", "rfuel"), ("solid2",)], start="s13", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s14a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
