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
o.begin("op0"); o.req(22, 11, stone=60); o.hand(23, 11, W, FAST); o.add(AM, 24, 10, 0, recipe="stone-furnace"); o.hand(27, 11, W); o.add("passive-provider-chest", 28, 11)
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
SINGLE = {"op_ec": (26, 5, C_), "op_lab": (31, -2, "lab"), "op_r25": (25, -2, "automation-science-pack"), "op_r28": (28, -2, "automation-science-pack"), "op_am": (31, -2, AM), "op_cable": (22, 5, "copper-cable"), "op_gear": (22, -2, G_), "op_kiln": (24, 10, "stone-furnace")}
for n, (x, y, r) in SINGLE.items():
    if o.free((x, y)): o.begin("ghost"); o.add(AM, x, y, 0, recipe=r)
o.stages = [s for s in o.stages if s != "ghost"]
# the kit's ore: furnaces in fours round a chest
o.begin("op_melt"); MELT = []
for i, ore in enumerate(["iron-ore"] * 4 + ["copper-ore"] * 2):
    x, y = 22 + 7 * (i % 2), 15 + 3 * (i // 2)
    o.add("stone-furnace", x, y); o.hand(x + 2, y, W); o.add("passive-provider-chest" if i not in (3, 5) else "storage-chest", x + 3, y); o.hand(x + 4, y, E); o.add("stone-furnace", x + 5, y); MELT += [(x + 1, y + 1, ore), (x + 6, y + 1, ore)]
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
    o.begin(st); o.poles()
# machines that go back on a bench they left
o.poles_done = True
PORT = lambda e: (e.x, e.y) == (8, 11) or e.stage in ("boil", "power1")      # until the boilers burn the port has a net of its own
def one_off(name, x, y, recipe):
    """A single machine as a paste of its own, on the poles there are."""
    with open(os.path.join(OUT, name + ".fkp"), "w") as f: f.write(f"fkp 3 {name}\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/x {AM} {x + 1},{y + 1} recipe={recipe}\n")
if __name__ == "__main__":
    for st in o.stages[4:]: print(st, o.write(st, split=PORT if st in ("op0", "op1") else None), dict(o.count([st])))
    for st in w.stages[1:]: w.write(st, split=PORT if st in ("boil", "power1") else None)
    [one_off(n, *q) for n, q in SINGLE.items()]
    o.show(14, -5, 45, 26); print(MELT)
    melt = "\n".join(f"  carry {ore} 50 in @{x},{y}\n  carry coal 4 in @{x},{y}" for x, y, ore in MELT)
    open(os.path.join(HERE, "opening.plan"), "w").write("# written by opening.py from opening.in\n" + open(os.path.join(HERE, "opening.in")).read().replace("{MELT}", melt).replace("{REFUEL}", "\n".join(f"  carry coal 5 in @{x},{y} --name burner-mining-drill" for x, y in BURN)).replace("{CUMELT}", "\n".join(f"  carry copper-ore 50 in @{x},{y}\n  carry coal 4 in @{x},{y}" for x, y, ore in MELT if ore == 'copper-ore')).replace("{BURN}", "\n".join(f"  carry coal 8 in @{x},{y} --name burner-mining-drill" for x, y in BURN)))
