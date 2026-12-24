"""s25: a field of accumulators in the empty corners: the rods catch far more than twelve can hold, and boilers drink ice that is scarce."""
from lib import *
import lib, sys
if __name__ == "__main__":
    grid = {}
    for l in open(os.path.join(HERE, "occ_s25.txt")):
        l = l.rstrip("\n").lstrip(); y, row = l.split(" ", 1)
        for i, c in enumerate(row): grid[(-84 + i, int(y))] = c == "."
    want, L = 48, Lay("s25_accus"); used = set(); n = 0
    keep = [k for k in grid if grid[k] and k[1] > -101 and (k[0] < -56 or k[1] > -79)]; free = set(keep)
    poles = [tuple(v[:2]) for k, v in lib.POLES.items() if k not in ()]
    def spots(p):
        got, u = [], {p}
        for y in range(p[1] - 4, p[1] + 4):
            for x in range(p[0] - 4, p[0] + 4):
                c = {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)}
                if c <= free - used and not c & u: got.append((x, y)); u |= c
        return got
    while n < want:
        best = max((p for p in free - used if any((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2 <= 64 for q in poles)), key=lambda p: (len(spots(p)), p), default=None)
        if not best or len(spots(best)) < 2: break
        g = spots(best); L.pole(best); poles.append(best); used.add(best)
        for x, y in g: L.tl("accumulator", x, y); used |= {(x, y), (x + 1, y), (x, y + 1), (x + 1, y + 1)}
        n += len(g)
    L.write(); print(n, "accumulators")
