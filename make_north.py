"""The copper line. Home's copper is dug out by hour 22; the rich field lies 190 tiles north. Ten drills lay its ore on one belt, which runs
down the east side of the lake and joins the blue ring at its north-east corner, before the copper furnaces and the circuit makers; a
splitter sends half to the core ring. This is no ring and feeds no machine: ore gets onto the sushi belts at its two ends, whose last belt
runs only while the stretch it joins holds few pieces of ore."""
from make_rust import *
SIZE.setdefault("splitter", (2, 1)); SIZE.setdefault("radar", (3, 3))
NY, NX, N1, N2 = -211, 4, -17, -15
for x in (18, 21, 25, 28, 32):
    L.put("electric-mining-drill", x, NY - 2, "S", tag="north.drills"); L.put("electric-mining-drill", x, NY + 2, "N", tag="north.drills")
def third_row():
    """Hour 38: a third row of drills south of the two, its own belt, joining the long one from the side."""
    for x in (18, 21, 25, 28, 32): L.put("electric-mining-drill", x, NY + 5, "S", tag="north.drills")
    for x in (16, 23, 30): L.pole(x, NY + 5, tag="north.line")
    belts([(x, NY + 7) for x in range(33, NX, -1)], "W")
def belts(cells, d):
    for x, y in cells: L.put("transport-belt", x, y, d, tag="north.belt")
def dive(x, y, d, over):
    """Under one pipe: in at x,y, out two on."""
    L.put("underground-belt", x, y, d, tag="north.belt", ug="in"); L.put("underground-belt", x + 2 * over[0], y + 2 * over[1], d, tag="north.belt", ug="out")
belts([(x, NY) for x in range(33, NX, -1)], "W"); belts([(NX, y) for y in range(NY, N1)], "S")
belts([(x, N1) for x in range(NX, -7, -1)], "W"); dive(-7, N1, "W", (-1, 0)); belts([(x, N1) for x in range(-10, -17, -1)], "W")
belts([(-17, N1), (-17, N1 + 1)], "S"); belts([(-17, N2), (-18, N2)], "W")
L.put("splitter", -19, N2, "W", tag="north.belt")
belts([(x, N2) for x in range(-20, -24, -1)], "W"); dive(-24, N2, "W", (-1, 0)); belts([(x, N2) for x in range(-27, -50, -1)], "W")
belts([(-20, y) for y in range(N2 + 1, 22)], "S"); belts([(x, 22) for x in range(-20, -33, -1)], "W"); belts([(-33, 22)], "S")
GATES = [(L.put("transport-belt", -50, N2, "W", tag="north.gate", circuit_enabled=True, circuit_condition=cond("copper-ore", "<", 42)), (-51, N2 + 1)),
         (L.put("transport-belt", -33, 23, "W", tag="north.gate", circuit_enabled=True, circuit_condition=cond("copper-ore", "<", 5)), (-34, 24))]
third_row()
def top_row():
    """Hour 50: nine of the fifteen drills are dug out; the rest of the field lies north of them, round a stand of turrets the belt dives under."""
    for x, y, d in ((18, -216, "N"), (21, -216, "N"), (18, -220, "S"), (21, -220, "S"), (29, -216, "N"), (29, -220, "S")): L.put("electric-mining-drill", x, y, d, tag="north.drills")
    belts([(x, -218) for x in range(31, 28, -1)], "W"); L.put("underground-belt", 28, -218, "W", tag="north.belt", ug="in"); L.put("underground-belt", 23, -218, "W", tag="north.belt", ug="out")
    belts([(x, -218) for x in range(22, 16, -1)], "W"); belts([(16, y) for y in range(-218, -213)], "S"); belts([(16, -213)], "W"); belts([(15, y) for y in (-213, -212)], "S")
    for x, y in ((23, -216), (23, -220), (17, -222), (31, -216), (31, -220)): L.pole(x, y, tag="north.line")
top_row()
# home's copper runs out at hour 58: eyes for another field
for x, y in ((9, -172), (9, -80)): L.put("radar", x, y, tag="north.radar")
def gates(rings=(B, R)):
    """After the stretches are wired: each gate reads seven belts of the ring from where it joins (one belt never holds as many as it waits for)."""
    for (g, c), ring in zip(GATES, rings):
        path = [p for p, _ in ring.path]; i = path.index(c); run = [L.at[path[(i + k) % len(path)]] for k in range(-1, 7)]
        for k in run: L.e[k]["a"].update(circuit_read_hand_contents=True, circuit_contents_read_mode=L.e[k]["a"].get("circuit_contents_read_mode", 1))
        have = set(L.w)
        for a, b in zip(run, run[1:]):
            if f"w 0 green {a} {b}" not in have and f"w 0 green {b} {a}" not in have: L.w.append(f"w 0 green {a} {b}")
        L.w.append(f"w 0 green {g} {L.at[c]}")
for x in (16, 23, 30): L.pole(x, NY - 1, tag="north.line")
L.line((9, -7), (6, -20), tag="north.line"); L.line((6, -20), (6, -205), tag="north.line"); L.line((6, -205), (16, -212), tag="north.line")
for y in (-42, -90, -138, -185): L.put("roboport", 9, y, tag="north.port")
# the reactor keeps fifty spent cells and then stops: a hand takes them out
L.pole(-16, -16, tag="north.spent"); L.put("inserter", -15, -15, "E", tag="north.spent", use_filters=True, filters=filt(["depleted-uranium-fuel-cell"])); L.put("steel-chest", -16, -15, tag="north.spent")
if __name__ == "__main__":
    from fk.api import read_terrain
    b = set(read_terrain(HERE + "/ground.txt").blocking()) | set(read_terrain(HERE + "/ground_north.txt").blocking())
    L.wire_up(); [L.even(r) for r in (R, K, B, W, U)]; gates(); L.powered(); L.check(b)
