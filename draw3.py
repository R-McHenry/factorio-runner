"""draw3.py: red and green science, the labs, the arrays' second halves."""
from draw2 import *
r1 = W.layer("rg"); RX, RY = 108, 52; R = Mall(r1, RX, RY)
T = {n: tap(r1, n, x) for n, x in ((FE1, 95), (GC, 97), (CU1, 99))}
r1.path([T[FE1], (97, 28), (97, 50), (102, 50), (102, 51)])
r1.path([T[GC], (99, 32), (99, 57), (102, 57)])
r1.path([T[CU1], (100, 59), (105, 59), (105, 57), (104, 57)])
for y in (43, 47):
    r1.put("inserter", 96, y, "E"); r1.put("inserter", 96, y + 1, "E"); r1.put(AM, 94, y, recipe="iron-gear-wheel"); r1.put("inserter", 92, y, "E"); r1.put("inserter", 92, y + 1, "E")
r1.path([(91, 42), (91, 55), (102, 55), (102, 53)])
NRG = 13; XE = RX + 4 * NRG - 2
r1.path([(101, 52), (XE, 52)]); r1.path([(103, 58), (103, 53), (XE, 53)])
for k in range(NRG):
    if k % 4 == 0: R.cell("t", k, "transport-belt", out=False)
    elif k % 4 == 2: R.cell("t", k, "inserter", far=True, out=False)
    else: R.cell("t", k, "logistic-science-pack", near=False, chest=None)
    if k + 1 < NRG: R.hand("t", k, to_right=k % 2 == 0)
for k in range(8): R.cell("b", k, "automation-science-pack", far=True, chest=None)
# packs go east: green along the top at y 46, red along the bottom at y 60, round the end and back west to the labs

def gone(*boxes):
    """cells the plan has cleared: the board forgets what stood there (poles stay)"""
    for x0, y0, x1, y1 in boxes:
        for c in [c for c, v in W.occ.items() if x0 <= c[0] <= x1 and y0 <= c[1] <= y1 and v[0] not in POLE]:
            v = W.occ.get(c)
            if not v: continue
            for q in foot(v[0], *v[1:4]) if v[0] != "bench" else [c]: W.occ.pop(q, None)
gone((38, 1, 50, 8), (20, -17, 32, -5), (26, -4, 26, 1), (27, 2, 32, 2), (26, 3, 26, 8), (45, 40, 49, 45), (-12, 65, -3, 79), (-5, 9, -5, 19), (-10, 14, -6, 14))
SP_ = "small-electric-pole"
R.poles(NRG, SP_)
r1.path([(RX + 3, 46), (162, 46), (162, 61), (161, 61)])
r1.path([(RX - 1, 59), (158, 59), (158, 61), (159, 61)])
r1.path([(160, 60), (160, 62)]); r1.put("splitter", 159, 63, "S")
lb = W.layer("labs"); NL = 14; LX = 115
lb.path([(159, 64), (159, 66), (LX - 2, 66)]); lb.path([(160, 64), (160, 80), (LX - 2, 80)])
for k in range(NL):
    x = LX + 3 * k
    for cy, near, far, inner in ((70, (x, 68, "N"), (x + 1, 68, "N"), (x, 72, "S")), (76, (x, 78, "S"), (x + 1, 78, "S"), (x, 74, "N"))):
        lb.put("lab", x, cy); lb.put("long-handed-inserter", *far)
    if k % 2 == 0:
        for y in (68, 72, 78): lb.put(SP_, x + 2, y)
for y in (28, 36, 41): r1.put("medium-electric-pole", 94, y)
r1.cover(SP_); r1.write()
port3 = W.layer("port3"); port3.put("roboport", 107, 63); port3.cover(SP_); port3.write()
lb.cover(SP_); lb.write()

# ---- the arrays' southern halves
fe2 = W.layer("iron2"); array(fe2, X0, YI, N, "s")
n, a, b, g, u = mine(fe2, "iron-ore", "v", -13, 66, 90, "N"); mine_poles(fe2, "v", -13, g, u); print("iron col -13", n)
fe2.path([(-13, a), (-13, 58), (-25, 58), (-25, 55)]); fe2.cover(SP_); fe2.write()
cu2 = W.layer("copper2"); array(cu2, X0, YC, N, "s")
n, a, b, g, u = mine(cu2, "copper-ore", "h", 32, -58, -36, "E"); mine_poles(cu2, "h", 32, g, u); print("copper row 32", n, a, b)
cu2.path([(a, 32), (-25, 32), (-25, 33)]); cu2.cover(SP_); cu2.write()
