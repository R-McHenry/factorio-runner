"""works.py: the second growth of ring 1, and what follows it."""
from steel import *

def ring1b(w):
    r = w.r1
    for k, i, n in [(8, "iron-gear-wheel", 70), (9, "iron-gear-wheel", 70), (10, "iron-gear-wheel", 70), (11, "inserter", 20), (12, "copper-cable", 110), (13, "electronic-circuit", 80)]: r.outer("B", k, i, n, "ring_e")
    for row, k, i, n in [("U", 6, "decider-combinator", 10), ("L", 6, "arithmetic-combinator", 10), ("U", 7, "constant-combinator", 5), ("L", 7, "pipe-to-ground", 40),
                         ("U", 8, "small-lamp", 20), ("L", 8, "radar", 3)]: r.inner(row, k, i, n, "mall_c")
    r.inner("U", 10, "iron-stick", 200, "mall_c")
    r.inner("U", 9, "medium-electric-pole", 100, "mall_d"); r.inner("L", 9, "fast-inserter", 60, "mall_c")
    r.outer("T", 13, "logistic-science-pack", 40, "green") if (r.xc(13), 23) not in w.at else None

def all_():
    w = World(G); kit(w); benches(w); ports(w); pits(w); iron(w); copper(w); ring1(w); steelworks(w); kilns(w); feeder(w, "feed1", 9, 24, "ring", FEED1); ring1b(w)
    return w

if __name__ == "__main__":
    w = all_(); w.write()
    for s in ("ring_e", "mall_c", "mall_d"): print(s, w.bill(s))
