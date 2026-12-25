"""A sun field inside the ring of fire: cells of six panels round one medium pole, 9 by 7 tiles, laid wherever such a cell is free along a strip."""
from s22_walls import *
def cell(S, x, y):
    for i in range(3): S.tile("solar-panel", x + 3 * i, y); S.tile("solar-panel", x + 3 * i, y + 4)
    return S.tile(MP, x + 4, y + 3)
def field(r, boxes, n):
    no = power.taken(r, -60, -70, 215, 100); S = Sheet2(); ps = []
    for x0, y0, x1, y1 in boxes:
        for y in range(y0, y1 - 6, 8):
            x = x0; last = None
            while x + 9 <= x1 and len(ps) < n:
                c = {(x + i, y + j) for i in range(9) for j in range(7)}
                if c & no: x += 1; last = None if last and x - (last[1] - 4.5) > 9 else last; continue
                p = cell(S, x, y); no |= c; near = [q for q in ps if (q[1] - p[1]) ** 2 + (q[2] - p[2]) ** 2 <= 81]
                S.wire(p, near[-1]) if near else tie_home(r, S, no, p); ps.append(p); x += 9
    return S, len(ps)
if __name__ == "__main__":
    r = Run(log=False); S, n = field(r, [(96, 65, 212, 74), (20, 78, 130, 89)], 10); print(n, S.bill())
    if len(sys.argv) > 1: r.lay(S, f"{6 * n} panels")
