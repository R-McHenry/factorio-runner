"""skip.py: a ship from Vulcanus outward. Its hub's middle is the cell corner 0,0 (hub cells -4..3); it flies north.
Bow: a press for magazines and eight guns on two ammunition belts, two more guns on each flank. Flanks: a crusher and a collector each (ice east, iron ore west).
Stern: hands hand ice, carbon and iron ore to three chemical plants (water, fuel, oxidizer), a tank for each, two thrusters side by side.
Carbon and iron plates come up from the ground. `python challenge/skip.py` writes out/skip.fkp and out/skip_floor.lua, and the first stage (guns) as skip1"""
import sys
import station as T
from b import *
from collections import Counter
ship = Site()
for x in range(-4, 4):
    for y in range(-4, 4): ship.cells[(x, y)] = "the hub"
s = ship.layer("skip"); T.s, T.RED = s, []; hand = T.hand
# bow
s.add("assembling-machine-2", 0, -7, recipe="firearm-magazine"); hand(-1, -5, "S", "firearm-magazine", 200, "iron-plate"); hand(1, -5, "N")
for m in (-1, 1):
    X = lambda x: x if m > 0 else -1 - x           # mirrored about the hub's middle line
    side = E if m > 0 else W
    hand(X(2), -5, "S", only=["piercing-rounds-magazine", "firearm-magazine"]); s.belt([(X(2), -6), (X(9), -6), (X(9), -2)])
    for x in (3, 5, 7, 9): hand(X(x), -7, "S"); s.add("gun-turret", X(x) + (0 if m > 0 else 1), -8)
    for y in (-4, -2): hand(X(10), y, "W" if m > 0 else "E"); s.add("gun-turret", X(12) + (0 if m > 0 else 1), y)
    s.pole(X(6), -5); s.pole(X(10), -3)
s.pole(0, -5)
CH = lambda *k: {"chunk-filter": J([f"{q}-asteroid-chunk" for q in k])}
# flanks
s.add("crusher", 6, -2, "N", recipe="oxide-asteroid-crushing"); hand(4, -3, "W", "ice", 400, "oxide-asteroid-chunk"); hand(4, -1, "E"); s.pole(4, 0)
s.add("asteroid-collector", 6, 2, "E", **CH("oxide")); hand(4, 2, "E", "oxide-asteroid-chunk", 8)
s.add("crusher", -6, -2, "N", recipe="metallic-asteroid-crushing"); hand(-5, -3, "E", "iron-ore", 400, "metallic-asteroid-chunk"); hand(-5, -1, "W"); s.pole(-5, 0)
s.add("asteroid-collector", -7, 2, "W", **CH("metallic")); hand(-5, 2, "W", "metallic-asteroid-chunk", 8)
# stern: water in the row south of the plants, fuel out at the north-west, oxidizer at the north-east
hand(-4, 4, "N", only="carbon"); hand(0, 4, "N", only="ice"); hand(3, 4, "N", only="iron-ore"); s.pole(-1, 4); s.pole(1, 4)
s.add("chemical-plant", -3, 6, "S", recipe="thruster-fuel"); s.add("chemical-plant", 0, 6, "N", recipe="ice-melting"); s.add("chemical-plant", 3, 6, "S", recipe="thruster-oxidizer")
s.line("pipe", -2, 8, 4, 8)
s.add("pipe", -2, 4); s.add("pipe-to-ground", -3, 4, "E"); s.add("pipe-to-ground", -5, 4, "W"); s.line("pipe", -6, 4, -6, 8); s.add("storage-tank", -5, 10); s.line("pipe", -4, 12, -5, 12); s.line("pipe", -5, 13, -5, 14)
s.line("pipe", 4, 4, 6, 4); s.line("pipe", 6, 5, 6, 8); s.add("storage-tank", 7, 10); s.line("pipe", 8, 12, 8, 14)
ONE = "one" in sys.argv          # `one`: only the west thruster
Y = 16; s.add("thruster", -2, Y)
if not ONE: s.add("thruster", 6, Y)
s.add("pipe", 0, Y - 2); s.add("pipe-to-ground", 0, Y - 1, "N"); s.add("pipe-to-ground", 0, Y + 1, "S"); s.line("pipe", 0, Y + 2, 3, Y + 2); s.line("pipe", 3, Y + 1, 3, Y)                      # oxidizer from the second to the first, under the fuel
for x, y in ((0, Y), (1, Y), (1, Y - 1), (2, Y - 1), (2, Y - 2), (3, Y - 2)): s.add("pipe", x, y)
for x, y in [(-2, 10), (1, 10), (4, 10)] + [(x, y) for x in (-8, -12, 8 + 4) for y in (6, 9, 12, 15)] + [(8, 6)]: s.add("solar-panel", x, y)
for x, y in ((0, 12), (-10, 5), (-10, 10), (-10, 15), (10, 5), (10, 10), (10, 15)): s.pole(x, y)
s.write()
f = open(os.path.join(OUT, "skip.fkp"), "a"); RED = T.RED; on, off = RED[:1], RED[1:]
W0 = []
while off:
    d, a, b = min((math.dist(a[1:], b[1:]), a, b) for a in on for b in off); assert d <= 9, (a, b, d)
    f.write(f"w {len(on)} red {a[0]} {b[0]}\n"); on.append(b); off.remove(b)
f.close()
print(RED[0], Counter(r.split()[2] for r in s.rows))
# stage one: guns, press, belts, their hands and poles, four panels
first = [r for r in s.rows if r.split()[2] in ("gun-turret", "medium-electric-pole", "transport-belt", "assembling-machine-2") or (r.split()[2] == "inserter" and int(r.split()[3].split(",")[1]) <= -5) or (r.split()[2] == "inserter" and abs(int(r.split()[3].split(",")[0])) > 9)
         or any(f"solar-panel {p}" in r for p in ("-8,6", "8,6", "-2,10", "1,10", "4,10"))]
keys = {r.split()[1] for r in first}; W1 = [l for l in open(os.path.join(OUT, "skip.fkp")) if l.startswith("w ") and l.split()[3] in keys and l.split()[4] in keys]
open(os.path.join(OUT, "skip1.fkp"), "w").write("fkp 3 skip1\n" + "\n".join(first) + "\n" + "".join(W1))
print("first", Counter(r.split()[2] for r in first))
# the mouths and the exhaust stay open right to the rim: a hub lays no tile that closes a ring
mouth = {(x, y) for x in range(8, 40) for y in (1, 2, 3)} | {(x, y) for x in range(-40, -8) for y in (1, 2, 3)} | {(x, y) for t in (-2, 6) for x in range(t - 2, t + 2) for y in range(Y + 3, 40)}
for name, rows in (("skip1", first), ("skip", s.rows)):
    fl = set(T.cells_of(rows)) | T.start
    grown = T.solid(fl); fl = grown - mouth
    fl = sorted(fl, key=lambda c: (max(abs(c[0]), abs(c[1])), c)); T.floor(name, fl)
# two settings of the belts' hands: parked, plain rounds from the press (piercing is saved in the hold); under way, piercing only
for n, it in (("parked", "firearm-magazine"), ("underway", "piercing-rounds-magazine")):
    q = Site().layer(n)
    for x in (2, -3): q.add("inserter", x, -5, "S", **filters([it]))
    q.write()
