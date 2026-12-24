"""s7: blue science on the ring's south row; the sulfur comes by robots to one request chest between the two."""
from lib import *
a = Lay("s7_blue"); S = "chemical-science-pack"
for x, r in ((-56, "pipe"), (-52, "engine-unit"), (-48, S), (-42, S), (-38, "engine-unit"), (-34, "pipe")): a.add(A1, x, -76, recipe=r); a.ins(x, -78, "N")
for x, d in ((-54, "W"), (-50, "W"), (-46, "E"), (-44, "W"), (-40, "E"), (-36, "E")): a.ins(x, -77, d)
a.add(REQ, -45, -77, **reqs(sulfur=20))
for x in (-48, -42): a.ins(x, -74, "N"); a.add(PASS, x, -73, bar=4)
a.pole((-54, -74), (-46, -73), (-38, -74), (-46, -78), (-43, -74), (-36, -78)); a.write()
