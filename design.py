import json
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

SMALLP = [False]      # set: no medium poles of its own, small ones are found for it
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
        p = along + 7 * u + 6; SMALLP[0] or w.add(pole, *((belt - 1, p) if vertical else (p, belt - 1)))
    return n

def smelter(flow, X, Y, mods, first=0, kind="stone-furnace", pole=MP, last=True):
    """Furnaces either side of two belts: b1 (ore | coal) at v=0 and b2 (plates) at v=1; u runs along the flow. Seven cells a module of six furnaces."""
    R, L = (flow + 1) % 4, (flow + 3) % 4
    def at(u, v, lu=1, lv=1): return (X + v, Y - u - lu + 1) if flow == N else (X + u, Y + v)
    for k in range(first, first + mods):
        for f in (1, 3, 5):
            u = 7 * k + f
            w.add(kind, *at(u, -3, 2, 2)); w.add(kind, *at(u, 3, 2, 2))
            w.hand(*at(u, -1), R); w.hand(*at(u + 1, -1), L, LONG)
            w.hand(*at(u, 2), L, LONG); w.hand(*at(u + 1, 2), R)
        SMALLP[0] or w.add(pole, *at(7 * k, -1))
    if last and not SMALLP[0]: w.add(pole, *at(7 * (first + mods), -1))

def iron(xm, xb, top, units, name, trunk=61, split=False):
    """Mine belt at xm flowing north, under the coal trunk, squeezed on one lane, coal on the other, then the smelter at xb. Stages: NAME (belts and furnaces), NAMEd (drills);
    with split, NAME is the short first half and NAMEb the rest."""
    b, end, mid = xb, top + 7 * units - 2, top + 9; u = trunk - 3
    w.begin(name); w.run([(xm, mid if split else end), (xm, trunk + 2)]); w.tunnel(xm, trunk + 1, N, 2)
    w.add("transport-belt", xm - 1, trunk - 2, E); w.run([(xm, trunk - 2), (b, trunk - 2), (b, u - (12 if split else 26))])
    w.hand(xm + 1, trunk - 1, S); SMALLP[0] or w.add(MP, xm + 2, trunk - 1); smelter(N, b, u, 2 if split else 4, last=not split)
    if split: w.begin(name + "b"); w.run([(xm, end), (xm, mid + 1)]); w.run([(b, u - 13), (b, u - 26)]); smelter(N, b, u, 2, first=2)
    w.begin(name + "d")
    if not split: return drills("iron-ore", xm, top, units)
    n = drills("iron-ore", xm, top + 7, units - 1); w.begin(name + "e"); return n + drills("iron-ore", xm, top, 1)      # the first unit stands where the kit's burner drills mine at first

# ---------------------------------------------------------------- the kit's reactor: two exchangers and four turbines on each side of it
RX, RY = -12, -14
def half(sg):
    """Two exchangers against the reactor's side, with no heat pipes to warm, and two turbines behind each."""
    d = S if sg > 0 else N
    w.add("pipe", RX, RY + sg * 3)
    for x in (-2, 2):
        w.anc("heat-exchanger", RX + sg * x, RY + sg * 3, d); w.anc("steam-turbine", RX + sg * x, RY + sg * 7, d); w.anc("steam-turbine", RX + sg * x, RY + sg * 12, d)
w.begin("power1"); w.anc("nuclear-reactor", RX, RY); half(1); w.pipe([(-13, -45), (-6, -45), (-6, -11), (-8, -11)])
# two boilers on the kit's coal turn two of its turbines from the first minute, until the reactor is warm
w.begin("boil"); w.add("offshore-pump", -14, -46, N); w.pipe([(-14, -45), (-14, -43)]); w.add("boiler", -13, -43, S); w.pipe([(-10, -43)]); w.add("boiler", -9, -43, S); w.add("steam-turbine", -13, -41, S); w.add("steam-turbine", -9, -41, S)
w.begin("power2"); half(-1); w.pipe([(-7, -17), (-8, -17)])
# ---------------------------------------------------------------- coal
w.begin("coal1"); drills("coal", 58, 34, 1, vertical=False); w.run([(39, 58), (37, 58)])
w.begin("coal2"); drills("coal", 58, 41, 2, vertical=False); w.run([(54, 58), (40, 58)])
w.begin("trunk1"); w.run([(36, 58), (33, 58), (33, 61), (-12, 61)])
# ---------------------------------------------------------------- iron 2: the mall's
n2 = iron(-12, -7, 66, 3, "iron2", split=True)
w.begin("plate2"); w.run([(-6, 58), (-6, 31)]); w.tunnel(-6, 30, N, 4); w.run([(-6, 25), (19, 25), (19, 3), (20, 3)], end=N)
# ---------------------------------------------------------------- mall
w.begin("mall0")
M1, M2 = 2, 3
w.run([(20, 2), (59, 2)]); w.run([(22, 3), (59, 3)])
G_, C_, F_, U_ = "iron-gear-wheel", "electronic-circuit", "iron-plate", "copper-plate"
NEED = {"transport-belt": (G_, F_), "lab": (G_, C_), "underground-belt": (F_,), "splitter": (F_, C_), "assembling-machine-1": (G_, F_, C_), "assembling-machine-2": (G_, C_), "pipe": (F_,), "pipe-to-ground": (F_,), "inserter": (G_, C_, F_),
        "long-handed-inserter": (G_, F_), "electric-mining-drill": (G_, C_, F_), "automation-science-pack": (G_, U_), "copper-cable": (U_,), G_: (F_,), C_: (F_,), "logistic-science-pack": None, "small-electric-pole": (), "iron-stick": (F_,)}
def filt(recipe, *lanes):
    """What a hand of this recipe may take off the belt it reaches: without it a hand that stands before its machine picks up what the machine has no use for, and holds it for ever."""
    f = [i for i in NEED[recipe] if i in lanes]; return f or None
LIM = {"transport-belt": 120, "inserter": 40, "long-handed-inserter": 30, "electric-mining-drill": 6, "stone-furnace": 24, "assembling-machine-1": 20, "assembling-machine-2": 4, "lab": 3, "pipe": 200,
       "underground-belt": 14, "splitter": 10, "electronic-circuit": 20, "pipe-to-ground": 50, "fast-inserter": 30}
def out(item, x, top, chest="passive-provider-chest", kind="inserter", n=None):
    if top: w.hand(x, -3, S, kind, cond=(item, n or LIM[item])); w.add(chest, x, -4)
    else: w.hand(x, 8, N, kind, cond=(item, n or LIM[item])); w.add(chest, x, 9)
def top(x, recipe, near=1, far=1, m=AM1, nk="inserter"):
    w.add(m, x, -2, 0, recipe=recipe); q = [("n", nk)] * near + [("f", LONG)] * far
    for i, (a, k) in enumerate(q): w.hand(x + i, 1, S, k, filt=filt(recipe, *((F_, U_) if a == "n" else (G_, C_))))
def bot(x, recipe, near=1, far=1, m=AM1, nk="inserter"):
    w.add(m, x, 5, 0, recipe=recipe); q = [("n", nk)] * near + [("f", LONG)] * far
    for i, (a, k) in enumerate(q): w.hand(x + i, 4, N, k, filt=filt(recipe, *((F_, U_) if a == "f" else (G_, C_))))
def gear(x): w.add(AM1, x, -2, 0, recipe="iron-gear-wheel"); w.hand(x, 1, S, FAST, filt=F_); w.hand(x + 1, 1, N, LONG)
def cable(x): w.add(AM1, x, 5, 0, recipe="copper-cable"); w.hand(x, 4, N, LONG, filt=U_)
def board(x): w.add(AM1, x, 5, 0, recipe="electronic-circuit"); w.hand(x, 4, N, LONG, filt=F_); w.hand(x + 1, 4, S, FAST)
w.begin("mall1"); gear(22); cable(22); board(26); [w.hand(25, y, W) for y in (5, 6)]; [w.hand(29, y, E) for y in (5, 6)]; cable(30); gear(25)
out("electronic-circuit", 27, False)
w.begin("mall2a"); top(31, "transport-belt", nk=FAST); w.drop(w.grid[31, 1]); w.hand(31, 1, S, FAST, filt=(F_, U_));      # turrets want copper too
out("transport-belt", 32, True, kind=FAST)
bot(41, "inserter"); out("inserter", 42, False)
w.begin("mall2l"); w.hand(44, 6, W); bot(45, "long-handed-inserter"); out("long-handed-inserter", 46, False)
w.begin("mall2d"); bot(48, "electric-mining-drill", 1, 2); out("electric-mining-drill", 49, False, "storage-chest")
w.begin("mall2b"); top(46, "assembling-machine-1", 1, 2); out("assembling-machine-1", 47, True, "storage-chest")
[w.hand(33, y, W) for y in (5, 6)]; board(34); [w.hand(37, y, E) for y in (5, 6)]; cable(38)
bot(51, "electric-mining-drill", 1, 2); out("electric-mining-drill", 52, False, "storage-chest")
w.begin("mall2c"); w.hand(34, -1, W); top(35, "lab", 0, 2); out("lab", 36, True, "storage-chest"); w.hand(38, -1, E); top(39, "transport-belt", nk=FAST); out("transport-belt", 40, True, "storage-chest", kind=FAST)
w.hand(42, -1, W); top(43, "underground-belt"); out("underground-belt", 44, True, "storage-chest")
w.begin("sticks"); w.hand(31, 8, N, cond=("copper-cable", 60)); w.add("passive-provider-chest", 31, 9)       # small poles from felled trees
w.req(32, 11, wood=10, copper_cable=20, iron_stick=16); w.hand(33, 11, W); w.add(AM1, 34, 10, 0, recipe="small-electric-pole"); w.hand(37, 11, W); w.add("passive-provider-chest", 38, 11)
w.begin("mall3")
w.add(AM1, 54, 5, 0, recipe="stone-furnace"); w.req(54, 9, stone=50); w.hand(54, 8, S); out("stone-furnace", 55, False, "storage-chest")
w.begin("mall4")
w.hand(49, -1, W); top(50, "assembling-machine-2", 0, 2, nk=FAST); w.req(50, -4, steel_plate=20, electronic_circuit=10, iron_gear_wheel=10, assembling_machine_1=8); w.hand(50, -3, N, FAST); out("assembling-machine-2", 51, True, "storage-chest")
top(53, "pipe", 1, 0); out("pipe", 54, True, "storage-chest"); w.hand(56, -1, W); top(57, "pipe-to-ground"); w.hand(58, -3, S); w.add("storage-chest", 58, -4);      # the bench: the plan changes its recipe
w.req(57, -4, steel_plate=30, pipe=20, iron_gear_wheel=10, advanced_circuit=15, electronic_circuit=10); w.hand(57, -3, N, FAST)
bot(57, "iron-stick", 0, 1); out("iron-stick", 58, False, "storage-chest", n=100)
w.begin("st0"); w.run([(60, 2), (71, 2)])                       # the first steel: six furnaces at the end of the mall's iron
for x in range(60, 72, 2): w.add("stone-furnace", x, -1); w.hand(x, 1, S, filt=F_); w.hand(x, -2, S)
w.run([(71, -3), (61, -3)]); w.hand(60, -3, E); w.add("storage-chest", 59, -3)
w.begin("coaltap"); w.hand(-8, 62, N, cond=("coal", 200)); w.add("storage-chest", -8, 63)
w.begin("gearbox"); gear(28); w.hand(29, -3, S, cond=("iron-gear-wheel", 20)); w.add("storage-chest", 29, -4)
w.begin("quarry")
for y in (-10,): w.mid("electric-mining-drill", 62, y, E); w.add("passive-provider-chest", 64, y); w.mid("electric-mining-drill", 66, y, W)
w.begin("port3"); w.add("roboport", 40, 12)
w.begin("port1"); w.add("roboport", -31, 52)

# ---------------------------------------------------------------- copper: two rows of drills, two smelters
w.begin("trunk2"); w.run([(-13, 61), (-33, 61), (-33, 32)])
w.begin("copper2d"); drills("copper-ore", 37, -55, 3, vertical=False)
w.begin("copper2")
w.run([(-55, 37), (-35, 37)]); w.tunnel(-34, 37, E, 2); w.add("transport-belt", -31, 38, N); w.run([(-31, 37), (-31, 12), (-3, 12)])
w.hand(-32, 35, W); w.hand(-32, 33, W); smelter(E, -29, 12, 2, last=False); w.begin("copper2b"); smelter(E, -29, 12, 2, first=2)
w.begin("platecu2"); w.run([(-29, 13), (2, 13), (2, 23), (16, 23)]); w.add("splitter", 17, 23, E); w.run([(18, 23), (18, 0), (20, 0), (20, 1)])
SMALLP[0] = True; w.begin("copper1"); drills("copper-ore", 30, -58, 3, vertical=False)
w.run([(-58, 30), (-35, 30)]); w.tunnel(-34, 30, E, 4); w.add("transport-belt", -29, 31, N); w.run([(-29, 30), (-29, 20), (-1, 20)])
w.hand(-30, 26, W, filt="coal"); smelter(E, -28, 20, 4); SMALLP[0] = False
SMALLP[0] = True; w.begin("copper1c"); drills("copper-ore", 23, -58, 3, vertical=False); w.run([(-58, 23), (-37, 23), (-37, 29)]); SMALLP[0] = False      # a third row fills the ore lane of copper1
w.begin("cushare"); w.hand(0, 14, N, FAST); w.add("transport-belt", 0, 15, E)       # the home line's spare plates go north too
w.begin("gearback"); [w.hand(x, -3, N, LONG, filt=F_) for x in (28, 30)]       # the gear machines eat from the belt behind them, and the mall's own belt keeps its iron for the benches below
w.begin("feshare"); [w.hand(x, 26, N, FAST) for x in (5, 6)]; w.run([(6, 27), (5, 27)], end=W)       # the mall's iron line has more than the mall eats once it is stocked
w.begin("platecu1"); w.run([(-28, 21), (1, 21), (1, -12)])
# ---------------------------------------------------------------- science: gears, circuits, inserters, belts; red above, green below
SMALLP[0] = True; iron(-5, 1, 65, 3, "iron1"); SMALLP[0] = False; w.begin("plate1"); w.run([(2, 58), (2, 30), (33, 30), (33, 36)])
w.begin("sci0"); w.run([(18, 24), (34, 24), (34, 39), (33, 39), (33, 38)]); w.run([(33, 37), (6, 37)]); w.run([(32, 38), (6, 38)])
Y1, Y2 = 37, 38                                                 # M1 (iron | copper), M2 (gear | circuit); machines at 33..35 above and 40..42 below
def sgear(x): w.add(AM1, x, 33, 0, recipe="iron-gear-wheel"); w.hand(x, 36, S, filt=F_); w.hand(x + 2, 36, S, filt=F_); w.hand(x + 1, 36, N, LONG)
def sred(x): w.add(AM1, x, 33, 0, recipe="automation-science-pack"); w.hand(x, 36, S, filt=U_); w.hand(x + 1, 36, S, LONG, filt=G_); w.hand(x + 1, 32, S)
def scable(x): w.add(AM1, x, 40, 0, recipe="copper-cable"); w.hand(x, 39, N, LONG, filt=U_)
w.begin("red")
sgear(30); sgear(27); [sred(x) for x in (21, 18, 15, 12, 9, 6)]; w.run([(6, 31), (36, 31), (36, 32)])
w.begin("red1b"); w.add(AM1, 24, 26, 0, recipe=G_); w.hand(25, 29, S, filt=F_); w.hand(23, 27, E); w.hand(27, 27, W)      # two more between the copper belt and the iron one
for x in (20, 28): w.add(AM1, x, 26, 0, recipe="automation-science-pack"); w.hand(x + 1, 25, N, filt=U_); w.hand(x + 1, 29, N, LONG)
w.begin("green"); sgear(24)
scable(30); scable(22); w.add(AM1, 26, 40, 0, recipe="electronic-circuit"); w.hand(26, 39, N, LONG, filt=F_); w.hand(27, 39, S); w.hand(28, 39, S)
[w.hand(29, y, E) for y in (40, 41)]; [w.hand(25, y, W) for y in (40, 41)]
for x in (19, 16): w.add(AM1, x, 40, 0, recipe="inserter"); w.hand(x, 39, N, filt=(G_, C_)); w.hand(x + 1, 39, N, filt=(G_, C_)); w.hand(x + 2, 39, N, LONG, filt=F_); w.hand(x + 1, 43, N)
w.add(AM1, 13, 40, 0, recipe="transport-belt"); w.hand(13, 39, N, filt=G_); w.hand(14, 39, N, LONG, filt=F_); w.hand(13, 43, N, LONG); w.hand(14, 43, N, LONG)
w.run([(21, 44), (10, 44), (10, 53), (32, 53)]); w.run([(15, 45), (11, 45), (11, 52), (32, 52)])
for x in range(15, 33, 3):
    w.add(AM1, x, 48, 0, recipe="logistic-science-pack"); w.hand(x, 51, S); w.hand(x + 1, 51, S, LONG); w.hand(x + 1, 47, S)
    w.add(AM1, x, 55, 0, recipe="logistic-science-pack"); w.hand(x, 54, N); w.hand(x + 1, 54, N, LONG); w.hand(x + 1, 58, N)
w.run([(32, 59), (9, 59), (9, 46), (36, 46), (36, 34)])
# ---------------------------------------------------------------- labs
LY = 33
w.begin("labs0"); w.run([(36, LY), (73, LY)])
def labs(k):
    x = 38 + 3 * k
    for y in (-8, -4, 3, 7): w.add("lab", x, LY + y)
    w.hand(x, LY - 1, S); w.hand(x + 1, LY - 1, S, LONG); w.hand(x + 1, LY - 5, S); w.hand(x, LY + 2, N); w.hand(x + 1, LY + 2, N, LONG); w.hand(x + 1, LY + 6, N)
w.begin("labs1"); [labs(k) for k in range(0, 4)]
w.begin("labs2"); [labs(k) for k in range(4, 8)]
w.begin("labs3"); [labs(k) for k in range(8, 12)]
# ---------------------------------------------------------------- iron 3 and 4
SMALLP[0] = True; iron(-26, -23, 67, 3, "iron4"); SMALLP[0] = False; w.begin("plate4"); w.run([(-22, 58), (-22, 27), (3, 27), (3, -12)])
SMALLP[0] = True; iron(-19, -15, 67, 3, "iron3"); SMALLP[0] = False; w.begin("plate3"); w.run([(-14, 58), (-14, 28), (1, 28)]); w.add("splitter", 2, 28, E); w.run([(3, 28), (4, 28), (4, -4)]); w.run([(4, -6), (4, -12)]); w.add("transport-belt", 3, 29, S)      # half of it helps the science line, whose own ore is thin, while that has room
w.begin("gearfeed"); w.add("splitter", 4, -5, N, output_priority="right"); w.run([(5, -6), (16, -6)]); w.add("splitter", 17, -7, E); w.run([(18, -6), (19, -6), (19, -4), (27, -4)]); [w.hand(x, -3, N, FAST) for x in (23, 26)]      # the first two gear machines get iron of their own, and the mall's belt keeps its iron
w.begin("mallfeed"); w.run([(18, -7), (20, -7), (20, -5), (60, -5), (60, -4), (71, -4)]); [w.hand(x + 1, -2, N, LONG, filt=F_) for x in range(60, 72, 2)]; [w.hand(x, -3, N, LONG, filt=F_) for x in (31, 39, 43, 46, 53)]      # a second iron belt behind the mall, for the machines at its thin end
SMALLP[0] = True; w.begin("iron4e"); drills("iron-ore", -33, 70, 2); SMALLP[0] = False; w.run([(-33, 82), (-33, 64), (-27, 64)])

exec(open(os.path.join(HERE, "north.py")).read().split("import design as D\n")[1])
# the order the stages are built in: each one's poles stand on those of the stages before it
ORDER = "kit boil power1 port1 mall1 trunk1 iron2 plate2 mall0 mall2a mall2l mall2d coal1 iron2d iron2e port3 trunk2 copper2 platecu2 copper2d iron2b coaltap coal2 sticks quarry mall2b iron3 iron3d plate3 gearfeed mallfeed mall2c mall3 copper2b power2 mall4 iron1 iron1d plate1 sci0 red red1b green labs0 labs1 labs2 labs3 st0 gearbox port4 trunks coal3 steel taps0 copper1 platecu1 iron4 iron4d plate4 iron4e".split(); ORDER += [s for s in NORTH if s not in ORDER]
w.stages = ORDER + [s for s in w.stages if s not in ORDER]
SMALL = "gearfeed mallfeed quarry mall2b mall2c mall3 mall4 st0 gearbox power2 sci0 labs0 red red1b green labs1 labs2 labs3 iron3 iron3d copper2b coal3 steel iron4 iron4d iron4e copper1 copper1c cushare gearback feshare iron1 iron1d".split() + [s for s in NORTH if s not in ("port4",)]      # wired with small poles: the kit has 93 medium ones
def finish():
    for st in w.stages[1:]: w.begin(st); w.poles(SP if st in SMALL else MP)
if __name__ == "__main__":
    # the bench at 32,-1 with an arm for what it makes later: the belt bench's own arm stops while there are 120 belts
    _f = ["gun-turret", "firearm-magazine", "iron-chest", AM1, FAST]; _q = lambda q: json.dumps([{"comparator": "=", "index": i + 1, "name": n, "quality": "normal"} for i, n in enumerate(q)], separators=(",", ":")); open(os.path.join(HERE, "out", "t31.fkp"), "w").write("fkp 3 t31\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 32,-3 S use_filters=true filters='" + _q(_f) + "'\ne s/m1 long-handed-inserter 32,1 S use_filters=true filters='" + _q((G_, C_)) + "'\n")
    print("drills", n2)
    open(os.path.join(HERE, "out", "t31b.fkp"), "w").write("fkp 3 t31b\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 31,1 S use_filters=true filters='" + _q((F_,)) + "'\ne s/m1 fast-inserter 32,-3 S use_filters=true filters='" + _q(("firearm-magazine", "pipe-to-ground", "fast-inserter")) + "'\n")      # iron alone, once the turrets are made
    open(os.path.join(HERE, "out", "t51.fkp"), "w").write("fkp 3 t51\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 inserter 52,8 N connect_to_logistic_network=true logistic_condition='" + json.dumps({"comparator": "<", "constant": 80, "first_signal": {"name": "inserter", "type": "item"}}, separators=(",", ":")) + "'\n")      # the second drill bench turns to inserters
    open(os.path.join(HERE, "out", "sulhand.fkp"), "w").write("fkp 3 sulhand\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 inserter 10,-50 S\n")      # the sulfur plant's hand again
    open(os.path.join(HERE, "out", "t35.fkp"), "w").write("fkp 3 t35\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 inserter 36,-3 S\n" + "".join(f"e s/m{i + 1} long-handed-inserter {x},1 S use_filters=true filters='{_q((C_,))}'\n" for i, x in enumerate((35, 36))))      # the lab bench turns to speed modules
    open(os.path.join(HERE, "out", "t51m.fkp"), "w").write("fkp 3 t51m\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 50,-3 N\ne s/m1 inserter 51,-3 S\n")      # the bench of second-tier assemblers makes modules a while
    open(os.path.join(HERE, "out", "t51a.fkp"), "w").write("fkp 3 t51a\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 50,-3 N\ne s/m1 inserter 51,-3 S connect_to_logistic_network=true logistic_condition='" + json.dumps({"comparator": "<", "constant": 4, "first_signal": {"name": "assembling-machine-2", "type": "item"}}, separators=(",", ":")) + "'\n")
    open(os.path.join(HERE, "out", "sciprio.fkp"), "w").write("fkp 3 sciprio\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + next("e s/m0 " + l.split(" ", 2)[2].rstrip() + " output_priority=right\n" for l in open(os.path.join(HERE, "out", "plate3.fkp")) if " splitter 2" in l or " splitter 3,2" in l))      # the science line eats first: green packs are what the last study waits for
    _e = [f"transport-belt {x},{y}" for x, ys in ((-12, (86, 87, 88)), (-5, (85, 86, 87)), (-19, (87, 88, 89)), (-33, (83, 84, 85))) for y in ys] + ["electric-mining-drill " + p for p in ("-10,87 W", "-14,88 E", "-7,87 E", "-17,89 W", "-31,85 W", "-35,85 E")]
    open(os.path.join(HERE, "out", "iron5.fkp"), "w").write("fkp 3 iron5\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + "".join(f"e s/m{i} {l}\n" for i, l in enumerate(_e)))      # six drills more on the field's southern edge; the poles that stand reach them
    _t = next(l for l in open(os.path.join(HERE, "out", "taps0.fkp")) if "inserter 45,-42" in l).split(" ", 2)[2]; assert '"constant":400' in _t
    open(os.path.join(HERE, "out", "taps0b.fkp"), "w").write("fkp 3 taps0b\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 " + _t.replace('"constant":400', '"constant":1800'))      # the silo and the floor want 2,200 of steel: laid by while the furnaces would stand
    open(os.path.join(HERE, "out", "cushare2.fkp"), "w").write("fkp 3 cushare2\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter -1,14\ne s/m1 fast-inserter -2,14\ne s/m2 transport-belt -1,15 E\ne s/m3 transport-belt -2,15 E\n")      # two hands more from the home copper line, which stands, to the north, which waits
    _e = []
    for x, h in ((67, 68), (69, 69), (71, 71)): _e += [f"steel-furnace {x + 1},-6", f"inserter {h},-5 S", f"inserter {h},-8 S", f"passive-provider-chest {h},-9"]
    _e += ["small-electric-pole 70,-8", "small-electric-pole 70,-5"]
    _e += ["steel-furnace 22,-7", "steel-furnace 24,-7", "inserter 21,-6 S", "inserter 23,-6 S", "inserter 22,-9 S", "inserter 23,-9 S", "passive-provider-chest 22,-10", "passive-provider-chest 23,-10", "small-electric-pole 22,-6", "small-electric-pole 24,-9"]
    open(os.path.join(HERE, "out", "st1.fkp"), "w").write("fkp 3 st1\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + "".join(f"e s/m{i} {l}\n" for i, l in enumerate(_e)))      # five steel furnaces across the mall's standing iron belts, their steel straight into the network
    open(os.path.join(HERE, "out", "t32c.fkp"), "w").write("fkp 3 t32c\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + "".join(f"e s/m{i} long-handed-inserter {x},1 S use_filters=true filters='{_q((C_,))}'\n" for i, x in enumerate((32, 33))))      # the hands beside the round-maker held gears left from the turrets: circuits alone now
    _t = next(l for l in open(os.path.join(HERE, "out", "taps.fkp")) if "inserter 45,-50 E" in l).split("45,-50 E")[1]
    open(os.path.join(HERE, "out", "etap.fkp"), "w").write("fkp 3 etap\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 inserter 73,-49" + _t + "e s/m1 passive-provider-chest 73,-48\ne s/m2 small-electric-pole 74,-49\n")      # engines for the electric ones, before the last nine blue benches take them all
    open(os.path.join(HERE, "out", "gearnorth.fkp"), "w").write("fkp 3 gearnorth\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + "".join(f"e s/m{i} long-handed-inserter {x},32\n" for i, x in enumerate((24, 25, 27, 29, 30, 31))))      # the three gear benches of the science line eat from the standing iron belt north of them, not from the one lane green lives on
    ta = next(l for l in open(os.path.join(HERE, "out", "rctap.fkp")) if "inserter 45,-52 S" in l).split("45,-52 S")[1]
    open(os.path.join(HERE, "out", "rctap2.fkp"), "w").write("fkp 3 rctap2\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 inserter 42,-50" + ta + "e s/m1 passive-provider-chest 42,-49\n")      # the circuits' tap on the belt's other side: the tenth bench wants its place
    fl = next(l for l in open(os.path.join(HERE, "out", "rc.fkp")) if "long-handed-inserter 41,-56" in l).split("41,-56")[1]
    open(os.path.join(HERE, "out", "rc2.fkp"), "w").write("fkp 3 rc2\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 assembling-machine-1 44,-54 recipe=advanced-circuit\ne s/m1 inserter 43,-56\ne s/m2 long-handed-inserter 44,-56" + fl + "e s/m3 inserter 44,-52\ne s/m4 small-electric-pole 45,-56\n")      # a tenth bench of red circuits
    open(os.path.join(HERE, "out", "t58.fkp"), "w").write("fkp 3 t58\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 57,-3 N\n")      # the plant bench's arm, set anew so that it holds nothing
    open(os.path.join(HERE, "out", "gearhands.fkp"), "w").write("fkp 3 gearhands\ninst s module origin 0,0 rot 0 box -300,-300,300,300\n" + "".join(f"e s/m{i} fast-inserter {x},1 S use_filters=true filters='{_q((F_,))}'\n" for i, x in enumerate((22, 25))))      # the first gear machines' arms again, once the belt is full of iron
    open(os.path.join(HERE, "out", "cable.fkp"), "w").write("fkp 3 cable\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/m0 fast-inserter 31,8 N connect_to_logistic_network=true logistic_condition='" + json.dumps({"comparator": "<", "constant": 400, "first_signal": {"name": "copper-cable", "type": "item"}}, separators=(",", ":")) + "'\n")      # cable for the platform's floor
    finish()
    for st in w.stages[1:]: print(st, w.write(st), dict(w.count([st])))
    w.show(-20, 20, 62, 92) if "-m" in sys.argv else None
    w.show(16, -6, 62, 14) if "-a" in sys.argv else None
