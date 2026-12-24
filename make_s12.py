"""s12: the packs' output hands stop at 600 of a kind in the network; a pole for the second blue pair; the chemical plant slot at x -56; the reactor's cells from a chest of their own."""
from lib import *
from make_s1 import slot
a = Lay("s12_limits")
for x in (-56, -48, -40): a.ins(x, -91, "N", **limit("logistic-science-pack", 600))
for x in (-52, -48, -44, -40): a.ins(x, -84, "S", **limit("automation-science-pack", 600))
a.pole((-46, -98)); a.write()
s = Lay("_slot_chem56"); slot(s, -56, recipe="chemical-plant", stock=6, bar=3, out=STORE, pipe=20); s.write()
b = Lay("s12b_eeu"); b.ins(-49, -128, "N", **limit("electric-engine-unit", 300)); b.add(PASS, -31, -115); b.write()
c = Lay("s12c_rf"); c.add(PASS, -55, -122, bar=48); c.add(PASS, -43, -122, bar=48); c.write()
