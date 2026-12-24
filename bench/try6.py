"""whole outline: bow over the full width, a body for the works behind it, engines edge to edge. words: AT SECS then ships n:rows:side:fill"""
from try3 import *
def whole(name, at, n=11, rows="RRG", side=3, fill=1.0, bodyw=30, bodyh=18, raim=("medium", "big", "small"), gaim=("medium", "small"), flank=1, aim=None, laim=("small", "medium"), mag="uranium-rounds-magazine"):
    s = Ship(name, at); w = 4 * n; x0 = -(w // 2); x1 = x0 + w - 1
    deep = sum({"G": 5, "R": 6, "L": 2}[c] for c in rows); top = -(bodyh // 2) - deep - 8
    s.floor(x0, top, x1, top + 8 + deep - 1); k = w // 3; c = x0 + (w - 3 * k) / 2
    import math
    for i in range(k): s.rail(math.floor(c) + 3 * i + 1.5, top + 2.5, aim=aim)
    y = top + 8
    for r in rows:
        if r == "L":
            for i in range(w // 2):
                X = x0 + 1 + 2 * i
                if i % 7 != 3: s.put("laser-turret", X, y + 1, 0, "legendary", aim=list(laim))
                else: s.put("substation", X, y + 1, 0, "legendary")
            y += 2
        elif r == "G":
            for i in range(w // 2):
                X = x0 + 1 + 2 * i
                if i % 7 != 3: s.gun(X, y + 1, aim=gaim, mag=mag)
                else: s.put("substation", X, y + 1, 0, "legendary")
            y += 5
        else:
            for i in range(k):
                X = math.floor(c) + 1.5 + 3 * i
                if i % 5 != 2: s.put("rocket-turret", X, y + 1.5, 0, "legendary", aim=list(raim)); s.put("bulk-inserter", X, y + 3.5, 8); s.put("steel-chest", X, y + 4.5, item="explosive-rocket")
                else: s.put("substation", X + .5, y + 2, 0, "legendary")
            y += 6
    b0, b1 = -(bodyw // 2), bodyw - bodyw // 2 - 1; s.floor(b0, y, b1, y + bodyh)
    for i in range(side): s.rail(b0 + 2.5, y + 2.5 + 3 * i, W); s.rail(b1 + 1 - 2.5, y + 2.5 + 3 * i, E)
    for X in (b0 + 7, b1 - 6): s.put("substation", X, y + 2, 0, "legendary"); s.put("substation", X, y + bodyh - 1, 0, "legendary")
    s.power(b0 + 8, y + bodyh - 5); engine_block(s, n, x0, y + bodyh + 1, fill=fill)
    return s.data()
if __name__ == "__main__":
    at, secs = float(sys.argv[1]), int(sys.argv[2]); k = know(8, 1, 13, 13, 13); ships = []
    for v in sys.argv[3:]:
        n, rows, side, fill = v.split(":")
        ships.append(whole(f"{v} d{at}", at, int(n), rows, int(side), float(fill)))
    run([(b, ships[i::3]) for i, b in enumerate(("rig", "rig2", "rig3")) if ships[i::3]], k, secs, 20)
