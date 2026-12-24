"""Draw a world file: python showmap.py WORLD x0,y0,x1,y1 [SCALE]"""
import sys
from isle import *
W = world(sys.argv[1]); x0, y0, x1, y1 = map(int, sys.argv[2].split(",")); C = {}
sym = {"transport-belt": "b", "underground-belt": "u", "splitter": "s", "inserter": "i", "long-handed-inserter": "l", "fast-inserter": "f", "medium-electric-pole": "+", "pipe": "p", "pipe-to-ground": "g", "stone-furnace": "F", "electric-mining-drill": "D", "lab": "L", "roboport": "R"}
for e in W.entities.values():
    for c in W.cells(CAT, e): C[tuple(c)] = sym.get(e.name, "A" if "assembl" in e.name else "C" if "chest" in e.name else "#")
ore = {c: n[0] for n, cs in GROUND.resources.items() for c in cs}
print("     " + "".join(f"{x:<10d}" for x in range(x0, x1 + 1, 10)))
for y in range(y0, y1 + 1): print(f"{y:4d} " + "".join(C.get((x, y)) or ("~" if (x, y) in HARD else {"i": ":", "c": ";", "s": "'"}.get(ore.get((x, y)), ".")) for x in range(x0, x1 + 1)))
