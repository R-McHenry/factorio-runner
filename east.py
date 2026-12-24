"""east.py: the eastern works. A coal mine on a belt, a double iron smelter south of the labs, more copper, and circuits made by cable machines that hand straight to circuit machines."""
from works import *

def eastports(w):
    with w.stage("east0"):
        w.put("roboport", 27, 46); w.pole(24, 46, "main")
        for x, y in ((-12, 46), (-4, 46), (4, 46), (12, 46), (18, 46), (33, 48), (38, 46)): w.pole(x, y, "main")

def coalmine(w):
    N = "coal"; st = "coal2"
    mine(w, "coal", N, lambda u, v: (36 + u, 57 + v), [(st, (0, 1))], 60, "W")
    with w.stage(st):
        c = w.belt([(35, 57), (35, 57)]) if False else [w.put("transport-belt", 35, 57, "W")]; read_belt(c[0]); w.hang(c[0], "red", N); w.put("splitter", 34, 57, "W")
        w.belt([(33, 57), (33, 54)])[-1].d = "W"; w.ug(32, 54, "W", 2); w.belt([(29, 54), (28, 54), (28, 53)]); w.belt([(33, 58), (33, 60), (28, 60), (28, 61)])

def ironeast(w):
    N = "iron2"; st = "iron4"; at = lambda u, v: (28 - u, 52 + v)
    smelter(w, st, "iron-plate", "iron-ore", at, "W", "E", {10: [(st, 0, 16)], 0: [(st, 0, 16)]}, N, 300)
    with w.stage(st):
        for y in (52, 62): f = w.belt([(29, y), (28, y)]); read_belt(f[1]); w.hang(f[1], "red", N)
        p = w.belt([(-4, 57), (31, 57), (31, 44), (40, 44), (40, 15), (40, 14)]); read_belt(p[5]); w.hang(p[5], "red", N)
        p[-1].d = "E"
        # ore: line 3 to the upper feed, line 4 to the lower
        w.belt([(-6, 66), (-6, 64), (28, 64), (28, 63)]); w.belt([(-13, 66), (-13, 50), (28, 50), (28, 51)])
        w.pole(-7, 61, N) if False else None
        for x, y in ((-11, 61), (-5, 60)): w.pole(x, y, N)
    mine(w, "iron-ore", N, lambda u, v: (-13 + v, 67 + u), [(st, (0, 1))], 240, "N", )
    mine(w, "iron-ore", N, lambda u, v: (-6 + v, 67 + u), [(st, (0, 1))], 240, "N", )

def coppermore(w):
    """The copper smelter goes on north past its own outlet: the same feed, twelve more furnaces, their plates coming south to the same corner; and a second mining line."""
    N = "copper"; st = "copper3"; at = lambda u, v: (-32 + v, 41 - u)
    smelter(w, st, "copper-plate", "copper-ore", at, "N", "S", {0: [(st, 13, 22)]}, N, 250)
    with w.stage(st):
        w.belt([(-32, 16), (-32, 15)]); w.belt([(-27, -3), (-27, 15)])
    mine(w, "copper-ore", N, lambda u, v: (-36 - u, 29 + v), [(st, (0, 1, 2))], 160, "E", skip=((0, 2, -1), (0, 5, -1)))
    with w.stage(st):
        w.belt([(-35, 29), (-35, 35)])                                    # the second line joins the first at the smelter's foot

def coppertrunk(w):
    """Half the copper goes east along y 21, past the kit, to the circuit works."""
    with w.stage("cutrunk"):
        e = w.at.pop((-23, 16)); del w.ents[e.key]                        # the splitter stands where a trunk tile stood
        w.put("splitter", -23, 16, "E")
        w.belt([(-22, 15), (-20, 15), (-20, 21), (38, 21)]); w.ug(39, 21, "E", 2)

def circuits(w, n=6):
    N, st = "circ", "circuits"
    X, Y = 46, 4
    w.r1.gate(35, 30, "W", "electronic-circuit", 120, st)
    with w.stage(st):
        # copper: a branch of the trunk, along y 21, under the iron's way, north to the cable row
        w.belt([(42, 21), (42, 4), (X + 3 * n - 1, 4)])
        w.ug(41, 14, "E", 2); w.belt([(44, 14), (X + 3 * n - 1, 14)])
        o = w.belt([(X + 3 * n - 1, 15), (46, 15)]); read_belt(o[2]); w.hang(o[2], "red", N); w.put("splitter", 45, 15, "W")
        w.put("transport-belt", 44, 15, "W"); w.ug(43, 15, "W", 4); w.belt([(38, 15), (38, 19)]); w.ug(38, 20, "S", 2); w.belt([(38, 23), (38, 30), (36, 30)])
        w.pole(X + 3 * n, 9, N); w.pole(X + 3 * n, 13, N)
        for x, y in ((37, 8), (44, 8)): w.pole(x, y, "main")
        for k in range(n):
            x = X + 1 + 3 * k; c = dict(on=("electronic-circuit", "<", 90), wire="red:" + N)
            w.put("fast-inserter", x, Y + 1, "N"); w.put("assembling-machine-1", x, Y + 3, recipe="copper-cable", **c)
            w.put("fast-inserter", x, Y + 5, "N"); w.put("inserter", x + 1, Y + 5, "N"); w.put("assembling-machine-1", x, Y + 7, recipe="electronic-circuit", **c)
            w.put("fast-inserter", x - 1, Y + 9, "S"); w.put("long-handed-inserter", x + 1, Y + 9, "N")
            if k % 2 == 0:
                for y in (Y + 1, Y + 5, Y + 9): w.pole(x + (1 if y != Y + 5 else -1), y, N) if y != Y + 9 else w.pole(x, y, N)

def recap(w):
    """The copper feed is twice as long now: its coal and ore gates with it."""
    es = w.gates("copper", "coal") + w.gates("copper", "copper-ore")
    for e in es: e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=165)
    w.retune("copper_caps", es)

def east():
    w = all_(); eastports(w); coalmine(w); ironeast(w); coppermore(w); coppertrunk(w); circuits(w); return w

if __name__ == "__main__":
    w = east(); w.write(); recap(w); fasthands(w)
    for s in ("east0", "coal2", "iron4", "copper3", "cutrunk", "circuits"): print(s, w.bill(s))
