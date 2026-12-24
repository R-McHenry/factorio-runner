"""The site: where everything of one-patch stands, and the pieces that come more than once."""
from lib import *
# --- the site plan (cells) ---------------------------------------------------------------------------------------
# roboports (origin cell): kit 8,8 ; 8,-42 ; -38,-42 ; -38,8 ; ...
XH, XO, XC = -8, -5, -2            # iron smelters: head of the mixed belts, ore trunk (runs N), coal trunk (runs S)
CI = [-50, -63, -76, -89]          # their middle rows, first built first
LINE_Y = -24                       # iron comes in along this row from x 394
FE = [-43, -46]                    # bus lanes (belts running S)
MED = "medium-electric-pole"; SML = "small-electric-pole"

def smelter(name, c, mirror=None, n=12, coal_from="N"):
    """24 furnaces on one belt of ore and fuel, one a lane, running W from its head XH; plates leave W on the middle row at x -37.
    `mirror`: x -> mirror - x (the copper side)."""
    L = Lay(name); f = (lambda x, w=1: x) if mirror is None else (lambda x, w=1: mirror - x - (w - 1))
    W, E = ("W", "E") if mirror is None else ("E", "W")
    def belt(*p, **k): L.belt(*[(f(x), y) for x, y in p], **k)
    belt((XH, c), (XH - 26, c))
    belt((XO - 1, c + 2), (XH, c + 2), (XH, c + 1))                        # ore, from the splitter on the ore trunk
    belt((XH + 5, c - 2), last=W); L.ug((f(XH + 4), c - 2), (f(XH + 2), c - 2)); belt((XH + 1, c - 2), (XH, c - 2), (XH, c - 1))
    for i in range(n):
        x = XH - 4 - 2 * i                                                   # furnace columns x, x+1
        for s in (-1, 1):
            L.put("stone-furnace", f(x, 2), c - 3 if s < 0 else c + 2)
            L.ins(f(x), c + s, "S" if s < 0 else "N"); L.ins(f(x), c + 4 * s, "S" if s < 0 else "N")
    for s in (-1, 1):
        belt((XH - 3, c + 5 * s), (-36, c + 5 * s), (-36, c + s))
        for i in range(0, 2 * n, 5):
            for r in (s, 4 * s): L.put(SML, f(XH - 3 - i if i % 2 == 0 else XH - 3 - i), c + r) if (f(XH - 3 - i), c + r) not in L.at else L.put(SML, f(XH - 4 - i), c + r) if (f(XH - 4 - i), c + r) not in L.at else None
    return L, f, belt
