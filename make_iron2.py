"""The second iron works: fifteen drills on the field's rich south, twelve steel furnaces (as good as 24 of stone), plates to the splitter that feeds the block and the blue works."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame ports1 mine_poles port_ne h3a h3b h3c fe1 fe1_d0 fe1_d1 fe1_d2 fe1_d3 arm1 arm1e s_guns s_drill s_circ s_mags coal_line coal_more cu1 cu1_d0 cu1_d1 stone1 mall1 steel steel_b block_belts block block_labs blue feed circ depots coal_tap mil".split(); fac.LATER[:] = []
f = Lay("fe2", over=["coal_line", "s_circ", "ports1"]); X = -14
f.belt((-36, 69), (-15, 69)); f.belt((X, 69), (X, 42)); f.belt((X + 1, 54), (X + 1, 33)); f.under(X + 1, 32, X + 1, 30); f.belt((X + 1, 29), (X + 1, 9), (-1, 9))
f.add("splitter", 2, 60, "S"); f.belt((1, 61), (1, 69), (-3, 69)); f.under(-4, 69, -6, 69); f.belt((-7, 69), (-13, 69))
for y in (53, 51, 49, 46, 44, 42):
    for fx, i1, i2, a, b in ((X - 2, X - 1, X - 1, "W", "E"), (X + 4, X + 2, X + 2, "E", "W")):
        f.add("steel-furnace", fx, y + 1)
        if a == "W": f.ins(i1, y + 1, "W"); f.ins(i2, y, "E", "long-handed-inserter")
        else: f.ins(i1, y + 1, "E", "long-handed-inserter"); f.ins(i2, y, "W")
for y in (55, 48, 41): f.pole(X - 1, y)
f.link(near=["ports1", "fe1", "mine_poles"]); f.save(); fac.STANDING.append("fe2")
d = Lay("fe2_d", over=["fe2"])
d.belt((-20, 81), (-35, 81)); d.belt((-10, 88), (-36, 88), (-36, 70), last="N")
for x in (-22, -25, -29, -32): d.add("electric-mining-drill", x, 79, "S"); d.add("electric-mining-drill", x, 83, "N")
for x in (-11, -14, -17, -21, -24, -27, -30): d.add("electric-mining-drill", x, 86, "S")
d.cover(near=["mine_poles", "fe1", "steel"]); d.link(near=["mine_poles", "fe1"]); d.save()
v = Lay("mall1_sf", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("steel-furnace", 20)); v.save()
v = Lay("mall1_p2", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("piercing-rounds-magazine", 800)); v.save()
# steel2: the west row's plates go hand to hand into six steel furnaces; the ore belt's end is led west and back north past them for the coal
s = Lay("steel2", over=["fe2"])
s.belt((X, 42), (X, 40), (-23, 40), (-23, 51))
for y in (51, 49, 46, 44, 42):
    s.ins(-18, y + 1, "W"); s.add("steel-furnace", -19, y + 1); s.ins(-21, y, "E", "long-handed-inserter", **filt("coal")); s.ins(-21, y + 1, "W")
s.belt((-22, 43), (-22, 53)); s.ins(-22, 54, "S", **upto("steel-plate", 300)); s.add("passive-provider-chest", -22, 55)
for y in (48, 41, 53): s.pole(-21, y)
s.link(near=["fe2", "ports1", "fe1", "mine_poles"]); s.save()
