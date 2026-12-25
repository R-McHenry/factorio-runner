"""Ring 1, "core": copper field to iron field. Ore, coal, stone, plates, gears, cable, circuits, red and green science, the first mall."""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from sushi import *
GUARD = "--guard" in sys.argv
L = Lay(); stands(L, OUT + "/plant.fkp"); R = Ring(L, "core"); R.quick = () if "--opening" in sys.argv else ("automation-science-pack", "logistic-science-pack")
N, E, S, W = (0, -1), (1, 0), (0, 1), (-1, 0)
XW, XE, YT, YU, YL, XR = -40, -34, 22, 72, 78, -7
R.run([(XW, YT), (XE, YT), (XE, YU), (XR, YU), (XR, YL), (XW, YL)], reader=(XW, 60))
eo = ((XE, 0), S, E); ei = ((XE, 0), S, W); wo = ((XW, 0), S, W); wi = ((XW, 0), S, E)       # sides of the two long runs, u = y
uo = ((0, YU), E, N); ui = ((0, YU), E, S); lo = ((0, YL), E, S); li = ((0, YL), E, N); to = ((0, YT), E, N)
# poles: a row every seven cells, three across
for y in range(26, 69, 7): R.pole(XE + 3, y); R.pole(XE - 3, y); R.pole(XW - 3, y)
R.pole(-43, 75)
for x in (-34, -27, -20, -13, -6): R.pole(x, 75); R.pole(x, YU - 2) if x > -34 else None; R.pole(x, YL + 2)
R.pole(-37, 19); R.pole(-37,14)
# drills
for y in () if "--late" in sys.argv else (28, 31, 35, 38): R.drill(wo, y, "copper-ore", 80)
if "--late" in sys.argv:        # hour 64: those are dug out; a strip of 5k between this ring and the blue one, out of their reach, goes straight onto the blue ring
    for y in (25, 30, 33): L.put("electric-mining-drill", -55, y, "W", tag="core.strip")
for a in (-27, -20, -13):
    for x in (a + 2, a + 5): R.drill(uo, x, "iron-ore", 70 if "--late" in sys.argv else 180, tag="drills" if a > -27 else "drills0"); R.drill(lo, x, "iron-ore", 70 if "--late" in sys.argv else 180, tag="drills2")
R.drill(uo, -29, "iron-ore", 70 if "--late" in sys.argv else 180, tag="drills0"); R.drill(lo, -29, "iron-ore", 70 if "--late" in sys.argv else 180, tag="drills2"); R.drill(lo, -32, "iron-ore", 70 if "--late" in sys.argv else 180, tag="drills2")
# furnaces: iron on the way north, copper and brick after the copper drills
for p in (47, 54, 61, 68):
    for u in (p - 2, p + 1): R.furnace(wo, u, *(("iron-ore", "iron-plate", 130) if u > 52 or "--opening" in sys.argv else ("iron-plate", "steel-plate", 40)), kind="fast-inserter" if p > 57 else "inserter")
for p in (47, 54, 61):
    R.furnace(wo, p + 3, *(("iron-ore", "iron-plate", 130) if p > 47 or "--opening" in sys.argv else ("iron-plate", "steel-plate", 40)))
for p in (26, 33):
    for u in (p - 2, p + 1): R.furnace(eo, u, "copper-ore", "copper-plate", 110)
R.furnace(eo, 29, "stone", "stone-brick", 20)
# inside: parts and science
i_ = [24, 28, 31, 35, 38, 42, 45, 49, 52, 56, 59, 63, 66]
def inside(u, rec, lim, **k): R.asm(ei, u, rec, limit=lim, **k)
inside(28, "copper-cable", 90); inside(31, "electronic-circuit", 60, second=True); inside(42, "electronic-circuit", 60, second=True, tag="circuit2")
if "--late" not in sys.argv: inside(35, "iron-gear-wheel", 80, kind="fast-inserter", second=True); inside(38, "copper-cable", 90, tag="cable2")
else:        # hour 67: seven thousand copper ore lay under these two machines
    for y in (35, 38): L.put("electric-mining-drill", -38, y, "W", tag="core.strip")
    L.put("electric-mining-drill", -49, 24, "W", tag="core.strip")
inside(45, "automation-science-pack", 34); inside(49, "automation-science-pack", 34, tag="red2"); inside(52, "automation-science-pack", 34, tag="red3")
inside(56, "logistic-science-pack", 34, tag="green1"); inside(59, "logistic-science-pack", 34, tag="green2"); inside(63, "logistic-science-pack", 34, tag="green3"); inside(66, "logistic-science-pack", 34, tag="green4"); inside(24, "iron-gear-wheel", 80, tag="gear2", kind="fast-inserter", second=True)
# outside, east: the first mall, its goods on a mixed belt to two chests
def mall(u, rec, stock, ring=None, **k): R.asm(eo, u, rec, limit=ring, stock=stock, **k)
mall(63, *(("lab", 10) if "--opening" in sys.argv else ("radar", 6)), second=True); mall(59, "stone-furnace", 90) if "--opening" in sys.argv else mall(59, "steel-furnace", 40, second=True); mall(56, "assembling-machine-1", 12, second=True); mall(52, "transport-belt", 200, ring=14, second=True, kind="fast-inserter")
mall(49, "inserter", 60, ring=14, second=True); mall(45, "electric-mining-drill", 12, second=True); mall(42, "medium-electric-pole", 100, second=True); mall(38, "fast-inserter", 60, second=True)
GX = XE + 6
R.asm(wo, 43, "iron-stick", limit=24)
for p in (-27, -20, -13) if "--opening" not in sys.argv else ():
    for u in (p + 1, p + 3, p + 5): 
        if u < -9 and "--late" not in sys.argv: R.furnace(ui, u, "iron-ore", "iron-plate", 130)
# hour 15: all the ore under the old drills is gone; what is left lies between the two runs, so the furnaces there make room for drills
if "--late" in sys.argv:
    for x in (-25, -22, -18, -15, -11): R.drill(li, x, "iron-ore", 60, tag="drills3")
for y in range(38, 68): L.put("transport-belt", GX, y, "S", tag="core.goods0" if y > 52 else "core.goods")
for y, c in ((65, "a"), (66, "b"), (67, "c")):
    L.put("inserter", GX + 1, y, "W", tag="core.goods0"); L.put("passive-provider-chest", GX + 2, y, tag="core.goods0")
R.pole(GX + 1, 64); 
# labs at the top
R.labs(to, -39, 3); R.labs(to, -35, 3); R.pole(-37, 9)
# nine more labs, each fed by the one before it
for y in (19, 15, 11):
    for x in (-31, -27, -23): R.hand(x - 2, y, "W", tag="more"); L.put("lab", x, y, tag="core.more")
for x in (-29, -25):
    for y in (17, 13): R.pole(x, y)
R.pole(-33, 17); R.pole(-33, 13)
for x in (-40, -34): R.hand(x, YT - 1, "S", items=PACKS2, tag="more")
# what robots bring
if '--opening' in sys.argv:
    for k, (it, n, lim) in enumerate([("coal", 100, 80), ("coal", 100, 80)]): R.ask(li, -37 + k, it, n, lim)
    for k, (it, n, lim) in enumerate([("iron-plate", 50, 150), ("copper-plate", 50, 100), ("copper-ore", 50, 60), ("iron-ore", 50, 100)]): R.ask(ui, -33 + (0 if k < 0 else k + 2), it, n, lim, tag="lend")
    R.ask(eo, 36, "stone", 50, 30); R.ask(li, -33, "transport-belt", 5, 6, tag="lend"); R.limits["transport-belt"] = 14
# packs that come from orbit and from the white ring: robots bring them to the pole rows
if "--opening" not in sys.argv:
    for p, it in ((47, "space-science-pack"), (54, "production-science-pack"), (61, "utility-science-pack"), (26, "military-science-pack"), (36, "electromagnetic-science-pack"), (68, "space-science-pack")): R.ask(eo, p, it, 60 if it[0] == "s" else 20, 34 if it[0] == "s" else 14, tag="far")
# the guard, once circuit networks are known. Its parts are made on the ring; two hands tap them off for the robots
if "--opening" not in sys.argv:
    R.asm(ui, -32, "decider-combinator", limit=6, second=True); R.asm(ui, -29, "constant-combinator", limit=6, second=True)
    R.tap(eo, 33, "decider-combinator", 6); R.tap(eo, 40, "constant-combinator", 6)
if GUARD: R.guard(-44, 61); R.dense.update({"iron-ore": 9, "iron-plate": 13})
# ports
L.put("roboport", -23, 54, tag="port1"); L.put("roboport", 33, 47, tag="port2"); L.pole(-24, 51, tag="line")
L.line((-31, 47), (-24, 51)); 
L.line((10, 18), (-31, 26), step=7.8); L.line((21, 17), (34, 44)); L.line((34, 44), (45, 47))
if '--opening' not in sys.argv:
    L.put("cargo-landing-pad", 18, 42, tag="pad", request_filters={"sections": [{"index": 1, "filters": [dict(f, count=200) for f in filt(["space-science-pack", "electromagnetic-science-pack"])]}]})
    L.put("fast-inserter", 22, 42, "W", tag="pad"); L.put("passive-provider-chest", 23, 42, tag="pad"); L.line((22, 41), (34, 44), tag="pad")
# burner drills while there are no others
BURN = [(-25, 74), (-23, 74), (-21, 74), (-18, 74), (-16, 74)]
if '--opening' in sys.argv:
    for u in (-26, -24, -22, -19, -17): R.burner(ui, u)
# coal: two burner drills and a hand each that feed each other, twice
def pit(x, y, k):
    L.put("passive-provider-chest", x + 1, y + 2, tag="coal"); L.put("passive-provider-chest", x + 3, y + 1, tag="coal")
    L.put("burner-mining-drill", x, y, "S", tag="coal"); L.put("burner-mining-drill", x + 4, y + 3, tag="coal")
    L.put("inserter", x + 2, y + 2, "W", tag="coal"); L.put("inserter", x + 2, y + 1, "E", tag="coal")
pit(47, 49, 0); pit(47, 55, 1); L.pole(45, 47, tag="line"); L.pole(46, 52, tag="line"); L.pole(46,58,tag="line")
if __name__ == "__main__":
    from fk.api import read_terrain
    g = read_terrain(HERE + "/ground.txt"); L.wire_up(); L.even(R); L.powered(); L.check(g.blocking()); 
    later = ("core.more", "iron-stick", "medium-electric-pole.h", "fast-inserter.h", "core.link", "green", "red3", "circuit2", "cable2", "gear2", "core.goods/", "splitter", "underground-belt.h", "red2")
    machine = lambda e: e["name"].startswith("assembling") or e["name"] == "lab"
    full = L.write("core"); print("all:", dict(full))
    port = lambda k, e=None: k.startswith(("port", "line", "stands"))
    L.write("ports", port)
    if "--opening" not in sys.argv: port = None
    a = L.write("core_a" if port else "core_unused", lambda k, e: not machine(e) and not (e["tag"] == "core.labs" and e["y"] < 21) and not (e["tag"] == "core.smelt" and (-41 >= e["x"] and e["y"] < 58 or e["x"] > -34 and e["y"] > 28 and e["y"] < 60)) and not any(t in k for t in later) and not k.startswith(("port", "line", "stands")) or "electric-pole" in e["name"]); print("first:", dict(a))
    b = L.write("core_o" if "--opening" in sys.argv else "core_b", lambda k, e: e["tag"] not in ("core.burners", "core.guard", "core.more", "core.far", "pad") and not machine(e)); print("then:", dict(b))
    if GUARD: L.write("core_g", lambda k, e: e["tag"] != "core.burners"); sys.exit()
    for n in ("stone-furnace" if "--opening" in sys.argv else "steel-furnace", "iron-gear-wheel", "copper-cable", "electronic-circuit", ("lab" if "--opening" in sys.argv else "radar"), "automation-science-pack", "assembling-machine-1", "inserter", "transport-belt", "electric-mining-drill", "red2", "red3", "gear2", "cable2", "circuit2", "green1", "green2", "green3", "green4", "medium-electric-pole", "fast-inserter", "iron-stick") + (() if "--opening" in sys.argv else ("decider-combinator", "constant-combinator")):
        if port is None and os.path.exists(f"{OUT}/m_{n}.fkp") and n not in ("steel-furnace", "decider-combinator", "constant-combinator"): continue
        c = L.write("m_" + n, lambda k, e: machine(e) and e["tag"] == "core." + n); assert sum(c.values()) == 1, (n, c)
    if port: L.write("lab1", lambda k, e: e["name"] == ("lab" if "--opening" in sys.argv else "radar") and e["y"] == 19 and e["x"] == -39)
    L.write("labs", lambda k, e: e["name"] == "lab" and e["tag"] == "core.labs")
    for k, e in L.e.items():
        if e["name"] == "burner-mining-drill": print(k)
