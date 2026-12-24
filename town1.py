"""Town, phase 1: what hangs on net1. The eastern iron mine, the smelter of 48 furnaces, coal, power along the line."""
from run import *
from parts import *
import net1
from railkit import station, fuel_stop
BIG = "big-electric-pole"
def rails(): S = Sheet2(); s, N = net1.draw(); S.merge(s); return S, N
R, N = rails()
def big(S, pts): 
    k = [S.put(BIG, *p) for p in pts]
    for a, b in zip(k, k[1:]): S.wire(a, b)
    return k
def stations():
    S = Sheet2(); e = {}
    e["drop_ore"] = station(S, N["drop_ore"][0], "iron-ore", "drop", keep=3)
    e["load_plate"] = station(S, N["load_plate"][0], "iron-plate", "load", belt_dir=0)
    e["load_ore"] = station(S, N["load_ore"][0], "iron-ore", "load", belt_dir=8); return S, e
def near(S, at, reach=9.0, among=None):
    """The key of the pole on S nearest to a position."""
    k = min((k for k in (among or S.e) if k[0].endswith("electric-pole") and (k[1], k[2]) != at), key=lambda k: (k[1] - at[0]) ** 2 + (k[2] - at[1]) ** 2)
    d = ((k[1] - at[0]) ** 2 + (k[2] - at[1]) ** 2) ** .5
    if d > reach: print("  no pole within reach of", at, "nearest", k, round(d, 1))
    return k
def tie(S, *names_at, reach=9.0):
    """Wires poles standing at the given positions one after another (nearest pole to each)."""
    ks = [min((k for k in S.e if k[0].endswith("electric-pole")), key=lambda k: (k[1] - x) ** 2 + (k[2] - y) ** 2) for x, y in names_at]
    for a, b in zip(ks, ks[1:]):
        d = ((a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** .5; lim = 30 if a[0] == b[0] == BIG else 9
        if d > lim: print("  too long", a, b, round(d, 1))
        S.wire(a, b)
def fuel(S):
    """The fuel stop beside the inner depot track, off the coal line on row 57."""
    p, (x, y) = fuel_stop(S, N["fuel"][0]); x, y = int(x - .5), int(y - .5)
    S.splitter(x - 2, 56, 4); S.belt((x - 1, 56), (x - 1, y)); S._one("transport-belt", x - 1, y, 4)
    q = S.chain(MP, [(126, 30), (126, 27), (132, 27)]); S.wire(p, q[0]); tie(S, (132.5, 27.5), (137, 23)); return p
def power(S):
    """Big poles in the gap between the lanes; medium ones carry on to each station. Joins the base at the stone line's pole 49,3."""
    S.tile(MP, 49, 3)
    line = [(57, 6)] + [(x, 23) for x in (81, 109, 137, 165, 193, 212)] + [(231, 10), (231, -18), (231, -46), (257, -54), (270, -53)]
    big(S, line); tie(S, (49.5, 3.5), (57, 6))
    S.put("roboport", 100, 12); S.put(BIG, 86, 6); tie(S, (57, 6), (86, 6)); S.chain(MP, [(93, 8), (97, 9)]); tie(S, (86, 6), (93.5, 8.5))
    tie(S, (193, 23), (191.5, 31.5)); tie(S, (193, 23), (192.5, 14.5))
    S.tile(MP, 235, -40); tie(S, (231, -46), (235.5, -39.5), (239.5, -39.5)); return S
def mine_e(S):
    ps = mine(S, 277, -50, 4); S.belt((304, -50), (250, -50), (250, -40), (241, -40)); S._one("transport-belt", 241, -40, 8); tie(S, (270, -53), (276.5, -50.5)); return S
def coal_e(S):
    ps = mine(S, 46, 51, 2); S.belt((46, 51), (62, 51), (62, 57), (204, 57)); S.tile(MP, 43, 56); tie(S, (43.5, 56.5), (45.5, 50.5)); return S
def smelter(S):
    S.belt((175, 34), (174, 34), (174, 40), (208, 40)); S._one("transport-belt", 208, 40, 8); S.tile("splitter", 207, 41, 8)
    S.tile("transport-belt", 207, 42, 12); S.tile("transport-belt", 206, 42, 8)
    S.belt((208, 42), (208, 52), (207, 52)); S._one("transport-belt", 206, 52, 8)
    S.belt((206, 43), (157, 43)); S.belt((206, 53), (157, 53))
    S.tile("splitter", 205, 57, 4); S.belt((206, 57), (206, 54)); S.tile("transport-belt", 206, 58, 4); S.belt((207, 58), (207, 54))
    S.tile("underground-belt", 207, 53, 0, type="input"); S.tile("underground-belt", 207, 50, 0, type="output"); S.belt((207, 49), (207, 45)); S._one("transport-belt", 207, 44, 12); S._one("transport-belt", 206, 44, 0)
    a = half_row(S, 204, 43, 24, False); b = half_row(S, 204, 53, 24, True); S.wire(a[0], b[0]); S.wire(a[-1], b[-1])
    S.tile(MP, 190, 37); tie(S, (191.5, 31.5), (190.5, 37.5), (188.5, 44.5))
    S.belt((204, 48), (154, 48), (154, 27)); S.tile("fast-underground-belt", 154, 26, 0, type="input"); S.tile("fast-underground-belt", 154, 19, 0, type="output")
    S.belt((154, 18), (154, 5), (194, 5), (194, 12), (192, 12)); return S
def block(ore, plate, dx=0):
    """The smelter block with its two stations, dx tiles east of the first one: Drop ore south of the line, Load plate north of it."""
    S = Sheet2()
    station(S, N["drop_ore"][0], ore, "drop", keep=3); station(S, N["load_plate"][0], plate, "load", belt_dir=0); smelter(S)
    if not dx: return S
    M = Sheet2(); mv = lambda k: (k[0], k[1] + dx, k[2], k[3])
    M.e = {mv(k): dict(v) for k, v in S.e.items()}; M.wires = [(mv(a), c, mv(b), d) for a, c, b, d in S.wires]; return M
def whole():
    S, e = stations(); s, _ = net1.draw(); S.merge(s); power(S); mine_e(S); coal_e(S); smelter(S); fuel(S); return S
if __name__ == "__main__":
    S = whole(); print("clash", clashes(S)); print(S.bill())
