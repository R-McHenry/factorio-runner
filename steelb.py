"""steelb.py: the second steelworks, south of the labs: ore to plate to steel from hand to hand, twenty-four pairs, on the eastern ore; and what that asks of the eastern field."""
from north_cu import *
def steelb(w, n=24):
    N, st = "steelb", "steelb"; X = 42
    with w.stage(st):
        # ore: half of the trunk turns off
        for x in (39,): e = w.at.pop((x, 64)); del w.ents[e.key]
        w.put("splitter", 39, 64, "W"); w.belt([(38, 65), (38, 70)]); ore = w.put("transport-belt", 38, 71, "S", on=("iron-ore", "<", 190), wire="red:" + N)
        # coal: off the southern branch of the mine's belt, under the trunk, to both belts' other lane
        for y in (59,): e = w.at.pop((33, y)); del w.ents[e.key]
        w.put("splitter", 33, 59, "S"); w.belt([(34, 60), (34, 62)]); w.ug(34, 63, "S", 3); w.belt([(34, 67), (34, 69)]); w.put("splitter", 34, 70, "S")
        w.belt([(35, 71), (35, 74), (39, 74)]); c1 = w.at[39, 74]; c1.d = "N"; w.put("transport-belt", 39, 73, "N", on=("coal", "<", 190), wire="red:" + N)
        w.belt([(34, 71), (34, 78), (39, 78)]); w.at[39, 78].d = "S"; w.put("transport-belt", 39, 79, "S", on=("coal", "<", 190), wire="green:" + N)
        f = w.belt([(37, 72), (X + 2 * n, 72)]); read_belt(f[5]); w.hang(f[5], "red", N)
        z = w.belt([(38, 80), (X + 2 * n + 2, 80)]); read_belt(z[5]); w.hang(z[5], "green", N)
        w.pole(36, 61, N); w.pole(36, 67, N); w.pole(40, 73, N); w.pole(40, 79, N)
        for k in range(n):
            x = X + 1 + 2 * k; c = dict(on=("steel-plate", "<", 150), wire="green:" + N)
            w.put("inserter", x, 73, "N"); w.put("steel-furnace", x, 75, **c); w.put("inserter", x, 76, "N"); w.put("steel-furnace", x, 78, **c); w.put("inserter", x, 79, "N"); w.put("inserter", x - 1, 79, "S", on=("coal", ">", 0), wire="green:" + N)
            if k % 3 == 1: w.pole(x - 1, 73, N); w.pole(x - 1, 76, N)
        ex = X + 2 * n + 3
        w.put("splitter", ex, 80, "E", filter="coal", output_priority="left"); w.put("transport-belt", ex + 1, 79, "E")
    with w.stage("steelb_out"):
        trail(w, (ex + 1, 80), (91, 34), "W", start="E", box=(88, 30, 118, 90))
    w.r2.gate(90, 34, "W", "steel-plate", 60, "steelb_out")
    w.autopoles(st, N, [e for e in w.ents.values() if e.stage == st])
def farmore(w):
    N, st = "irone", "far_mine2"
    mine(w, "iron-ore", N, lambda u, v: (274 + u, -65 + v), [(st, (0, 1, 2, 3))], 260, "W", skip=((0, 2, -1),))
    with w.stage(st): w.belt([(273, -65), (273, -59)])
def all_steelb():
    w = all_packs(); far(w); guard2(w, "far_guard", EAST); northcopper(w); guard2(w, "ncu_guard", NCU); farmore(w); steelb(w); return w
if __name__ == "__main__":
    w = all_steelb(); w.write(only=["steelb", "steelb_out", "far_mine2"])
    for s in ("steelb", "steelb_out", "far_mine2"): print(s, w.bill(s))
