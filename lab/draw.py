"""A layout file as text: lab/draw.py out/X.fkp"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)) + "/../..")
from fk.api import *
L = read_layout(sys.argv[1]); cat = Catalog.load(); g = {}
for e in L.entities.values():
    n = str(e.name); d = int(getattr(e, "direction", 0) or 0)
    c = {"underground-belt": "u", "assembling-machine-2": "A", "medium-electric-pole": "+", "inserter": "i", "fast-inserter": "f", "long-handed-inserter": "l"}.get(n, "L")
    if n == "transport-belt": c = {0: "^", 4: ">", 8: "v", 12: "<"}.get(d, "=")
    for q in L.cells(cat, e): g[tuple(q)[:2]] = c
xs = [k[0] for k in g]; ys = [k[1] for k in g]; print(min(xs), max(xs), min(ys), max(ys)); print(e)
for y in range(min(ys), max(ys) + 1): print("%4d " % y + "".join(g.get((x, y), ".") for x in range(min(xs), max(xs) + 1)))
