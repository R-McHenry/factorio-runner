"""s10: a second pair of blue science makers on the ring's north row, where the first recycler and combinator slots were; network chests."""
from lib import *
from make_s1 import slot
S, E = "chemical-science-pack", "engine-unit"
a = Lay("s10_blue")
for x, r in ((-48, E), (-44, S)): 
    a.add(A2, x, -99, recipe=r); a.ins(x, -97, "S"); a.ins(x + 1, -101, "N")
a.add(REQ, -47, -102, **reqs(pipe=20)); a.add(REQ, -43, -102, **reqs(sulfur=20)); a.ins(-46, -99, "W"); a.ins(-45, -101, "S"); a.add(PASS, -45, -102, bar=4)
a.ins(-49, -101, "S", **limit(E, 60)); a.add(PASS, -49, -102, bar=4)
a.ins(-30, -116, "E"); a.add("iron-chest", -31, -116)      # the spent cells: a reactor with fifty of them in it stops
a.write()
for nm, x, r, n, rq in (("chests", -52, "passive-provider-chest", 30, dict(steel_chest=10)), ("steel", -56, "steel-chest", 30, {}), ("store", -52, "storage-chest", 20, dict(steel_chest=10))):
    s = Lay("_slot_" + nm); slot(s, x, recipe=r, stock=n, bar=9, out=STORE, **rq); s.write()
