"""Taps: hands from a plate belt into provider chests, so the robots' store fills from home smelting too."""
from s22_walls import *
def tap(r, x, ys, side=1, bar=12):
    """Beside an upright belt at tile column x: hand and chest on its right (side 1) or left (-1), rows ys; a pole above them."""
    no = power.taken(r, x - 40, min(ys) - 40, x + 40, max(ys) + 40); S = Sheet2()
    for y in ys: S.tile("fast-inserter", x + side, y, 12 if side > 0 else 4); S.tile("passive-provider-chest", x + 2 * side, y, bar=bar)
    p = S.tile(MP, x + side, min(ys) - 1); bad = [k for k in S.e if set(tiles(*k)) & no]; no |= {c for k in S.e for c in tiles(*k)}; print("in the way", bad, "pole", tie_home(r, S, no, p)); return S
if __name__ == "__main__":
    r = Run(log=False); S = tap(r, -22, (20, 21, 22)); print(S.bill())
    if len(sys.argv) > 1: r.lay(S, "a tap on the home copper")
