"""arms.py: black packs on ring 1, and what they are made of: piercing rounds and grenades for the store, from which the feeder puts a few on the loop."""
from defence import *
def arms(w):
    r = w.r1; st = "arms"; P = dict(am="assembling-machine-2", chest="passive-provider-chest")
    r.inner("L", 15, "piercing-rounds-magazine", 200, st, **P); r.inner("L", 16, "grenade", 50, st, **P)
    r.back("U", 16, "military-science-pack", 40, st, am="assembling-machine-2")
    # piercing rounds only out of what the turrets leave: the store's magazines have to be over 300
    x = r.xc(15)
    for e in (w.at[x, 35], w.at[x, 33]): e.attrs.update(connect_to_logistic_network=True, logistic_condition=cond(("firearm-magazine", ">", 300)))
    # magazines on ring 4, which has the iron
    for row, k in (("U", 12), ("U", 13), ("L", 13)): w.r4.inner(row, k, "firearm-magazine", 900, "arms4", am="assembling-machine-2", chest="passive-provider-chest", inp="fast-inserter")
    es = []
    def reboard(x, y, items, neg=False):
        k = w.at[x, y]; assert k.name == "constant-combinator", (x, y, k.name); k.attrs["sections"] = board({i: (-n if neg else n) for i, n in items.items()}); es.append(k)
    M = "military-science-pack"
    reboard(11, 22, {**FEED1, "firearm-magazine": 10, "piercing-rounds-magazine": 10, "grenade": 10, "stone-wall": 20})
    reboard(10, 22, {**CEIL, "piercing-rounds-magazine": 40, "grenade": 40, "stone-wall": 50}, True)
    reboard(42, 37, {"steel-plate": 40, PACKS[0]: 25, PACKS[1]: 25, "stone-brick": 12, M: 25})
    reboard(85, 40, {**{p: 50 for p in PACKS}, M: 50})
    w.retune("boards2", es)

WESTNEST = [(x, y) for x in (-219, -216, -213) for y in range(46, 68, 3)]
def west_assault(w):
    """The two nests west of the iron: a port as near as the ground is ours, and a block of turrets with eighteen cells of reach put down before the nests' own."""
    N = "ironw"
    with w.stage("aw_port"): w.put("roboport", -167, 58)
    w.autopoles("aw_port", N, [w.at[-167, 58]])
    with w.stage("aw_guns"):
        for x, y in WESTNEST: w.put("gun-turret", x, y)
