"""map.py x0 y0 x1 y1 [STEP]: ground and what base.fkp puts on it, one letter a cell."""
import sys, os
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.dirname(os.path.dirname(os.path.abspath(__file__)))]
from sushi import *
from fk.api import read_terrain
x0, y0, x1, y1 = map(int, sys.argv[1:5]); st = int(sys.argv[5]) if len(sys.argv) > 5 else 1
off = set(read_terrain(HERE + "/ground.txt").blocking()); at = {}
res = {}
for l in open(HERE + "/ground.txt"):
    w = l.split()
    if w[0] == "resource":
        for c in w[2:]: res[tuple(map(int, c.split("=")[0].split(",")))] = {"stone": "s", "coal": "c", "copper-ore": "u", "iron-ore": "i"}.get(w[1], "O")
for l in open(OUT + "/base.fkp"):
    w = l.split()
    if w[:1] == ["e"]:
        x, y = map(int, w[3].split(",")); d = w[4] if len(w) > 4 and w[4] in "NESW" else "N"
        for c in cells_of(w[2], x, y, d): at[c] = "=" if "belt" in w[2] else "+" if "pole" in w[2] else "'" if "pipe" in w[2] else "#"
for y in range(y0, y1, st): print(f"{y:5} " + "".join(next((v for a in range(st) for b in range(st) for v in [at.get((x + a, y + b)) or ("~" if (x + a, y + b) in off else res.get((x + a, y + b)))] if v), ".") for x in range(x0, x1, st)))
