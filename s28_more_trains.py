"""Stage 28: engines for the robots out of the blue works, so new locomotives can be made; a second train of copper to the west."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s27_lasers import *
def engine_tap(n=60):
    """a hand at the last engine machine gives its engines to a provider chest, up to n in the robots' stock"""
    p = Plan("engine tap"); p.ins(231, -30, N, "long-handed-inserter", **K("engine-unit", n)); p.chest(231, -32, "passive-provider-chest"); return p
def lds_pods(centres=((208, 80), (221, 80)), n=80):
    """low density structure at home, beside the copper station's store: the west has too little copper for it"""
    P_ = []
    for c in centres:
        p = fast_pod(*c, {k: ("low-density-structure", n) for k in "NESW"}, {"copper-plate": 240, "steel-plate": 40, "plastic-bar": 80}); p.name = f"lds pod {c}"
        for e in p.ents:
            if e["name"] == "assembling-machine-2": e["name"] = "assembling-machine-1"
        P_.append(p)
    return P_
def more_steam(rows=range(8, 12), side="E"):
    """further boiler rows on the steam plant's own belt, south of the first eight; each half row is 1.8 MW"""
    from s22_steam import BX, Y0
    p = Plan("more steam")
    for r in rows:
        y = Y0+3*r
        if side == "E": p.ins(BX+1, y+1, E); p.add("boiler", BX+2, y, E); p.add("steam-engine", BX+4, y, E); p.add("steam-engine", BX+9, y, E); poles(p, [(BX+1, y+2)]); poles(p, [(BX+14, y+2)]) if r % 2 == 0 else None
        else: p.ins(BX-1, y+1, W); p.add("boiler", BX-3, y, W); p.add("steam-engine", BX-8, y, W); p.add("steam-engine", BX-13, y, W); poles(p, [(BX-1, y+2)]); poles(p, [(BX-14, y+2)]) if r % 2 == 0 else None
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
