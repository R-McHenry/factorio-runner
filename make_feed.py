"""The blue works' own supply: iron off the block's belt, copper off cu1's plate belt, a roboport among the works, and a belt of blue (and military) packs round the block's labs."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame ports1 mine_poles port_ne h3a h3b h3c fe1 arm1 arm1e s_guns s_drill s_circ s_mags coal_line coal_more cu1 cu1_d0 cu1_d1 stone1 mall1 mall2 labs8 labs16 steel steel_b block_belts block block_labs blue depots feed".split(); fac.LATER[:] = []
f = Lay("feed", over=["block_belts", "cu1"])
f.add("splitter", 0, 10, "E"); f.belt((1, 9), (1, 6), (2, 6), (2, -11), (1, -11), (1, -12), last="N")
f.add("splitter", 9, 23, "N"); f.belt((8, 22), (5, 22), (5, 12)); f.under(5, 11, 5, 9); f.belt((5, 8), (5, 1), (3, 1), (3, -12), last="N")
f.save()
p = Lay("blue_port"); p.add("roboport", 24, -32); p.pole(32, -13); p.cover(near=["blue"]); p.link(near=["blue", "port_ne", "kit", "op_frame"]); p.save()
c = Lay("circ")          # circuits straight off the two belts: two cable machines feed the one between them
for y in (-1, -9): c.ins(1, y, "W", "long-handed-inserter"); c.add("assembling-machine-1", -1, y, recipe="copper-cable")
c.add("assembling-machine-1", -1, -5, recipe="electronic-circuit"); c.ins(1, -5, "W", "fast-inserter"); c.ins(-1, -3, "N", "fast-inserter"); c.ins(-1, -7, "S", "fast-inserter")
c.ins(-3, -5, "W", **upto("electronic-circuit", 400)); c.add("storage-chest", -4, -5); c.ins(-3, -9, "W", **upto("copper-cable", 200)); c.add("storage-chest", -4, -9)
c.ins(4, -1, "E"); c.add("assembling-machine-1", 6, -1, recipe="copper-cable"); c.ins(6, -3, "N", "fast-inserter"); c.ins(4, -5, "E", "long-handed-inserter")
c.add("assembling-machine-1", 6, -5, recipe="electronic-circuit"); c.ins(8, -5, "E", **upto("electronic-circuit", 400)); c.add("storage-chest", 9, -5)
c.ins(1, 3, "W"); c.add("assembling-machine-1", -1, 3, recipe="pipe"); c.ins(-3, 3, "W", **upto("pipe", 120)); c.add("passive-provider-chest", -4, 3)
c.cover(near=["plant", "kit", "op_frame", "port_ne"]); c.link(near=["plant", "kit", "op_frame", "port_ne"]); c.save()
b = Lay("lab_belt")
b.add("requester-chest", 62, 22, request_filters=req(chemical_science_pack=30)); b.ins(63, 22, "E"); b.belt((64, 22), (84, 22), (84, 34), (65, 34))
for x in range(66, 82, 3): b.ins(x, 23, "S"); b.ins(x, 33, "N")
b.cover(near=["block_labs", "block"]); b.link(near=["block_labs", "block"]); b.save()
# the pumpjacks of the blue works alone, with power: the first crude opens oil-processing, which the works wait for
B = read_layout(OUT + "/blue.fkp"); j = Lay("jacks", over=["blue"])
for e in B.entities.values():
    if e.name == "pumpjack": j.add("pumpjack", *B.xy(e))
for x in (10, 19, 27): j.pole(x, -14)
j.pole(32, -13); j.save()
