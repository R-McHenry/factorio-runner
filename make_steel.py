"""Steel: six drills on the iron field's south rows, nine furnaces for iron and nine for steel hand to hand (one feeds one exactly), coal on one lane of the steel's belt."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame labs1 ports1 mine_poles port_ne h3a h3b h3c fe1 fe1_d0 fe1_d1 fe1_d2 fe1_d3 arm1 arm1e s_guns s_drill s_circ s_mags coal_line coal_more cu1 cu1_d0 cu1_d1 stone1 sc_red sc_green labs8".split(); fac.LATER[:] = []
s = Lay("steel")
s.belt((-19, 81), (22, 81), (22, 58)); s.under(22, 57, 22, 55); s.belt((22, 54), (23, 54), last="N") if 0 else s.add("transport-belt", 22, 54, "E")
s.belt((23, 54), (23, 33))
s.add("splitter", 25, 56, "W"); s.add("transport-belt", 24, 55, "N"); s.add("transport-belt", 24, 54, "W")
s.add("splitter", 17, 56, "W"); s.add("transport-belt", 16, 55, "N"); s.add("transport-belt", 16, 54, "W"); s.belt((15, 55), (15, 34))
def group(l, g):
    y = 51 - 7 * g
    for _ in range(3):
        a, b = y, y + 1
        l.ins(22, b, "W"); l.add("stone-furnace", 21, b); l.ins(19, b, "W"); l.add("stone-furnace", 18, b); l.ins(16, a, "E"); l.ins(16, b, "W"); y -= 2
    l.pole(22, y + 1); l.pole(19, y + 1); l.pole(16, y + 1)
s.pole(22, 53); s.pole(19, 53); group(s, 0)
s.ins(15, 33, "N", "inserter", **filt("steel-plate")); s.add("storage-chest", 15, 32); s.pole(16, 33, "small-electric-pole")
for x in (-18, -14, -10):
    s.add("electric-mining-drill", x, 79, "S"); s.add("electric-mining-drill", x, 83, "N")
s.pole(-16, 80, "small-electric-pole"); s.pole(-12, 80, "small-electric-pole"); s.link("small-electric-pole", near=["fe1", "cu1", "sc_red", "coal_line", "mine_poles", "coal_more"]); s.save(); fac.STANDING.append("steel")
t = Lay("steel_b"); group(t, 1); group(t, 2); t.link(near=["steel", "cu1"]); t.save()
