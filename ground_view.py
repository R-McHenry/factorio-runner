"""The ground with every drawing that stands: python ground_view.py X0 Y0 X1 Y1 NAME ..."""
import sys, fac
from fac import *
def cells(n): l = read_layout(f'{OUT}/{n}.fkp'); return {tuple(c) for e in l.entities.values() for c in l.cells(CAT, e)}
x0, y0, x1, y1 = map(int, sys.argv[1:5]); g = GROUND; st = set().union(*(cells(n) for n in sys.argv[5:]))
tr, cl, rk = set(map(tuple, g.trees)), set(map(tuple, g.cliffs)), {tuple(c) for v in g.rocks.values() for c in v}
for y in range(y0, y1): print(f"{y:4d} " + "".join("~" if (x, y) in HARD else "#" if (x, y) in st else "^" if (x, y) in cl else "t" if (x, y) in tr else "r" if (x, y) in rk else "." for x in range(x0, x1)))
