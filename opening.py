"""The first minutes: three kit assemblers on the head of the mall, benches whose recipe the plan changes, ore smelted beside the kit.
Drawn over the stages of design.py it stands on; the benches (T25, T28) are where the mall's second and third gear machines come later."""
import design as D
from lib import *
w = D.w
D.finish()
o = World(); o.blocked = set(w.blocked); o.stages = ["kit", "boil", "power1", "mall1"]
def take(stage, f=lambda e: True):
    for e in w.ents:
        if e.stage == stage and f(e): o.begin(stage); o.add(e.name, e.x, e.y, e.d, **e.attrs)
take("kit"); take("boil"); take("power1"); take("mall1", lambda e: e.name in SUPPLY)
later = {c for e in w.ents if e.stage in ("plate2", "platecu2", "iron2", "trunk1", "coal1") for c in e.cells()}
o.nopole = later | {(x, y) for x in range(20, 60) for y in range(-4, 10)}
FAST = "fast-inserter"; LONG = "long-handed-inserter"; AM = "assembling-machine-1"; G_, C_, F_, U_ = D.G_, D.C_, D.F_, D.U_
# the head of the mall: plates from two requesters until the smelters' belts arrive
o.begin("op0"); o.req(22, 11, stone=60); o.hand(23, 11, W, FAST); o.add(AM, 24, 10, 0, recipe="stone-furnace"); o.hand(27, 11, W, cond=("stone-furnace", 40)); o.add("passive-provider-chest", 28, 11)
o.begin("op1")
for x in range(20, 34): o.add("transport-belt", x, 2, E)
for x in range(22, 34): o.add("transport-belt", x, 3, E)
o.req(21, 0, iron_plate=60); o.req(20, 0, iron_plate=40); o.hand(20, 1, N, FAST); o.hand(21, 1, N, FAST); o.req(21, 4, copper_plate=60); o.hand(21, 3, S, FAST)
o.add(AM, 22, -2, 0, recipe="iron-gear-wheel"); o.hand(22, 1, S, FAST, filt=F_); o.hand(23, 1, N, LONG)
o.add(AM, 22, 5, 0, recipe="copper-cable"); o.hand(22, 4, N, LONG, filt=U_); [o.hand(25, y, W, FAST) for y in (5, 6)]
o.hand(26, 4, N, LONG, filt=F_); o.hand(27, 4, S, FAST)
o.add("medium-electric-pole", 31, 4)
# T31, at the belts' end where circuits and gears gather, builds (labs, assemblers, drills); T25 and T28 make red packs (copper, gears)
o.hand(31, 1, S, FAST, filt=F_); o.hand(32, 1, S, LONG, filt=(G_, C_)); o.hand(33, 1, S, LONG, filt=(G_, C_))
for x in (25, 28): o.hand(x, 1, S, filt=U_); o.hand(x + 1, 1, S, LONG, filt=G_)
for x in (25, 28, 31): o.hand(x + 1, -3, S); o.add("passive-provider-chest", x + 1, -4)
SINGLE = {"op_ec": (26, 5, C_), "op_lab": (31, -2, "transport-belt"), "op_r25": (25, -2, "automation-science-pack"), "op_r28": (28, -2, "automation-science-pack"), "op_am": (31, -2, AM), "op_cable": (22, 5, "copper-cable"), "op_gear": (22, -2, G_), "op_kiln": (24, 10, "stone-furnace")}
for n, (x, y, r) in SINGLE.items():
    if o.free((x, y)): o.begin("ghost"); o.add(AM, x, y, 0, recipe=r)
o.stages = [s for s in o.stages if s != "ghost"]
# the kit's ore: two hands at the chest that holds the whole kit put it on a belt (iron north lane, copper south), nine furnaces along it
o.begin("op_melt"); MELT = []
o.hand(2, 7, S, FAST, filt="iron-ore"); o.hand(1, 8, E, FAST, filt="copper-ore"); o.run([(2, 6), (-7, 6)]); o.run([(0, 8), (0, 7)])
for i in range(5):
    x = 1 - 2 * i; o.add("stone-furnace", x, 3); o.hand(x, 5, S, filt="iron-ore"); o.hand(x, 2, S); o.add("storage-chest", x, 1); MELT.append((x + 1, 4))
for i in range(4):
    x = -2 - 2 * i; o.add("stone-furnace", x, 8); o.hand(x + 1, 7, N, filt="copper-ore"); o.hand(x + 1, 10, N); o.add("passive-provider-chest" if i else "storage-chest", x + 1, 11); MELT.append((x + 1, 9))
# the kit's ten burner drills beside the first mine belt, and on the coal
o.begin("burn")
for y in (67, 69, 71, 73): o.add("burner-mining-drill", -11, y, W); o.add("burner-mining-drill", -14, y, E) if y > 67 else None
o.add("burner-mining-drill", 38, 59, N); o.add("transport-belt", 37, 58, W); o.add("transport-belt", 38, 58, W)
o.add("burner-mining-drill", 34, 56, S); o.add("burner-mining-drill", 36, 56, S)
o.hand(-13, 61, E); o.add("passive-provider-chest", -14, 61)      # coal off the trunk's end, for the burners
BURN = [o.anchor(e) for e in o.ents if e.name == "burner-mining-drill"]
o.begin("op_labs"); o.req(26, -8, automation_science_pack=9)
o.hand(25, -8, E); o.add("lab", 22, -9); o.hand(27, -8, W); o.add("lab", 28, -9);
for st in o.stages[4:]:
    o.begin(st); o.poles() if st != 'burn' else None      # its one hand stands by a pole of the smelter's
# machines that go back on a bench they left
o.poles_done = True
PORT = lambda e: (e.x, e.y) == (8, 11) or e.stage in ("boil", "power1")      # until the boilers burn the port has a net of its own
def one_off(name, x, y, recipe):
    """A single machine as a paste of its own, on the poles there are."""
    with open(os.path.join(OUT, name + ".fkp"), "w") as f: f.write(f"fkp 3 {name}\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/x {AM} {x + 1},{y + 1} recipe={recipe}\n")
def spider_track(phases, step):
    """The spider's turns: sp.lua every STEP seconds from minute a to minute b, with what it loads when nothing is left to build."""
    out = []
    for a, b, load in phases:
        t = int(a * 60)
        while t < b * 60: out.append(f"[ at {t // 60}m{t % 60:02d}s, game --file sp.lua {load} ]"); t += step
    return "\n".join(out)
if __name__ == "__main__":
    for st in o.stages[4:]: print(st, o.write(st, split=PORT if st in ("op0", "op1") else None), dict(o.count([st])))
    for st in w.stages[1:]: w.write(st, split=PORT if st in ("boil", "power1") else None)
    [one_off(n, *q) for n, q in SINGLE.items()]
    o.show(14, -5, 45, 26); print(MELT)
    melt = "\n".join(f"  carry coal {5 if y < 6 else 8} in @{x},{y}" for x, y in MELT)
    PH = [(4.6, 9, "transport-belt=60 inserter=20 small-electric-pole=10"), (9, 16, "transport-belt=120 inserter=40 long-handed-inserter=20 stone-furnace=12"), (16, 32.1, "transport-belt=200 inserter=60 long-handed-inserter=40 stone-furnace=24 small-electric-pole=30 underground-belt=10 splitter=4")]
    spider = spider_track(PH, 10)
    open(os.path.join(HERE, "opening.plan"), "w").write("# written by opening.py from opening.in\n" + open(os.path.join(HERE, "opening.in")).read().replace("{SPIDER}", spider).replace("{MELT}", melt).replace("{REFUEL}", "\n".join(f"  carry coal 5 in @{x},{y} --name burner-mining-drill" for x, y in BURN)).replace("{BURN}", "\n".join(f"  carry coal 8 in @{x},{y} --name burner-mining-drill" for x, y in BURN)))
