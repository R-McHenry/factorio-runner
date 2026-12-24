"""draw6.py: the plant's second half, the eastern iron and its steel."""
from draw5 import *
# ---- the reactor's north side: two more exchangers, four turbines; a hand that takes spent cells out
p2 = W.layer("plant2")
for x in (-14, -10):
    for y in (-17, -18, -19): p2.put("heat-pipe", x, y)
    p2.put("heat-exchanger", x, -20, "N"); p2.put("steam-turbine", x, -24, "N"); p2.put("pipe", x, -27)
for x in (-13, -12, -11): p2.put("heat-pipe", x, -19); p2.put("pipe", x, -27)
p2.put("pipe", -12, -20); p2.put("pipe", -15, -27); p2.put("pipe", -16, -27)
p2.put("steam-turbine", -19, -27, "E"); p2.put("steam-turbine", -24, -27, "E")
p2.put("inserter", -15, -15, "E"); p2.put("iron-chest", -16, -15)
bad = [c for c, v in W.occ.items() if v[4] == "plant2" and c in HARD]
if bad: print("plant2 on hard ground", bad)
_u = p2.uncovered
p2.uncovered = lambda: _u() + [k for k, v in p2.e.items() if v[0] == "steam-turbine" and not any(Layer._sup(q, w[0], *v[:4]) for q, w in W.poles.items())]
p2.cover(MP); p2.write()
# ---- the eastern iron
j1 = W.layer("port_j"); j1.put("roboport", 271, -31)
i3 = W.layer("ore3")
for k, x in enumerate((279, 286, 293, 300)):
    n, a, b, g, u = mine(i3, "iron-ore", "v", x, -68, -40, "S", least=3000); mine_poles(i3, "v", x, g, u); print("iron3 col", x, n, a, b)
    i3.path([(x, a), (x, -37)])
i3.cover(MP); i3.write()
fu = W.layer("coal3")
swap(fu, "splitter", 170, -14, "E")
fu.put("splitter", 172, -15, "E", filter={"name": "coal", "quality": "normal", "comparator": "="}, output_priority="left")
fu.put("transport-belt", 171, -15, "E"); fu.put("transport-belt", 173, -15, "E")
fu.path([(173, -16), (180, -16), (180, -22), (195, -22)]); fu.write()
f3 = routed("iron3", (196, -70, 306, -16))
j1.cover(MP); j1.write()
of3 = W.layer("iron3out")
of3.path([(195, -26), (169, -26), (169, 28)])
of3.path([(195, -18), (166, -18), (166, 36), (170, 36), (170, 35)])
of3.write()
