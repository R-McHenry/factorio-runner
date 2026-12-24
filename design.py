"""The whole base, drawn in one World. `python design.py` writes out/STAGE.fkp for every stage and prints the bill of each."""
from lib import *
w = World()
ORE = {}
for ln in open(os.path.join(HERE, "ground.txt")):
    k, *v = ln.split()
    if k == "water": w.blocked |= {tuple(map(int, c.split(","))) for c in v}
    elif k == "cliff": w.blocked |= {(int(c.split(",")[0]) + a, int(c.split(",")[1]) + b) for c in v for a in (0, 1) for b in (0, 1)}
    elif k == "kit":
        for c in v:
            n, *b = c.split(","); x0, y0, x1, y1 = map(int, b); w.begin("kit")
            if n == "spidertron": continue
            if n in SUPPLY: w.add(n, x0, y0)
            else: w.blocked |= {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)}
    elif k != "nature": ORE[k] = {tuple(map(int, c.split(",")[:2])): int(c.split(",")[2]) for c in v}
MP, SP = "medium-electric-pole", "small-electric-pole"
AM1, AM2 = "assembling-machine-1", "assembling-machine-2"
LONG, FAST = "long-handed-inserter", "fast-inserter"

def drills(ore, belt, along, units, vertical=True, start=0, pole=MP, least=8, count=None):
    """Drills in pairs either side of a mine belt at x=belt (vertical) or y=belt: two pairs, then a row with a pole. along: first cell; units: how many units."""
    n = 0; cells = ORE[ore]
    for u in range(units):
        for k in (0, 3):
            for side in (-1, 1):
                c = along + 7 * u + k + 1
                cx, cy = (belt + 2 * side, c) if vertical else (c, belt + 2 * side)
                have = sum((cx + i, cy + j) in cells for i in range(-2, 3) for j in range(-2, 3))
                if have < least: continue
                w.mid("electric-mining-drill", cx, cy, (E if side < 0 else W) if vertical else (S if side < 0 else N)); n += 1
        p = along + 7 * u + 6; w.add(pole, *((belt - 1, p) if vertical else (p, belt - 1)))
    return n

def smelter(flow, X, Y, mods, first=0, kind="stone-furnace", pole=MP):
    """Furnaces either side of two belts: b1 (ore | coal) at v=0 and b2 (plates) at v=1; u runs along the flow. Seven cells a module of six furnaces."""
    R, L = (flow + 1) % 4, (flow + 3) % 4
    def at(u, v, lu=1, lv=1): return (X + v, Y - u - lu + 1) if flow == N else (X + u, Y + v)
    for k in range(first, first + mods):
        for f in (0, 2, 4):
            u = 7 * k + f
            w.add(kind, *at(u, -3, 2, 2)); w.add(kind, *at(u, 3, 2, 2))
            w.hand(*at(u, -1), R); w.hand(*at(u + 1, -1), L, LONG)
            w.hand(*at(u, 2), L, LONG); w.hand(*at(u + 1, 2), R)
        w.add(pole, *at(7 * k + 6, -1))

def iron(xm, xb, top, units, trunk=61):
    """Mine belt at xm flowing north, under the coal trunk, squeezed on one lane, coal on the other, then the smelter at xb (28 furnaces' length)."""
    n = drills("iron-ore", xm, top, units)
    w.run([(xm, top + 7 * units - 2), (xm, trunk + 2)]); w.tunnel(xm, trunk + 1, N, 2)
    w.add("transport-belt", xm - 1, trunk - 2, E); w.run([(xm, trunk - 2), (xb, trunk - 2), (xb, trunk - 3 - 26)])
    w.hand(xm + 1, trunk - 1, S)
    w.add(MP, xm + 2, trunk - 1)
    w.add(MP, xb + 2, trunk - 2)
    smelter(N, xb, trunk - 3, 4)
    return n

# ---------------------------------------------------------------- the kit's reactor: two exchangers and four turbines on each side of it
RX, RY = -12, -14
def half(sg):
    d = S if sg > 0 else N
    for x, y in ((-2, 3), (-2, 4), (-2, 5), (-1, 5), (0, 5), (1, 5), (2, 3), (2, 4), (2, 5)): w.add("heat-pipe", RX + sg * x, RY + sg * y)
    w.add("pipe", RX, RY + sg * 6)
    for x in (-2, 2):
        w.anc("heat-exchanger", RX + sg * x, RY + sg * 6, d); w.anc("steam-turbine", RX + sg * x, RY + sg * 10, d); w.anc("steam-turbine", RX + sg * x, RY + sg * 15, d)
w.begin("power1"); w.anc("nuclear-reactor", RX, RY); half(1); w.add("offshore-pump", -14, -46, N)
w.pipe([(-14, -45), (-6, -45), (-6, -8), (-8, -8)])
w.begin("power2"); half(-1); w.pipe([(-7, -20), (-8, -20)])
# ---------------------------------------------------------------- coal
w.begin("coal1"); drills("coal", 58, 34, 1, vertical=False)
w.begin("trunk1"); w.run([(39, 58), (33, 58), (33, 61), (-12, 61)])
# ---------------------------------------------------------------- iron 2: the mall's
w.begin("iron2"); n2 = iron(-12, -7, 66, 3)
w.begin("plate2"); w.run([(-6, 58), (-6, 31)]); w.tunnel(-6, 30, N, 4); w.run([(-6, 25), (19, 25), (19, 3), (20, 3)], end=N)
# ---------------------------------------------------------------- mall
w.begin("mall0")
M1, M2 = 2, 3
w.run([(20, 2), (59, 2)]); w.run([(22, 3), (59, 3)])
LIM = {"transport-belt": 400, "inserter": 150, "long-handed-inserter": 60, "electric-mining-drill": 20, "stone-furnace": 60, "assembling-machine-1": 20, "assembling-machine-2": 20, "lab": 12, "pipe": 200,
       "underground-belt": 40, "splitter": 10, "electronic-circuit": 200, "pipe-to-ground": 50, "fast-inserter": 30}
def out(item, x, top, chest="passive-provider-chest", kind="inserter", n=None):
    if top: w.hand(x, -3, S, kind, cond=(item, n or LIM[item])); w.add(chest, x, -4)
    else: w.hand(x, 8, N, kind, cond=(item, n or LIM[item])); w.add(chest, x, 9)
def top(x, recipe, near=1, far=1, m=AM1, nk="inserter"):
    w.add(m, x, -2, 0, recipe=recipe); q = [("n", nk)] * near + [("f", LONG)] * far
    for i, (a, k) in enumerate(q): w.hand(x + i, 1, S, k)
def bot(x, recipe, near=1, far=1, m=AM1, nk="inserter"):
    w.add(m, x, 5, 0, recipe=recipe); q = [("n", nk)] * near + [("f", LONG)] * far
    for i, (a, k) in enumerate(q): w.hand(x + i, 4, N, k)
def gear(x): w.add(AM1, x, -2, 0, recipe="iron-gear-wheel"); w.hand(x, 1, S, FAST); w.hand(x + 1, 1, N, LONG)
def cable(x): w.add(AM1, x, 5, 0, recipe="copper-cable"); w.hand(x, 4, N, LONG)
def board(x): w.add(AM1, x, 5, 0, recipe="electronic-circuit"); w.hand(x, 4, N, LONG); w.hand(x + 1, 4, S, FAST)
w.begin("mall1"); gear(22); cable(22); board(26); [w.hand(25, y, W) for y in (5, 6)]; [w.hand(29, y, E) for y in (5, 6)]; cable(30); gear(25)
out("electronic-circuit", 27, False)
w.begin("mall2"); gear(28); [w.hand(33, y, W) for y in (5, 6)]; board(34); [w.hand(37, y, E) for y in (5, 6)]; cable(38)
top(31, "transport-belt", nk=FAST); out("transport-belt", 32, True, kind=FAST)
w.hand(34, -1, W); top(35, "lab", 0, 2); out("lab", 36, True); w.hand(38, -1, E); top(39, "transport-belt", nk=FAST); out("transport-belt", 40, True, kind=FAST)
w.hand(42, -1, W); top(43, "underground-belt"); out("underground-belt", 44, True)
top(46, "assembling-machine-1", 2, 1); out("assembling-machine-1", 47, True)
bot(41, "inserter"); out("inserter", 42, False); w.hand(44, 6, W); bot(45, "long-handed-inserter"); out("long-handed-inserter", 46, False)
bot(48, "electric-mining-drill", 1, 2); out("electric-mining-drill", 49, False); bot(51, "electric-mining-drill", 1, 2); out("electric-mining-drill", 52, False, "storage-chest")
w.begin("mall3")
w.add(AM1, 54, 5, 0, recipe="stone-furnace"); w.req(54, 9, stone=50); w.hand(54, 8, S); out("stone-furnace", 55, False, "storage-chest")
w.begin("mall4")
w.hand(49, -1, W); top(50, "assembling-machine-2", 0, 2, nk=FAST); w.req(50, -4, steel_plate=20); w.hand(50, -3, N); out("assembling-machine-2", 51, True, "storage-chest")
top(53, "pipe", 1, 0); out("pipe", 54, True, "storage-chest"); w.hand(56, -1, W); top(57, "pipe-to-ground"); out("pipe-to-ground", 58, True, "storage-chest"); w.req(57, -4, steel_plate=30, stone_brick=20, pipe=20); w.hand(57, -3, N)
bot(57, "automation-science-pack"); out("automation-science-pack", 58, False, "storage-chest", n=100)
w.begin("port3"); w.add("roboport", 36, 11)

if __name__ == "__main__":
    print("drills", n2)
    for st in w.stages[1:]: w.begin(st); w.poles()
    for st in w.stages[1:]: print(st, w.write(st), dict(w.count([st])))
    w.show(-20, 20, 62, 92) if "-m" in sys.argv else None
    w.show(16, -6, 62, 14) if "-a" in sys.argv else None
