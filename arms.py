"""arms.py: black packs on ring 1, and what they are made of: piercing rounds and grenades for the store, from which the feeder puts a few on the loop."""
from defence import *
def arms(w):
    r = w.r1; st = "arms"; P = dict(am="assembling-machine-2", chest="passive-provider-chest")
    r.inner("L", 15, "piercing-rounds-magazine", 400, st, **P); r.inner("L", 16, "grenade", 50, st, **P)
    r.back("U", 16, "military-science-pack", 40, st, am="assembling-machine-2")
    es = []
    def reboard(x, y, items, neg=False):
        k = w.at[x, y]; assert k.name == "constant-combinator", (x, y, k.name); k.attrs["sections"] = board({i: (-n if neg else n) for i, n in items.items()}); es.append(k)
    M = "military-science-pack"
    reboard(11, 22, {**FEED1, "firearm-magazine": 10, "piercing-rounds-magazine": 10, "grenade": 10, "stone-wall": 20})
    reboard(10, 22, {**CEIL, "piercing-rounds-magazine": 40, "grenade": 40, "stone-wall": 50}, True)
    reboard(42, 37, {"steel-plate": 40, PACKS[0]: 25, PACKS[1]: 25, "stone-brick": 12, M: 25})
    reboard(85, 40, {**{p: 50 for p in PACKS}, M: 50})
    w.retune("boards2", es)
if __name__ == "__main__":
    w = all_metal(); ironwest(w); guard2(w, "guardn", NORTH); guard2(w, "guardw", WEST); arms(w); w.write(only=["arms"]); print(w.bill("arms"))
