from grow import *
d, lay, j = main("s08", 7, research="logistics", groups=[("water3", "crude"), ("gas",), ("heavy",), ("light",), ("lube",), ("acid",), ("engines",), ("rcirc",), ("circuit7",), ("sulfur",), ("feplate7",)], start="s07", pole=["small-electric-pole", "medium-electric-pole"], surface=("water",), relay=("crude",))
without(lay, "s08a", ["lab1in", "b1", "b2", "b3", "b4", "b5"])
