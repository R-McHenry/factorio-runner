"""parts: belt-side pieces the stages share, drawn by tiles on a Sheet2."""
from run import Sheet2
MP = "medium-electric-pole"
def half_row(S, x0, y0, n, up, furnace="stone-furnace", hand="inserter", pole=MP, step=-1, poles=True):
    """n furnaces beside a mixed ore|coal belt. The belt is row y0; rows then go down (up=False) or up: hand, furnace (2), hand.
    Cells run from x0 in steps of 2 * step. Returns the poles."""
    k = -1 if up else 1; ps = []
    for i in range(n):
        x = x0 + 2 * i * step + (-1 if step < 0 else 0)
        far = y0 + 2 * k if k > 0 else y0 - 3
        S.tile(hand, x, y0 + k, 0 if k > 0 else 8); S.tile(furnace, x, far); S.tile(hand, x, y0 + 4 * k, 0 if k > 0 else 8)
        if poles and i % 3 == 1: ps.append(S.tile(pole, x + 1, y0 + k))
    if poles and n % 3 == 1: ps.append(S.tile(pole, x0 + 2 * (n - 1) * step + (0 if step < 0 else 1), y0 + k))
    for a, b in zip(ps, ps[1:]): S.wire(a, b)
    return ps
def mine(S, x0, y, pairs, sides="ab", drill="electric-mining-drill", pole=MP):
    """Drills in pairs of two either side of a belt row y: 7 tiles a pair, the pole in the gap. Returns the poles."""
    ps = [S.tile(pole, x0 - 1, y - 1)]                    # a pole reaches 3 tiles: the first drill needs one of its own
    for i in range(pairs):
        for j in (0, 3):
            if "a" in sides: S.tile(drill, x0 + 7 * i + j, y - 3, 8)
            if "b" in sides: S.tile(drill, x0 + 7 * i + j, y + 1, 0)
        ps.append(S.tile(pole, x0 + 7 * i + 6, y - 1))
    for a, b in zip(ps, ps[1:]): S.wire(a, b)
    return ps

def quad(S, x, y, item=None, machine="assembling-machine-1", out="storage-chest"):
    """Four assemblers round one requester chest at tile x, y; two chests at the corners take what they make. x-4..x+4 each way."""
    S.tile("requester-chest", x, y)
    for dx, dy, d in ((1, 0, 12), (-1, 0, 4), (0, 1, 0), (0, -1, 8)):
        S.tile("inserter", x + dx, y + dy, d); S.tile(machine, x + 3 * dx - 1, y + 3 * dy - 1)
    S.tile(out, x + 3, y - 3); S.tile("inserter", x + 3, y - 2, 8); S.tile("inserter", x + 2, y - 3, 12)
    S.tile(out, x - 3, y + 3); S.tile("inserter", x - 3, y + 2, 0); S.tile("inserter", x - 2, y + 3, 4)
    p = [S.tile(MP, x + 2, y - 2), S.tile(MP, x - 2, y + 2)]; S.wire(*p); return p
