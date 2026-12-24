"""base.py: the whole base of run 14, stage by stage. `python base.py` writes out/*.fkp."""
from led import *
G = ("ground/ground-home.txt",)
R, S = "red:ring", "green:ring"          # red: the ring's ledger (what rides the loop); green: the store's ledger (the robots' network)

def kit(w):
    with w.stage("=kit"):
        for x, y in ((8, 11), (21, 13), (10, 14), (14, 14), (21, 17), (10, 18), (14, 18)): w.pole(x, y, "ring")
        for x, y in ((8, 15), (12, 15), (16, 15), (8, 19), (12, 19), (16, 19)): w.put("solar-panel", x, y)
        for y in (15, 19): w.put("accumulator", 21, y)
        for x in (2, 3, 4):
            for y in (8, 9): w.put("storage-chest", x, y)
    with w.stage("=plant"):
        for x, y in ((-12, -1), (-3, -1), (4, 3), (-12, -10), (-12, -11)): w.pole(x, y, "main")
        for x, y in w.rects((-18, -36, -8, -2),): w.hard.add((x, y))

World.rects = lambda s, bs: [(x, y) for b in [bs] for x in range(b[0], b[2] + 1) for y in range(b[1], b[3] + 1)] if not isinstance(bs[0], tuple) else [c for b in bs for c in s.rects(b)]

def bench(w, i, recipe, n, **req):
    """One of the kit's three assemblers at its bench: a chest that asks, a machine and a hand that stop at n in the network."""
    y = (2, 6, 10)[i]
    w.put("requester-chest", 24, y, request_filters=request(**req)); w.put("inserter", 25, y, "W")
    w.put("assembling-machine-1", 27, y, recipe=recipe, logi=(recipe, "<", n)); w.put("inserter", 29, y, "W"); w.put("passive-provider-chest", 30, y)

def opening():
    w = World(G); kit(w)
    with w.stage("open"):
        for x, y in ((25, 4), (31, 4), (25, 8), (31, 8), (-2, 6), (-6, 9)): w.pole(x, y, "main")
        # two kilns: a chest of ore and coal between two furnaces, both rows into the same two chests
        for ore, plate, y, a, o in (("iron_ore", "iron-plate", 6, 7, "N"), ("copper_ore", "copper-plate", 12, 12, "S")):
            w.put("requester-chest", -6, y, request_filters=request(**{ore: 100, "coal": 10}))
            w.put("inserter", -7, y, "E"); w.put("inserter", -5, y, "W")
            for fx, hx in ((-8, -8), (-3, -4)):
                w.put("stone-furnace", fx, a, logi=(plate, "<", 800)); w.put("inserter", hx, 9 + (-1 if o == "N" else 1), o)
        w.put("passive-provider-chest", -8, 9); w.put("passive-provider-chest", -4, 9)
        w.put("inserter", 31, 10, "W"); w.put("lab", 33, 10)
    w.write(); print("open", w.bill("open"))
    # what stands on the three benches in turn: gears and cable first, circuits out of the cable, then the lab, the packs, the machines
    P = {"b1": [(0, "iron-gear-wheel", 45, dict(iron_plate=20)), (1, "copper-cable", 90, dict(copper_plate=10)), (2, "stone-furnace", 4, dict(stone=20))],
         "b2": [(2, "electronic-circuit", 10, dict(iron_plate=10, copper_cable=30))],
         "b3": [(2, "lab", 1, dict(iron_gear_wheel=10, electronic_circuit=10, transport_belt=4))],
         "b4": [(2, "automation-science-pack", 40, dict(iron_gear_wheel=10, copper_plate=10)), (1, "electronic-circuit", 40, dict(iron_plate=10, copper_cable=30, copper_plate=10))],
         "b5": [(1, "copper-cable", 90, dict(copper_plate=10))]}
    for st, rows in P.items():
        w = World(G); kit(w)
        with w.stage(st):
            for i, r, n, req in rows: bench(w, i, r, n, **req)
        for x, y in ((25, 4), (31, 4), (25, 8), (31, 8)): w.stages.insert(0, "=o") if "=o" not in w.stages else 0
        with w.stage("=o"):
            for x, y in ((25, 4), (31, 4), (25, 8), (31, 8)): w.pole(x, y, "main")
        w.write()

if __name__ == "__main__":
    opening()
