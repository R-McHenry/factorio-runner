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
        for j in range((n + 1) // 2):                                          # a small pole between each two hands of a row
            for r in (s, 4 * s): L.put(SML, f(XH - 5 - 4 * j), c + r)
    return L, f, belt

# --- the bus ------------------------------------------------------------------------------------------------------
LANES = [-43 - 3 * i for i in range(10)]     # x of the ten lanes, all running S; three cells apart, so that a line under the ground crosses two at a time
LANE = {"iron": -43, "iron2": -46, "circuit": -49, "steel": -52, "stone": -55, "brick": -58, "coal": -61, "plastic": -64, "copper2": -67, "copper": -70}
def step_w(x, far=7):                      # the next pole W: in the bus only where no lane and no lane's splitter goes
    x -= far
    while x in LANES or x - 1 in LANES: x += 1
    return x
def _hop(L, x, y, d, past):
    """from x on along row y (d = +1 E, -1 W) under the lanes, until past `past`; the first cell is a belt. Gives the next free x."""
    s = "E" if d > 0 else "W"
    L.put("transport-belt", x, y, s); x += d
    while (x <= past if d > 0 else x >= past):
        if x in LANES:                                       # may only be met right after an entrance
            raise Clash(f"{L.name}: lane at {x} in row {y}")
        n = x + d                                             # the lane beside
        L.ug((x, y), (x + 5 * d, y) if (x + 5 * d - past) * d <= 0 or n + 3 * d in LANES else (x + 2 * d, y))
        x = x + 6 * d if (x + 5 * d - past) * d <= 0 or n + 3 * d in LANES else x + 3 * d
    return x
def tap_e(L, lane, y):
    """half of a lane goes E: a splitter in row y, the branch in row y+1. Gives the first free x east of the bus, row y+1"""
    x = LANE[lane]; L.put("splitter", x, y, "S")
    return _hop(L, x + 1, y + 1, 1, -43) if x != -43 else (L.put("transport-belt", -42, y + 1, "E"), -41)[1]
def tap_w(L, lane, y):
    x = LANE[lane]; L.put("splitter", x - 1, y, "S")
    return _hop(L, x - 1, y + 1, -1, -70) if x != -70 else (L.put("transport-belt", -71, y + 1, "W"), -72)[1]
def join_from_e(L, lane, y, x):
    """a belt that runs W in row y from x (east of the bus) onto the head of a lane, which starts there"""
    X = LANE[lane]
    while x > -42: L.put("transport-belt", x, y, "W"); x -= 1
    _in(L, x, y, -1, X)
def join_from_w(L, lane, y, x):
    X = LANE[lane]
    while x < -71: L.put("transport-belt", x, y, "E"); x += 1
    _in(L, x, y, 1, X)
def _in(L, x, y, d, X):
    s = "E" if d > 0 else "W"
    while (X - x) * d > 1:                                    # x stands beside a lane that is to be crossed
        n = 5 if (X - x - 5 * d) * d >= 1 and x + 4 * d in LANES and x + 4 * d != X else 2
        L.ug((x, y), (x + n * d, y)); x += (n + 1) * d
    while x != X: L.put("transport-belt", x, y, s); x += d
    L.put("transport-belt", X, y, "S")

class Mirror:
    """draws on L with x mirrored: u runs W from X0, v is y - Y0; directions E and W change places"""
    def __init__(self, L, X0, Y0, flip=True): self.L, self.X, self.Y, self.f = L, X0, Y0, flip
    def d(self, d): return {"E": "W", "W": "E"}.get(d, d) if self.f else d
    def x(self, u, w=1): return self.X - u - (w - 1) if self.f else self.X + u
    def put(self, name, u, v, d="N", **k): return self.L.put(name, self.x(u, size(name, d)[0]), self.Y + v, self.d(d), **k)
    def ins(self, u, v, frm, kind="inserter", **k): return self.L.put(kind, self.x(u), self.Y + v, self.d(frm), **k)
    def belt(self, *p, last=None, **k): self.L.belt(*[(self.x(u), self.Y + v) for u, v in p], last=self.d(last) if last else None, **k)
    def ug(self, a, b): self.L.ug((self.x(a[0]), self.Y + a[1]), (self.x(b[0]), self.Y + b[1]))
    def ask(self, u, v, items): return self.L.ask(self.x(u), self.Y + v, items)
