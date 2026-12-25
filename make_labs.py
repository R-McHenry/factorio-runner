"""The packs' second belt: blue from the works' chest to the block's labs, military put on its other lane on the way, and a second row of labs either side."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame ports1 mine_poles port_ne h3a h3b h3c fe1 cu1 stone1 sc_green mall1 steel steel_b block_belts block block_labs blue feed circ blue_port depots".split(); fac.LATER[:] = []
b = Lay("lab_belt"); LX = [66, 69, 72, 75, 78, 81]
b.ins(43, -52, "E"); b.belt((44, -52), (44, -53), (64, -53), (64, 18), (84, 18), (84, 38), (65, 38))
b.cover(near=["blue"]); b.link(near=["blue"]); b.save(); fac.STANDING.append("lab_belt")
l = Lay("labs_b")
for x in LX:
    for y, o, out, back in ((21, 23, "N", "S"), (35, 33, "S", "N")):      # red and green go out from the first row, blue and military come back from the second
        l.add("lab", x, y); l.ins(x - 1, o, out); l.ins(x + 1, o, back); l.ins(x, 19 if y == 21 else 37, back)
l.cover(near=["block_labs", "block"]); l.link(near=["block_labs", "block"]); l.save(); fac.STANDING.append("labs_b")
m = Lay("mil"); x, y = 58, 13; hub_core(m, x, y, coal=40, iron_plate=30, stone_brick=30, firearm_magazine=20, steel_plate=10, copper_plate=20, piercing_rounds_magazine=6, grenade=6, stone_wall=12)
A = "assembling-machine-2"
m.ins(x + 1, y, "E"); m.add(A, x + 3, y, recipe="military-science-pack"); m.ins(x + 5, y, "E")
m.ins(x, y + 1, "S"); m.add(A, x, y + 3, recipe="piercing-rounds-magazine"); m.ins(x + 2, y + 3, "E", **upto("piercing-rounds-magazine", 400)); m.add("storage-chest", x + 3, y + 3)
m.ins(x - 1, y, "W"); m.add(A, x - 3, y, recipe="grenade"); m.ins(x - 3, y - 2, "N", **upto("grenade", 40)); m.add("passive-provider-chest", x - 3, y - 3)
m.ins(x, y - 1, "N"); m.add(A, x, y - 3, recipe="stone-wall"); m.ins(x - 2, y - 3, "W", **upto("stone-wall", 60))
m.cover(near=["block", "sc_green", "port_ne"]); m.link(near=["block", "sc_green", "port_ne", "block_labs"]); m.save()
f = Lay("h3_brick", over=["h3a"]); f.ins(40, 5, "S", **filt("stone", "coal")); f.add("stone-furnace", 40, 7); f.ins(38, 7, "W", **upto("stone-brick", 200)); f.add("storage-chest", 37, 7); f.save()
t = Lay("coal_tap"); t.pole(51, 56); t.ins(35, 55, "N", **upto("coal", 800)); t.add("storage-chest", 35, 54); t.cover(near=["coal_line", "ports1"]); t.link(near=["coal_line", "ports1"]); t.save()
# the first shop's later work: piercing rounds twice, labs, better machines (new hands with new limits; the old ones hold the old goods)
v = Lay("mall1_b", over=["mall1", "sc_red"])
for x, y, d in ((17, 27, "E"), (16, 28, "S"), (16, 26, "N")): v.ins(x, y, d)
v.ins(19, 29, "S", **upto("assembling-machine-2", 40)); v.ins(18, 30, "E", **upto("piercing-rounds-magazine", 800)); v.ins(14, 24, "W", **upto("lab", 8)); v.save()
v = Lay("mall1_ptg", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("pipe-to-ground", 120)); v.save()
