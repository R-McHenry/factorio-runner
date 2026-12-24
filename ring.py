"""ring.py: the measured loop. One belt read whole; whoever puts an item on it stops at that item's setpoint, and whoever makes something for the store
stops at the store's. Slots stand every 3 cells: T above the loop, B below it (makers for the loop, labs), U and L inside it (makers for the store)."""
from growth import *

class Ring:
    def __init__(s, w, y0, net, n=17, st="ring_a", tier="transport-belt", x0=-20):
        s.X0 = x0; s.w, s.y0, s.net, s.n, s.x1 = w, y0, net, n, s.X0 + 3 * n + 3
        with w.stage(st):
            b = w.belt([(s.X0, y0), (s.x1, y0), (s.x1, y0 + 12), (s.X0, y0 + 12), (s.X0, y0 + 1)], tier)
            b[-1].d = "N"; read_belt(b[2]); w.hang(b[2], "red", net)
            for y in (y0 + 1, y0 + 6, y0 + 11):
                for k in range(0, n + 1, 2): w.pole(s.xc(k) - 1, y, net)
    def xc(s, k): return s.X0 + 3 + 3 * k
    def outer(s, row, k, recipe, n, st, am="assembling-machine-1", item=None, inp="inserter", out="inserter", also=None):
        """A maker for the loop: it runs while the loop holds fewer than n."""
        w, x = s.w, s.xc(k); t = row == "T"; y = s.y0 - 3 if t else s.y0 + 15; h = s.y0 - 1 if t else s.y0 + 13; i = item or recipe
        with w.stage(st):
            m = w.put(am, x, y, recipe=recipe, on=(i, "<", n), wire="red:" + s.net)
            w.put(inp, x - 1, h, "S" if t else "N"); w.put(out, x + 1, h, "N" if t else "S", on=(i, "<", n), wire="red:" + s.net)
        return m
    def inner(s, row, k, recipe, n, st, am="assembling-machine-1", chest="storage-chest", chain=False, inp="inserter", item=None):
        """A maker for the store: it runs while the robots' network holds fewer than n. `chain`: it also takes what the chest of its column holds, and puts out beside it."""
        w, x = s.w, s.xc(k); u = row == "U"; y = s.y0 + (3 if u else 9); i = item or recipe; a, b = ("N", "S") if u else ("S", "N")
        with w.stage(st):
            c = dict(on=(i, "<", n), wire="green:ring") if s.net == "ring" else dict(logi=(i, "<", n))       # only ring 1's poles carry the store's ledger; the others ask the robots' network itself
            m = w.put(am, x, y, recipe=recipe, **c)
            w.put(inp, x, s.y0 + (1 if u else 11), a); ox = x + 1 if chain else x
            w.put("inserter", ox, s.y0 + (5 if u else 7), a, **c)
            if (ox, s.y0 + 6) not in w.at: w.put(chest, ox, s.y0 + 6)
            if chain: w.put("inserter", x, s.y0 + (5 if u else 7), b)
        return m
    def back(s, row, k, recipe, n, st, am="assembling-machine-1", inp="inserter", out="inserter"):
        """An inside machine that makes for the loop: both hands on the loop's side."""
        w, x = s.w, s.xc(k); u = row == "U"; h = s.y0 + (1 if u else 11); c = dict(on=(recipe, "<", n), wire="red:" + s.net)
        with w.stage(st):
            w.put(am, x, s.y0 + (3 if u else 9), recipe=recipe, **c); w.put(inp, x, h, "N" if u else "S"); w.put(out, x + 1, h, "S" if u else "N", **c)
    def tap(s, k, item, n, st, chest="storage-chest"):
        """A hand that takes one item off the loop into the store, up to n there."""
        w, x = s.w, s.xc(k)
        with w.stage(st):
            w.put("inserter", x, s.y0 + 11, "S", use_filters=True, filters=[{"index": 1, "name": item, "quality": "normal", "comparator": "="}], logi=(item, "<", n)); w.put(chest, x, s.y0 + 10)
    def lab(s, row, k, st, gate=("automation-science-pack", ">", 2)):
        w, x = s.w, s.xc(k); t = row == "T"
        with w.stage(st):
            w.put("lab", x, s.y0 - 3 if t else s.y0 + 15); w.put("inserter", x, s.y0 - 1 if t else s.y0 + 13, "S" if t else "N", on=gate, wire="red:" + s.net)
    def gate(s, x, y, d, item, n, st, tier="transport-belt"):
        """The last tile of a trunk: it moves while the loop holds fewer than n of what it brings."""
        with s.w.stage(st): return s.w.put(tier, x, y, d, on=(item, "<", n), wire="red:" + s.net)

def ring1(w):
    r = Ring(w, 26, "ring"); w.r1 = r
    with w.stage("ring_a"):
        w.pole(10, 23, "ring"); w.put("roboport", 8, 8, read_items_mode=1, read_robot_stats=False, wire="green:ring")
    r.gate(-21, 36, "E", "iron-plate", 200, "ring_a"); r.gate(-21, 30, "E", "copper-plate", 130, "ring_a")
    T = ["iron-gear-wheel", "copper-cable", "electronic-circuit", "copper-cable", "electronic-circuit", "iron-gear-wheel", "transport-belt", "inserter", "automation-science-pack", None] + ["automation-science-pack"] * 3
    N = {"iron-gear-wheel": 70, "copper-cable": 110, "electronic-circuit": 80, "transport-belt": 20, "inserter": 20, "automation-science-pack": 40, "logistic-science-pack": 40}
    for k, i in enumerate(T):
        if i: r.outer("T", k, i, N[i], "ring_b" if k < 6 else "ring_d")
    M = [("U", 0, "assembling-machine-1", 12), ("L", 0, "electric-mining-drill", 12), ("U", 1, "transport-belt", 200), ("L", 1, "inserter", 100)]
    for row, k, i, n in M: r.inner(row, k, i, n, "ring_c")
    for row, k, i, n in [("U", 2, "stone-furnace", 0), ("L", 2, "lab", 0)][1:]: r.inner(row, k, i, 10, "ring_c")
    for k in range(4): r.lab("B", k, "labs_a")
    for k in range(13, 17): r.outer("T", k, "logistic-science-pack", 40, "green")
    for k in range(14, 17): r.outer("B", k, "logistic-science-pack", 40, "green")
    for row, k, i, n in [("U", 3, "underground-belt", 40), ("L", 3, "splitter", 20), ("U", 4, "long-handed-inserter", 40), ("L", 4, "gun-turret", 40), ("U", 5, "firearm-magazine", 300), ("L", 5, "pipe", 100)]: r.inner(row, k, i, n, "mall_b")
    for k in range(4, 8): r.lab("B", k, "labs_b")
    return r

def all_():
    w = grown(); ring1(w); return w

if __name__ == "__main__":
    w = all_(); w.write()
    for s in w.stages:
        if s[0] != "=": print(s, w.bill(s))
