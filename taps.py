"""Where a hand and a chest fit beside a standing belt of one net: python taps.py WORLD KEYPART [x0,y0,x1,y1]"""
import sys
from isle import *
def spots(W, part, box=None):
    taken = cells(W) | HARD; out = []; mine = {}
    for k, e in W.entities.items():
        if part in k and e.name == "transport-belt": mine[tuple(W.xy(e))] = k
    for (x, y), k in mine.items():
        if box and not (box[0] <= x <= box[2] and box[1] <= y <= box[3]): continue
        for d, (a, b) in {"W": (1, 0), "E": (-1, 0), "S": (0, -1), "N": (0, 1)}.items():      # a hand faces the belt it picks from
            if (x + a, y + b) not in taken and (x + 2 * a, y + 2 * b) not in taken: out.append(((x + a, y + b), d, (x + 2 * a, y + 2 * b), k))
    return out
if __name__ == "__main__":
    W = world(sys.argv[1]); box = tuple(map(int, sys.argv[3].split(","))) if len(sys.argv) > 3 else None
    for s in spots(W, sys.argv[2], box)[:int(sys.argv[4]) if len(sys.argv) > 4 else 14]: print(*s)
