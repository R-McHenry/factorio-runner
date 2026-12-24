"""checks: does a Sheet stand on itself, or on what is already taken? Rails use the tiles measured in the game."""
import os, sys, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from fk.facts.railtiles import RAIL_TILES
from fk.api import Catalog
_cat = Catalog.load()
SKIP = {"locomotive", "cargo-wagon", "fluid-wagon"}
def tiles(name, x, y, d):
    if name in RAIL_TILES:
        t = RAIL_TILES[name]; k = d if d in t else d % 8
        return [(int(x) + a, int(y) + b) for a, b in t[k]]
    if name in ("rail-signal", "rail-chain-signal"): w = h = 1
    elif name == "train-stop": w = h = 2
    else:
        w, h = _cat.size(name)
        if d in (4, 12): w, h = h, w
    x0, y0 = round(x - w / 2), round(y - h / 2)
    return [(x0 + i, y0 + j) for i in range(w) for j in range(h)]
def clashes(sheet, taken=frozenset()):
    """[(tile, piece, other piece or 'taken')]. Two rails may share tiles: a fork, a crossing."""
    seen, out = {}, []
    for k in sheet.e:
        n, x, y, d = k
        if n in SKIP: continue
        for c in tiles(n, x, y, d):
            if c in taken: out.append((c, k, "taken"))
            o = seen.get(c)
            if o and not (n in RAIL_TILES and o[0] in RAIL_TILES): out.append((c, k, o))
            seen.setdefault(c, k)
    return out
