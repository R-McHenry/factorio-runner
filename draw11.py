"""draw11.py: sunlight. A tile of 18x18: a substation, 24 panels, 26 accumulators (one MW, day and night); some tiles hold a roboport for nine of the accumulators."""
from draw10 import *
def suntile(l, x0, y0, port=False):
    """x0,y0 the tile's lowest cell"""
    acc = lambda gx, gy, skip=(): [l.put("accumulator", gx + 1 + 2 * i, gy + 1 + 2 * j) for i in range(3) for j in range(3) if (i, j) not in skip]
    l.put("substation", x0 + 9, y0 + 9); acc(x0 + 6, y0 + 6, {(1, 1)})
    acc(x0, y0)
    if port: l.put("roboport", x0 + 15, y0 + 15)
    else: acc(x0 + 12, y0 + 12)
    for i in range(6):
        for j in range(6):
            if (i // 2, j // 2) in ((0, 0), (1, 1), (2, 2)): continue
            l.put("solar-panel", x0 + 3 * i + 1, y0 + 3 * j + 1)
# three across, from port i (166,204) westward and south
SUN = []
for r in range(8):
    for c in range(3):
        k = 3 * r + c; l = W.layer(f"sun{k}"); x0, y0 = 138 - 18 * c, 196 + 18 * r
        suntile(l, x0, y0, port=(r % 2 == 1 and c == 1))
        l.write(); SUN.append(k)
