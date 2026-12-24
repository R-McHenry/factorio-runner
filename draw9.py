"""draw9.py: a second row of green circuits on the eastern iron, a second block of red circuits on the southern plastic."""
from draw8 import *
g2 = W.layer("gc2"); GX, GY, GN = 192, -13, 8
gcrow(g2, GX, GY, GN, m="assembling-machine-2", fast="fast-inserter")
def tapw(l, x, y, belt="transport-belt"):
    """a splitter put over a west-running belt at x; its spare output leaves at x-1 on the row south of it"""
    del W.occ[(x, y)]; l.put("splitter", x, y, "W"); return x - 1, y + 1
t = tapw(g2, 189, -26); g2.path([t, (188, -2), (190, -2)])
t = tap(g2, CU1, 160); g2.path([t, (161, 8), (182, 8)])
g2.put("splitter", 183, 8, "E"); g2.path([(184, 8), (185, 8)]); g2.path([(184, 7), (184, -13), (190, -13)])
g2.path([(GX + 3 * GN, -3), (217, -3), (217, -1)])
g2.cover(MP); g2.write()
r2 = routed("rc2", (186, 0, 245, 24))
o = W.layer("rc2out")
swap(o, "splitter", 198, 86, "N"); o.path([(197, 85), (197, 84), (169, 84), (169, 44), (171, 44), (171, 20), (185, 20)])
o.path([(185, 16), (164, 16), (164, 36)]); o.path([(185, 12), (167, 12), (167, 32)])
o.write()
