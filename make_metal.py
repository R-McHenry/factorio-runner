"""The first smelters and the bus: M0 on iron, C0 on copper (its mirror west of the bus), the copper line, and coal for the copper side."""
from base import *
from make_boot import mine_w
MX = -113                                   # the copper side is the iron side mirrored: x -> MX - x
CU = [-70, -67]                             # copper's bus lanes
LANES = [-43 - 3 * i for i in range(10)]
def step_w(x, far=7):                      # the next pole W: in the bus only where no lane and no lane's splitter goes
    x -= far
    while x in LANES or x - 1 in LANES: x += 1
    return x
if __name__ == "__main__":
    c = CI[0]
    M, f, belt = smelter("smelt_i0", c)
    M.belt((-36, c), (-42, c)); M.belt((FE[0], c), (FE[0], -11), (-36, -11), (-36, -10))      # the first bus lane, and its end at the mall
    M.wire_poles(poles_of("taps")).save()
    T = Lay("feed_i0"); T.put("splitter", XO - 1, c + 3, "N"); T.put("splitter", XC - 1, c - 3, "S"); T.save()
    M, f, belt = smelter("smelt_c0", c, mirror=MX)
    belt((-36, c), (-42, c)); M.belt((CU[0], c), (CU[0], -30))
    # copper line, and the pole line that crosses the bus to it
    L = Lay("line_copper"); y = LINE_Y; x = -396; n = 4
    for i in range(n):
        if i % 2 == 0: L.put(SML, x, y - 1); x -= 1
        L.put("electric-mining-drill", x - 2, y - 3, "S"); L.put("electric-mining-drill", x - 2, y + 1, "N"); x -= 3
    L.put(SML, x, y - 1)
    L.belt((x + 1, y), (MX - XO, y), (MX - XO, c + 4))
    L.put(SML, -36, -2); L.put(SML, -36, -8) if False else None
    for q in (-14, -20): L.put(SML, -38, q)
    L.put(SML, -38, -5 - 2)
    L.put(SML, -38, y - 1)
    x = -44
    while x > -389: L.put(SML, x, y - 1); x = step_w(x)
    L.put(SML, -390, y - 1)
    L.put(SML, -104, -32); L.put(SML, -102, -39)
    L.wire_poles([(MED, -36, 5)]).save()
    M.wire_poles([p for p in poles_of("line_copper") if p[2] == -39]).save()
    late = lambda n, x, y: n in ('stone-furnace', 'inserter') and x > -96
    M.part('smelt_c0a', lambda *e: not late(*e)).save(); M.part('smelt_c0b', late).save()
    P = Lay('port4'); P.put('roboport', -90, -44); P.save(); print(M.at.keys() & P.at.keys())
    T = Lay("feed_c0"); T.put("splitter", MX - XO, c + 3, "N")
    T.put("splitter", XC - 1, -101, "S"); T.belt((XC - 1, -100), (MX - XC, -100), (MX - XC, c - 4)); T.put("splitter", MX - XC, c - 3, "S"); T.save()
    a = {n: cells_of(n, gone=("small-electric-pole",)) for n in ("line_iron", "line_north", "taps", "taps_coal", "port2", "port3", "mall_w", "smelt_i0", "smelt_c0", "line_copper", "feed_i0", "feed_c0")}
    for n in a:
        for m in a:
            if n < m and a[n] & a[m]: print("both", n, m, sorted(a[n] & a[m])[:6])
