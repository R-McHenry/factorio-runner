"""The first minutes: three kit assemblers on the head of the mall, benches whose recipe the plan changes, ore smelted beside the kit.
Drawn over the stages of design.py it stands on; the benches (T25, T28) are where the mall's second and third gear machines come later."""
import design as D
from lib import *
w = D.w
first = "kit power1 port1 mall0 mall1 coal1 trunk1 iron2 plate2 power2 coal2 trunk2 copper2 platecu2 mall2 mall3 mall4 port3".split(); w.stages = first + [s for s in w.stages if s not in first]
for st in w.stages[1:]: w.begin(st); w.poles()
o = World(); o.blocked = set(w.blocked); o.stages = ["kit", "power1", "mall1"]
def take(stage, f=lambda e: True):
    for e in w.ents:
        if e.stage == stage and f(e): o.begin(stage); o.add(e.name, e.x, e.y, e.d, **e.attrs)
take("kit"); take("power1"); take("mall1", lambda e: e.name in SUPPLY)
later = {c for e in w.ents if e.stage in ("plate2", "platecu2", "iron2", "trunk1", "coal1") for c in e.cells()}
o.nopole = later | {(x, y) for x in range(20, 60) for y in range(-4, 10)}
# the head of the mall: plates from two requesters until the smelters' belts arrive
o.begin("op1")
for x in range(21, 37): o.add("transport-belt", x, 2, E)
for x in range(22, 37): o.add("transport-belt", x, 3, E)
o.req(21, 0, iron_plate=60); o.hand(21, 1, N, FAST := "fast-inserter"); o.req(21, 4, copper_plate=60); o.hand(21, 3, S, FAST)
LONG = "long-handed-inserter"; AM = "assembling-machine-1"; G_, C_, F_, U_ = D.G_, D.C_, D.F_, D.U_
o.add(AM, 22, -2, 0, recipe="iron-gear-wheel"); o.hand(22, 1, S, FAST, filt=F_); o.hand(23, 1, N, LONG)
o.add(AM, 22, 5, 0, recipe="copper-cable"); o.hand(22, 4, N, LONG, filt=U_); [o.hand(25, y, W) for y in (5, 6)]
o.hand(26, 4, N, LONG, filt=F_); o.hand(27, 4, S, FAST)
o.add("medium-electric-pole", 31, 4)
o.req(22, 11, stone=60); o.hand(23, 11, W, FAST); o.add(AM, 24, 10, 0, recipe="stone-furnace"); o.hand(27, 11, W); o.add("passive-provider-chest", 28, 11)
# T25 and T34 build (labs, assemblers, drills: gears, circuits, iron), T28 and T31 make red packs (copper, gears)
for x in (25, 34): o.hand(x, 1, S, FAST, filt=F_); o.hand(x + 1, 1, S, LONG, filt=(G_, C_)); o.hand(x + 2, 1, S, LONG, filt=(G_, C_))
for x in (28, 31): o.hand(x, 1, S, filt=U_); o.hand(x + 1, 1, S, LONG, filt=G_)
for x in (25, 28, 31, 34): o.hand(x + 1, -3, S); o.add("passive-provider-chest", x + 1, -4)
def one(name, x, y, recipe): o.begin(name); o.add(AM, x, y, 0, recipe=recipe)
one("op_ec", 26, 5, C_); one("op_t25", 25, -2, "lab"); one("op_t28", 28, -2, "automation-science-pack"); one("op_t31", 31, -2, "automation-science-pack"); one("op_t34", 34, -2, "electric-mining-drill")
# the kit's ore: furnaces in fours round a chest
o.begin("op_melt"); MELT = []
for i, ore in enumerate(["iron-ore"] * 4 + ["copper-ore"] * 2):
    x, y = 23 + 7 * (i % 2), 15 + 3 * (i // 2)
    o.add("stone-furnace", x, y); o.hand(x + 2, y, W); o.add("passive-provider-chest" if i < 3 else "storage-chest", x + 3, y); o.hand(x + 4, y, E); o.add("stone-furnace", x + 5, y); MELT += [(x + 1, y + 1, ore), (x + 6, y + 1, ore)]
o.begin("op_labs"); o.req(35, 12, automation_science_pack=6)
o.hand(34, 12, E); o.add("lab", 31, 11); o.hand(36, 12, W); o.add("lab", 37, 11)
for st in o.stages[3:]: o.begin(st); o.poles()
# machines that go back on a bench they left
o.poles_done = True
def one_off(name, x, y, recipe):
    """A single machine as a paste of its own, on the poles there are."""
    with open(os.path.join(OUT, name + ".fkp"), "w") as f: f.write(f"fkp 3 {name}\ninst s module origin 0,0 rot 0 box -300,-300,300,300\ne s/x {AM} {x + 1},{y + 1} recipe={recipe}\n")
if __name__ == "__main__":
    for st in o.stages[3:]: print(st, o.write(st), dict(o.count([st])))
    for st in w.stages[1:]: w.write(st)
    one_off("op_b25", 25, -2, "assembling-machine-1"); one_off("op_cable", 22, 5, "copper-cable"); one_off("op_kiln", 24, 10, "stone-furnace")
    o.show(14, -5, 45, 26); print(MELT)
    with open(os.path.join(HERE, "opening.plan"), "w") as f:
        f.write("# written by opening.py\n")
        P = lambda s: f.write(s + "\n")
        P("from start"); P("[ pw: paste out/power1.fkp @0,0 ghosts\n  carry uranium-fuel-cell 50 in @-12,-14\n]")
        P("""[ op: paste out/op1.fkp @0,0 ghosts
  when built op and built pw
  # until the reactor is warm the benches have the solar panels to themselves; the port lives on what it holds
  cut @8,11 medium-electric-pole @10,14 medium-electric-pole copper
  at 3m
  wire @8,11 medium-electric-pole @10,14 medium-electric-pole copper
]""")
        P("[ when made stone-furnace >= 6\n  paste out/op_melt.fkp @0,0 ghosts")
        for x, y, ore in MELT: P(f"  carry {ore} 50 in @{x},{y}\n  carry coal 4 in @{x},{y}")
        P("]")
        P("""[ when made stone-furnace >= 12
  decon 24,10,26,12
  paste out/op_ec.fkp @0,0 ghosts
  when made electronic-circuit >= 27 and made iron-gear-wheel >= 21
  decon 22,5,24,7                       # the cable machine goes to the bench that builds
  decon 26,5,28,7                       # and the circuits' to red packs, once there is a lab
  l: paste out/op_t25.fkp @0,0 ghosts
  carry transport-belt 8 in @26,-1
  paste out/op_labs.fkp @0,0 ghosts
  when made lab >= 1
  paste out/op_t28.fkp @0,0 ghosts
  when made lab >= 2
  decon 25,-2,27,0
  paste out/op_t31.fkp @0,0 ghosts
  research automation electric-mining-drill logistics
  when research automation
  decon 31,-2,33,0
  paste out/op_b25.fkp @0,0 ghosts
  when made assembling-machine-1 >= 1
  paste out/op_cable.fkp @0,0 ghosts
  when made assembling-machine-1 >= 2
  paste out/op_ec.fkp @0,0 ghosts
  when made assembling-machine-1 >= 3
  paste out/op_t34.fkp @0,0 ghosts
  when made assembling-machine-1 >= 4
  paste out/op_kiln.fkp @0,0 ghosts
  when made assembling-machine-1 >= 5
  paste out/op_t31.fkp @0,0 ghosts
  when research electric-mining-drill
  recipe @26,-1 assembling-machine-1 electric-mining-drill
]
[ at 3m
  at +20s
  port1: paste out/port1.fkp @0,0 ghosts
  paste out/trunk1.fkp @0,0 ghosts
  when built port1
  paste out/iron2.fkp @0,0 ghosts
  paste out/coal1.fkp @0,0 ghosts
  paste out/plate2.fkp @0,0 ghosts
]
end 12m""")
