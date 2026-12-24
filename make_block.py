"""The science block: red and green packs on belts, from the end of the iron plate belt and of the copper plate belt, with its own labs.
Q (y 22) carries gears and copper, P (y 34) hands and belts, K (y 28) the packs; robots bring only the circuits."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame labs1 ports1 mine_poles port_ne h3a h3b h3c fe1 arm1 arm1e s_guns s_drill s_circ s_mags coal_line coal_more cu1 cu1_d0 cu1_d1 stone1 sc_red sc_green labs8 labs16 steel steel_b".split(); fac.LATER[:] = []
NEAR = ["kit", "op_frame", "sc_red", "steel", "steel_b", "cu1", "ports1", "coal_line"]
A1 = "assembling-machine-1"
b = Lay("block_belts", over=["fe1", "cu1"])
b.belt((-3, 10), (18, 10), (18, 21), (22, 21), (22, 28), (42, 28))
b.belt((9, 23), (9, 22), (20, 22)); b.under(21, 22, 23, 22) ; b.belt((24, 22), (24, 23), (26, 23), (26, 22), last="N") if 0 else None
b.belt((24, 22), (24, 24), (27, 24), (27, 23), last="N")          # the copper comes into Q from the south: one lane
RX, GX = [46, 49, 52, 55, 58], [46, 49, 52, 55, 58, 61]
LX = [66, 69, 72, 75, 78, 81]
b.belt((26, 22), (59, 22)); b.belt((34, 30), (34, 35), (43, 35), (43, 34), (62, 34)); b.belt((45, 28), (LX[-1] + 1, 28))
b.save()
m = Lay("block", over=["block_belts"])
# makers: gears for the red packs north of the iron; belts and hands either side of P's head
m.ins(30, 27, "N"); m.add(A1, 30, 25, recipe="iron-gear-wheel"); m.ins(30, 23, "N"); m.ins(29, 27, "N")
for x, r in ((27, "iron-gear-wheel"), (31, "transport-belt"), (37, "inserter"), (41, "iron-gear-wheel")):
    m.ins(x, 29, "S"); m.add(A1, x, 31, recipe=r)
m.ins(26, 29, "S"); m.ins(40, 29, "S"); m.ins(29, 31, "E"); m.ins(33, 31, "E"); m.ins(39, 31, "W"); m.ins(35, 31, "W")
m.ins(37, 33, "N"); m.add("requester-chest", 37, 34, request_filters=req(electronic_circuit=40))
for x in RX: m.ins(x, 23, "S"); m.add(A1, x, 25, recipe="automation-science-pack"); m.ins(x, 27, "S")
for x in GX: m.ins(x, 33, "N"); m.add(A1, x, 31, recipe="logistic-science-pack"); m.ins(x, 29, "N")
bad = set(fac.IDX["block_belts"]); old = Lay.free
Lay.free = lambda s, name, x, y, d=None, extra=(): old(s, name, x, y, d, extra) and all(c not in bad for c in s.cells(name, x, y, d))
m.cover(near=NEAR); m.link(near=NEAR); m.save()
l = Lay("block_labs", over=["block_belts"])
for x in LX: l.ins(x, 27, "N"); l.add("lab", x, 25); l.ins(x, 29, "S"); l.add("lab", x, 31)
l.cover(near=NEAR + ["block"]); l.link(near=NEAR + ["block"]); l.save()

d = Lay("depots", over=["fe1", "cu1"])        # the robots' chests take plates only while stock is low: the rest runs on to the block
d.ins(-4, 11, "W", "fast-inserter", **upto("iron-plate", 1500)); d.ins(-2, 11, "E", "fast-inserter", **upto("iron-plate", 1500))
for y in (26, 28): d.ins(10, y, "E", "fast-inserter", **upto("copper-plate", 1500))
d.save()
