"""draw2.py: green circuits, steel, the mall, on the bus's first stretch."""
from draw1 import *
BUS = 86     # nothing: the lanes are drawn stretch by stretch between the taps
def lane(l, row, x0, x1, taps=(), **k):
    """a bus lane from x0 to x1 with splitters at the columns `taps`; gives {column: (x, y) the tap's first cell}"""
    out = {}; x = x0
    for t in sorted(taps):
        if t > x: l.path([(x, row), (t - 1, row)] if t - 1 > x else [(x, row)], last="E")
        out[t] = tap(l, row, t, **k); x = t + 1
    if x <= x1: l.path([(x, row), (x1, row)] if x1 > x else [(x, row)], last="E")
    return out
FE1T, CU1T = {}, {}
# ---- the bus's first stretch, x 37 to 130
bus = W.layer("bus2")
fe = lane(bus, FE1, 37, 130, taps=(58, 60, 88)); cu = lane(bus, CU1, 37, 130, taps=(56,))
gc = lane(bus, GC, 83, 130, taps=(89,)); stl = lane(bus, ST, 82, 130, taps=(91,))
bus.write()
# ---- green circuits: a row of pairs, cable over circuits; 12 rows high from y0
def gcrow(l, x0, y0, n, m="assembling-machine-1", fast="inserter"):
    for k in range(n):
        x = x0 + 3 * k + 1
        l.put(fast, x, y0 + 1, "N"); l.put(m, x, y0 + 3, recipe="copper-cable")
        l.put(fast, x - 1, y0 + 5, "N"); l.put(fast, x, y0 + 5, "N")
        l.put(m, x, y0 + 7, recipe="electronic-circuit"); l.put(fast, x - 1, y0 + 9, "N"); l.put("long-handed-inserter", x, y0 + 9, "S")
        if k % 2 == 0: l.put("medium-electric-pole", x + 1, y0 + 5); l.put("medium-electric-pole", x + 1, y0 + 9); l.put("medium-electric-pole", x + 1, y0 + 1)
    w = 3 * n
    l.path([(x0 - 1, y0), (x0 + w - 1, y0)]); l.path([(x0, y0 + 10), (x0 + w - 1, y0 + 10)]); l.path([(x0 - 1, y0 + 11), (x0 + w - 1, y0 + 11)])
g1 = W.layer("gc1"); NG = 6
gcrow(g1, 62, 10, NG)
g1.path([fe[58], (59, 21), (60, 21)]); g1.path([cu[56], (57, 10), (60, 10)])
g1.path([(62 + 3 * NG, 20), (83, 20), (83, 32)])
g1.cover(); g1.write()

# ---- steel: the array again, plates on one lane and coal on the other
s1 = W.layer("steel1"); NS = 8
array(s1, 64, 42, NS, "n")
s1.path([(62, 42)], last="E")                     # a rear belt, so what comes from the sides keeps to its lane
s1.path(south(fe[60], 40) + [(63, 40), (63, 41)])
n, a, b, g, u = mine(s1, "coal", "h", 57, 36, 60, "E"); mine_poles(s1, "h", 57, g, u); print("coal row 57", n, a, b)
s1.path([(a, 57), (61, 57), (61, 44), (63, 44), (63, 43)])
s1.path([(81, 47), (81, 34)], last="E")
s1.cover(); s1.write()

port2 = W.layer("port2"); port2.put("roboport", 104, 20)
for c in ((78, 22), (86, 22), (94, 22), (101, 21)): port2.put("medium-electric-pole", *c)
port2.cover() 
port2.write(); 
# ---- the mall: two belts, b1 iron | gears at y, b2 circuits | steel at y+1, machines either side at pitch 4
AM = "assembling-machine-1"
class Mall:
    """top machines have b1 near and b2 far; bottom ones the other way round"""
    def __init__(self, l, x, y): self.l, self.x, self.y = l, x, y
    def cell(self, row, k, recipe, limit=None, near=True, far=False, chest="storage-chest", ask=None, m=AM, out=True, slot=1):
        l, x = self.l, self.x + 4 * k; t = row == "t"; s = -1 if t else 1; e = self.y if t else self.y + 1     # e: the near belt's row
        din, dout = ("S", "S") if t else ("N", "N")
        l.put(m, x, e + 3 * s, recipe=recipe)
        if near: l.put("inserter", x - 1, e + s, din)
        if far: l.put("long-handed-inserter", x, e + s, din)
        if out:
            l.put("inserter", x + slot - 1, e + 5 * s, dout, **(below(recipe, limit) if limit else {}))
            c = (x + slot - 1, e + 6 * s)
            if chest and c not in W.occ: l.put(chest, *c)
        if ask:
            l.put("inserter", x + 1, e + 5 * s, OPP[dout]); c = (x + 1, e + 6 * s)
            if c not in W.occ: l.put("requester-chest", *c, **want(**ask))
    def hand(self, row, k, to_right=True, kind="inserter"):
        """a hand between machine k and k+1, passing k's product on (or back)"""
        e = self.y if row == "t" else self.y + 1; s = -1 if row == "t" else 1
        self.l.put(kind, self.x + 4 * k + 2, e + 3 * s, "W" if to_right else "E")
    def poles(self, n, kind="medium-electric-pole"):
        small = kind == "small-electric-pole"      # a small one reaches less: one in every gap, on all four rows
        for k in range(n):
            for e, s in ((self.y, -1), (self.y + 1, 1)):
                for d in ((1, 5) if s < 0 or small else (5,)):
                    if (self.x + 4 * k + 2, e + d * s) not in W.occ and (small or k % 2 == 0): self.l.put(kind, self.x + 4 * k + 2, e + d * s)
m1 = W.layer("mall1"); MX, MY = 94, 8; M = Mall(m1, MX, MY)
# the head: iron up column 89, three gear machines on it, gears round the top; circuits and steel up 90 and 92
m1.path([fe[88], (89, 9)]); m1.path([gc[89], (90, 11)], last="E"); 
for y in (17, 13, 9):
    m1.put("inserter", 88, y, "E"); m1.put("inserter", 88, y + 1, "E"); m1.put(AM, 86, y, recipe="iron-gear-wheel"); m1.put("inserter", 84, y, "E")
m1.path([(83, 18), (83, 6), (89, 6), (89, 7)])
m1.path([(88, 8), (MX + 4 * 8 - 2, 8)]); m1.path([(91, 12), (91, 9), (MX + 4 * 8 - 2, 9)])
M.cell("t", 0, "splitter", 30, far=True, chest="passive-provider-chest"); M.hand("t", 0, to_right=False)
M.cell("t", 1, "transport-belt", 400); M.hand("t", 1)
M.cell("t", 2, "underground-belt", 60)
M.cell("t", 3, "pipe", 200); M.hand("t", 3)
M.cell("t", 4, "pipe-to-ground", 50, chest="passive-provider-chest")
M.cell("t", 5, "firearm-magazine", 200, chest="passive-provider-chest")
M.cell("t", 6, "gun-turret", 40, ask=dict(copper_plate=20), chest="passive-provider-chest")
M.cell("t", 7, "lab", 12, far=True, ask=dict(transport_belt=8), chest="passive-provider-chest")
M.cell("b", 0, "long-handed-inserter", 50, near=False, far=True); M.hand("b", 0, to_right=False)
M.cell("b", 1, "inserter", 150, far=True); M.hand("b", 1)
M.cell("b", 2, "fast-inserter", 100, far=True, chest="passive-provider-chest")
M.cell("b", 3, "assembling-machine-1", 30, far=True); M.hand("b", 3)
M.cell("b", 4, "assembling-machine-2", 40, far=True, chest="passive-provider-chest")
M.cell("b", 5, "iron-stick", 0, near=False, far=True, out=False); M.hand("b", 5)
M.cell("b", 6, "medium-electric-pole", 60, ask=dict(copper_cable=20), chest="passive-provider-chest")
M.cell("b", 7, "electric-mining-drill", 40, far=True)
m1.put("inserter", 61, 13, "E", **below("copper-cable", 150)); m1.put("passive-provider-chest", 60, 13)      # cable for the poles, off the first cable machine
M.poles(8, "small-electric-pole")
m1.cover("small-electric-pole")
ms = W.layer("mall1s"); ms.path([stl[91], (92, 11)], last="W"); ms.write()
m1.write()
