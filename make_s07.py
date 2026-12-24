from grow import *
d, lay, j = main("s07", 6, research="logistics", groups=[("red2", "green2", "blue2", "mil2", "red_up", "green", "blue"), ("feore7", "coal7"), ("feplate7",), ("cable8",), ("circuit7",), ("gear7",)], start="s06", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",))
without(lay, "s07a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
