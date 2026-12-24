"""works.py: the second growth of ring 1, and what follows it."""
from steel import *

def ring1b(w):
    r = w.r1
    for k, i, n in [(8, "iron-gear-wheel", 70), (9, "iron-gear-wheel", 70), (10, "iron-gear-wheel", 70), (11, "inserter", 20), (12, "copper-cable", 110), (13, "electronic-circuit", 80)]: r.outer("B", k, i, n, "ring_e")
    for row, k, i, n in [("U", 6, "decider-combinator", 10), ("L", 6, "arithmetic-combinator", 10), ("U", 7, "constant-combinator", 5), ("L", 7, "pipe-to-ground", 40),
                         ("U", 8, "small-lamp", 20), ("L", 8, "radar", 3)]: r.inner(row, k, i, n, "mall_c")
    r.inner("U", 2, "stone-furnace", 50, "mall_c")
    r.inner("U", 10, "iron-stick", 200, "mall_c")
    r.inner("L", 9, "fast-inserter", 60, "mall_c", chest="active-provider-chest")
    r.inner("U", 9, "medium-electric-pole", 100, "mall_d")
    r.outer("T", 13, "logistic-science-pack", 40, "green") if (r.xc(13), 23) not in w.at else None

def mall_oil(w):
    r = w.r1
    for row, k, i, n, st in [("U", 11, "pumpjack", 3, "mall_e"), ("L", 11, "chemical-plant", 6, "mall_f"), ("U", 12, "oil-refinery", 3, "mall_f"), ("L", 12, "assembling-machine-2", 40, "mall_e"),
                             ("U", 13, "steel-furnace", 50, "mall_e"), ("L", 13, "storage-tank", 3, "mall_e"), ("U", 14, "stone-wall", 100, "mall_e"), ("L", 14, "big-electric-pole", 20, "mall_e")]: r.inner(row, k, i, n, st, chest="passive-provider-chest" if k == 12 else "storage-chest")

CEIL = {"assembling-machine-1": 10, "iron-plate": 260, "copper-plate": 190, "steel-plate": 80, "stone-brick": 50, "stone": 50, "coal": 40, "iron-stick": 60, "iron-gear-wheel": 110, "copper-cable": 160, "electronic-circuit": 150, "transport-belt": 40, "inserter": 40,
        "automation-science-pack": 70, "logistic-science-pack": 70, "chemical-science-pack": 70, "military-science-pack": 70, "pipe": 50, "plastic-bar": 60, "advanced-circuit": 60, "sulfur": 50, "engine-unit": 50, "firearm-magazine": 60, "battery": 50, "processing-unit": 50, "production-science-pack": 70, "utility-science-pack": 70, "space-science-pack": 70}
def purge(w, st, net, x, y, kx, ky, ceil=CEIL):
    """The loop's immune system: a hand at x, y whose filter is what the loop holds minus the ceiling, so it takes out what is too much and anything that is on no list."""
    with w.stage(st):
        h = w.put("inserter", x, y, "S", circuit_set_filters=True, use_filters=True, on=("signal-anything", ">", 0), wire="red:" + net); w.put("passive-provider-chest", x, y - 1)
        k = w.put("constant-combinator", kx, ky, sections=board({i: -n for i, n in ceil.items()})); w.link(k, h, "green")

def fasthands(w):
    """The makers of cable and circuits on the loop want more than one item a second in their hands."""
    r = w.r1; es = []
    for row, k in (("T", 1), ("T", 2), ("T", 3), ("T", 4), ("B", 12), ("B", 13)):
        for dx in (-1, 1):
            e = w.at[r.xc(k) + dx, 25 if row == "T" else 39]; e.name = "fast-inserter"; es.append(e)
    w.retune("fasthands", es)

def all_():
    w = World(G); kit(w); benches(w); ports(w); pits(w); iron(w); copper(w); ring1(w); steelworks(w); kilns(w); feeder(w, "feed1", 9, 24, "ring", FEED1); ring1b(w); mall_oil(w); purge(w, "purge", "ring", 10, 25, 10, 22)
    return w

if __name__ == "__main__":
    w = all_(); w.write(); fasthands(w)
    for s in ("ring_e", "mall_c", "mall_d"): print(s, w.bill(s))
