"""s4: a the voiders at the ring's end, rods; b green science (belt, science, inserter side by side); c red science; d more mall slots."""
from lib import *
from make_s1 import slot
BLT, INSR, G, R = "transport-belt", "inserter", "logistic-science-pack", "automation-science-pack"
a = Lay("s4a_void")
for y in (-88, -86, -84, -82, -80): a.tl(REC, -63, y, "W"); a.ins(-59, y, "E"); a.ins(-59, y + 1, "E")
a.pole((-57, -85), (-57, -81), (-50, -80), (-42, -80), (-34, -80))
for x, y in [(-31, -89), (-71, -93), (-53, -111), (-38, -103), (-56, -80), (-33, -80), (-35, -111)]: a.add("lightning-rod", x, y)
a.write()
b = Lay("s4b_green")
b.pole((-42, -98), (-34, -98))
row = [BLT, G, INSR, G, BLT, G, INSR, "pipe"]
for i, r in enumerate(row):
    x = -60 + 4 * i; b.add(A1, x, -93, recipe=r); b.ins(x, -95, "N"); cx = x if r != "pipe" else x - 1
    b.ins(cx, -91, "N"); b.add(STORE if r != G else PASS, cx, -90, bar=2 if r != G else 4)
for x, d in ((-58, "W"), (-54, "E"), (-50, "W"), (-46, "E"), (-42, "W"), (-38, "E")): b.ins(x, -92, d)
b.write()
c = Lay("s4c_red")
c.pole((-50, -85), (-42, -85), (-34, -85))
for x in (-52, -48, -44, -40): c.add(A1, x, -82, recipe=R); c.ins(x, -80, "S"); c.ins(x, -84, "S"); c.add(PASS, x, -85, bar=4)
c.write()
if __name__ == "__main__":
    d = Lay("s4d_mall")
    slot(d, -48, recipe="fast-inserter", bar=2, out="passive-provider-chest"); slot(d, -44, recipe="medium-electric-pole", bar=2, out="passive-provider-chest")
    slot(d, -40, recipe="lab", bar=3, out="passive-provider-chest"); slot(d, -36, recipe="pipe-to-ground", bar=2, out="active-provider-chest")
    d.write()
