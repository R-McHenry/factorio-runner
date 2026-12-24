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
            v = W.occ[c]
            for q in foot(v[0], *v[1:4]) if v[0] != "bench" else [c]: W.occ.pop(q, None)
gone((38, 1, 50, 8), (20, -17, 32, -5), (26, -4, 26, 1), (27, 2, 32, 2), (26, 3, 26, 8), (45, 40, 49, 45), (-12, 65, -3, 79), (-5, 9, -5, 19), (-10, 14, -6, 14))
