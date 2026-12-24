"""Stage 7a: turrets, rounds, rail and cars for the way east."""
from s6_first_trains import *
WANT = {"iron-gear-wheel": 200, "electronic-circuit": 200, "copper-cable": 200, "gun-turret": 44, "firearm-magazine": 700, "rail": 640, "rail-signal": 34, "rail-chain-signal": 10, "transport-belt": 700, "inserter": 160, "fast-inserter": 60,
        "electric-mining-drill": 33, "stone-furnace": 48, "steel-chest": 36, "big-electric-pole": 24, "medium-electric-pole": 60, "arithmetic-combinator": 9, "decider-combinator": 4, "constant-combinator": 1, "radar": 4, "train-stop": 3,
        "locomotive": 2, "cargo-wagon": 4, "splitter": 6, "underground-belt": 10, "fast-underground-belt": 4, "pipe": 200, "pipe-to-ground": 20, "chemical-plant": 0}
def bricks():
    """Two pits on the stone field: a drill drops into a furnace, a hand puts the bricks in a chest. Coal comes by order."""
    S = Sheet2()
    for x, y in ((57, -15), (61, -14)): S.tile("electric-mining-drill", x, y, 8); S.tile("stone-furnace", x + 1, y + 3); S.tile("inserter", x + 1, y + 5, 0); S.tile("storage-chest", x + 1, y + 6)
    return S
def homecopper():
    """The copper plates by belt to the bench yard: the row now runs west, then north past the mine."""
    S = Sheet2(); S.belt((-13, 55), (-38, 55), (-38, 38)); S._one("transport-belt", -38, 55, 0)
    S.tile("underground-belt", -38, 37, 0, type="input"); S.tile("underground-belt", -38, 35, 0, type="output")
    S.belt((-38, 34), (-38, 24), (-22, 24), (-22, 13), (-20, 13)); S.tile("fast-inserter", -21, 15, 12); S.tile("fast-inserter", -20, 14, 0); S.tile("storage-chest", -20, 15)
    p = S.tile(MP, -21, 17); link(S, -15, 16, p); return S
def main(r):
    r.decon(-12, 55, -12, 57, ["transport-belt", "fast-inserter", "storage-chest"]); r.decon(-36, 55, -13, 55, ["transport-belt"]); r.go(40 * SEC)
    r.lay(homecopper(), "copper to the yard"); r.built("copper to the yard", limit=10 * MIN)
    r.decon(-16, 17, -10, 19, BP)                              # bench 6 gives its requester chest to the oil works
    r.lay(bricks(), "brick pits"); r.built("brick pits", limit=3 * MIN)
    r.carry(58, -12, "coal", 50, "stone-furnace"); r.carry(62, -11, "coal", 50, "stone-furnace")
    w = Workshop(r, benches(r), WANT); w.benches.remove(6)
        w.until(lambda: all(r.stock(k) >= n for k, n in (("oil-refinery", 2), ("pumpjack", 3), ("chemical-plant", 2), ("pipe-to-ground", 16))), "oil machines", limit=60 * MIN) if False else None
    r.paste("out/oil.fkp"); r.agenda = "oil-processing plastics sulfur-processing advanced-circuit chemical-science-pack battery flammables modules speed-module productivity-module bulk-inserter inserter-capacity-bonus-1 explosives".split()
    w.until(lambda: not {k for k in w.needs() if k in w.on}, "parts for the way east", limit=170 * MIN); r.save("s7a"); r.say({k: v for k, v in r.stock().items() if v > 0})
if __name__ == "__main__":
    r = Run(); r.load("s6"); main(r)
