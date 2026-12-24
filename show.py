"""show.py LAYOUT x0,y0,x1,y1: a drawing cell by cell: belts as arrows with the first letters of their net."""
import sys, re
from grow import *
l = read_layout(P(sys.argv[1])); x0, y0, x1, y1 = map(int, sys.argv[2].split(",")); at = {}
for k, e in l.entities.items():
    a = dict(e.attrs); d = "^>v<"[(l.dir(e) or 0) // 4]; n = str(a.get("net") or k.split("/")[0].lstrip("~+="))
    for c in l.cells(CAT, e): at[tuple(c)] = ({"transport-belt": d, "underground-belt": "U" + d, "splitter": "S" + d, "inserter": "i" + d, "long-handed-inserter": "l" + d, "pipe": "+", "pipe-to-ground": "P"}.get(e.name, e.name[:2].upper()) + n)[:7]
print("      " + "".join(f"{x:<8}" for x in range(x0, x1 + 1)))
for y in range(y0, y1 + 1): print(f"{y:<5} " + "".join(f"{at.get((x, y), '.'):<8}" for x in range(x0, x1 + 1)))
