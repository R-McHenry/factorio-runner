"""draw5.py: the bus east, roboports down the east side, stone and coal, the water line, the southern oil, purple and yellow packs."""
from draw4 import *
def pipes(l, pts, reach=10):
    """a pipeline along the corners pts: pipes at the corners, pipe-to-ground pairs between them"""
    ends = []
    for i, p in enumerate(pts): l.put("pipe", *p)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0); n = abs(x1 - x0) + abs(y1 - y0); d = {v: k for k, v in D.items()}[(dx, dy)]
        at = lambda k: (x0 + dx * k, y0 + dy * k)
        k = 1
        while k < n:
            if n - k < 2:
                l.put("pipe", *at(k)); k += 1; continue
            j = min(k + reach, n - 1)
            while j > k + 1 and not (W.free(at(j)) and (j == n - 1 or W.free(at(j + 1)))): j -= 1
            if not W.free(at(k)) or j <= k + 1 and not W.free(at(j)): raise SystemExit(f"{l.name}: pipes stuck at {at(k)}: {W.occ.get(at(k))}")
            l.put("pipe-to-ground", *at(k), OPP[d]); l.put("pipe-to-ground", *at(j), d); k = j + 1
# ---- water for the south: a second pump on the lake
wl = W.layer("water2"); wl.put("offshore-pump", -14, -46, "N")
pipes(wl, [(-14, -45), (-14, -41), (60, -41), (60, -30), (168, -30), (168, 111), (168, 145)])
pipes(wl, [(169, 111), (206, 111)]); wl.path if 0 else None
for x in (169, 170, 171): wl.put("pipe", x, 145)
wl.write()
# ---- roboports for the mall
rl = W.layer("rport_in")
t = tap(rl, FE1, 109); rl.path([t, (110, 24)])
t = tap(rl, ST, 113); rl.path([t, (114, 36), (115, 36), (115, 24)])
t = tap(rl, PL, 121); rl.path([t, (122, 24)])
rl.write()
rp = routed("rport", (107, 16, 129, 23), bar=2)
# ---- roboports down the east side, each within reach of the last
PORTS = {"a": (150, 20), "b": (200, 12), "c": (248, 12), "f": (166, 60), "g": (166, 106), "h": (166, 156), "i": (166, 204), "d": (267, 58), "e": (267, 106)}
for k in "abcfghide":
    q = W.layer("port_" + k); q.put("roboport", *PORTS[k])
def port(k): q = W.layers["port_" + k]; q.cover(MP); q.write()
port("a")
for c in ((157, 16), (165, 14), (173, 13), (181, 12), (189, 11), (196, 12)): W.layers["port_b"].put(MP, *c)
for k in "bfghi": port(k)
# ---- the bus east
b3 = W.layer("bus3")
for y in (CU1, FE1, GC, ST, PL): b3.path([(131, y), (171, y)])
b3.write()
# ---- chests for the mall
ch = W.layer("chest_in")
t = tap(ch, GC, 132); ch.path([t, (133, 17)])
t = tap(ch, ST, 135); ch.path([t, (136, 36), (137, 36), (137, 17)])
t = tap(ch, PL, 140); ch.path([t, (141, 17)])
ch.write()
ck = routed("chests", (131, -9, 170, 16), bar=2, chest="storage-chest", filters={(144, 4): "passive-provider-chest", (151, 4): "storage-chest", (158, 4): "requester-chest"})
# ---- stone and coal, a lane each, along row -14 and down to the purple block
tr = W.layer("trunk")
swap(tr, "splitter", 35, -2, "N")                      # off the oil's coal; one lane of it is enough
tr.put("underground-belt", 35, -3, "E", ug="in"); tr.put("underground-belt", 39, -3, "E", ug="out")
tr.path([(40, -3), (80, -3), (80, -13)])
n, a, b, g, u = mine(tr, "stone", "h", -16, 58, 77, "E"); mine_poles(tr, "h", -16, g, u); print("stone row -16", n, a, b)
tr.path([(a, -16), (80, -16), (80, -15)])
tr.path([(79, -14), (180, -14), (180, 15)])
tr.cover(MP); tr.write()
# ---- purple and yellow, and the oil that feeds them (routed)
W.soft -= {c for c in W.soft if c[0] >= 172}
hi = routed("hi", (172, 16, 262, 110))
o2 = routed("oil2", (172, 112, 262, 160))
f2 = routed("field2", (160, 162, 215, 250))
port("c")
dp = W.layer("dpoles")                                  # port d's power comes from port c, not from the block it is to construct
for c in ((258, 17), (264, 22), (264, 30), (264, 38), (264, 46), (264, 53)): dp.put(MP, *c)
dp.write()
port("d")
ep = W.layer("epoles")
for c in ((264, 61), (264, 69), (264, 77), (264, 86), (264, 95), (264, 103)): ep.put(MP, *c)
ep.write(); port("e")
jo = W.layer("joints")
for c in ((200, 111), (212, 111), (195, 161)): jo.put("pipe", *c)
jo.path([(171, 72), (170, 72)], last="S"); jo.path([(171, 74), (170, 74)], last="N")
jo.path([(171, 73), (113, 73)])
for k in range(NL): jo.put("inserter", LX + 3 * k, 72, "S"); jo.put("inserter", LX + 3 * k, 74, "N")
jo.cover(MP); jo.write()
# ---- higher limits in the mall for what this takes
lm = Layer(W, "limits")
for row, k, item, n in (("t", 0, "splitter", 60), ("t", 1, "transport-belt", 1600), ("t", 2, "underground-belt", 200), ("t", 4, "pipe-to-ground", 150), ("b", 0, "long-handed-inserter", 120), ("b", 1, "inserter", 200),
                        ("b", 2, "fast-inserter", 150), ("b", 4, "assembling-machine-2", 80), ("b", 6, "medium-electric-pole", 150), ("t", 5, "firearm-magazine", 1500), ("t", 6, "gun-turret", 100), ("b", 7, "electric-mining-drill", 90)):
    e, s = (MY, -1) if row == "t" else (MY + 1, 1)
    lm.put("inserter", MX + 4 * k, e + 5 * s, "S" if row == "t" else "N", force=True, **below(item, n))
lm.write()
