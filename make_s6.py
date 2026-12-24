"""s6: a the north roboport, pumpjacks and crude line; b refinery and sulfur; slot files for the pipe slot."""
from lib import *
from make_s1 import slot
a = Lay("s6a_wells")
a.add("roboport", -40, -125); a.pole((-38, -122), (-30, -118), (-35, -123)); a.add("pumpjack", -33, -121)
a.write()
b = Lay("s6b_oil"); b.used = {c: n for c, n in a.used.items() if n != POLE}
b.add("pumpjack", -29, -121); b.add("pumpjack", -25, -120); b.pipe((-32, -124), (-32, -123), (-24, -123), (-24, -122))
b.add("oil-refinery", -33, -127, recipe="basic-oil-processing")
b.pipe((-31, -130), (-31, -131), (-36, -131), (-36, -124), (-36, -122), (-35, -122)); b.add("pipe-to-ground", -35, -121, "N"); b.add("pipe-to-ground", -35, -117, "S")
b.pipe((-35, -116), (-35, -113), (-34, -113)); b.add(CHEM, -33, -115, "S", recipe="sulfur"); b.pipe((-31, -110), (-31, -113), (-32, -113))
b.ins(-33, -117, "S"); b.add(STORE, -33, -118, bar=3, **only("sulfur"))
b.pole((-37, -127), (-27, -118)); b.write()
for name, r, n in (("pj", "pumpjack", 3), ("chem", "chemical-plant", 3), ("ref", "oil-refinery", 1), ("ptg", "pipe-to-ground", 30), ("tank", "chemical-plant", 8)):
    s = Lay("_slot_" + name); slot(s, -36, recipe=r, stock=n, bar=3, out="active-provider-chest", pipe=20, **({"stone_brick": 20} if r == "oil-refinery" else {})); s.write()
s = Lay("_slot_pipe"); slot(s, -36, recipe="pipe", stock=150, bar=3, out="active-provider-chest", iron_plate=60); s.write()
