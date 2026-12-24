"""bow with armed flanks. words: AT SECS then ships n:rows:flank:diag:fill   flank = railguns a side beside the rows; diag = corner guns that look north-west/north-east"""
import math; from try3 import *
def bow2(name, at, n=11, rows="RRG", flank=5, diag=1, fill=1.0, bodyw=30, bodyh=18, side=1, raim=("medium", "big", "small"), gaim=("medium", "small"), q="legendary", more=None):
    s = Ship(name, at); w = 4 * n; x0 = -(w // 2); x1 = x0 + w - 1
    deep = sum({"G": 5, "R": 6}[c] for c in rows); top = -(bodyh // 2) - deep - 8
    s.floor(x0, top, x1, top + 8 + deep - 1)
    cut = 6 if diag else 0
    if diag:
        for sx, d in ((1, NW), (-1, NE)):
            X = (x0 if sx == 1 else x1 + 1) + sx * 3; Y = top + 4
            s.put("railgun-turret", X, Y, d, q); s.put("steel-chest", X + sx * 4.5, Y + 3.5, item="railgun-ammo"); s.put("bulk-inserter", X + sx * 3.5, Y + 3.5, 4 if sx == 1 else 12)
    k = (w - 2 * cut) // 3; c = x0 + cut + (w - 2 * cut - 3 * k) // 2
    for i in range(k): s.rail(c + 3 * i + 1.5, top + 2.5)
    y = top + 8; f0 = y
    for i in range(flank): s.rail(x0 + 2.5, f0 + 1.5 + 3 * i, W); s.rail(x1 + 1 - 2.5, f0 + 1.5 + 3 * i, E)
    for r in rows:
        inner = flank * 3 > y - f0; a, b = (x0 + 7, x1 - 7) if inner else (x0, x1); W_ = b - a + 1
        if r == "G":
            for i in range(W_ // 2):
                X = a + 1 + 2 * i
                if i % 7 != 3: s.gun(X, y + 1, aim=gaim)
                else: s.put("substation", X, y + 1, 0, "legendary")
            y += 5
        else:
            for i in range(W_ // 3):
                X = a + 1.5 + 3 * i
                if i % 5 != 2: s.put("rocket-turret", X, y + 1.5, 0, "legendary", aim=list(raim)); s.put("bulk-inserter", X, y + 3.5, 8); s.put("steel-chest", X, y + 4.5, item="explosive-rocket")
                else: s.put("substation", X + .5, y + 2, 0, "legendary")
            y += 6
    b0, b1 = -(bodyw // 2), bodyw - bodyw // 2 - 1; s.floor(b0, y, b1, y + bodyh)
    for i in range(side): s.rail(b0 + 2.5, y + 2.5 + 3 * i, W); s.rail(b1 + 1 - 2.5, y + 2.5 + 3 * i, E)
    for X in (b0 + 7, b1 - 6): s.put("substation", X, y + 2, 0, "legendary"); s.put("substation", X, y + bodyh - 1, 0, "legendary")
    s.power(b0 + 8, y + bodyh - 5); engine_block(s, n, x0, y + bodyh + 1, fill=fill)
    return s.data()
if __name__ == "__main__":
    at, secs = float(sys.argv[1]), int(sys.argv[2]); k = know(8, 1, 13, 13, 14); ships = []
    for v in sys.argv[3:]:
        n, rows, fl, dg, fill = v.split(":"); ships.append(bow2(f"{v} d{at}", at, int(n), rows, int(fl), int(dg), float(fill)))
    run([(b, ships[i::3]) for i, b in enumerate(("rig", "rig2", "rig3")) if ships[i::3]], k, secs, 20)
