"""The fast ship. python ship.py -> out/ship.txt (blueprint string) and the drawing. y runs aft; the hub's middle is 0,0."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from hull import *
ROCK = ("metallic", "carbonic", "oxide", "promethium")
def aim(*sizes): return {"priority-list": [dict(index=i + 1, name=f"{z}-{k}-asteroid") for i, (z, k) in enumerate((z, k) for z in sizes for k in ROCK)], "ignore-unprioritised": True}
def bow(h, x0, x1, top, mag="firearm-magazine", skip=()):
    """rails, belt A (rounds and rockets a lane each), launchers, guns, belt B (magazines). Two middle columns -1 and 0 are left for the risers."""
    for side in (-1, 1):
        cols = [(-1 - 3 * (i + 1)) if side < 0 else (1 + 3 * i) for i in range(((-1 - x0) if side < 0 else (x1)) // 3)]
        for c in cols:
            h.put("railgun-turret", c, top, **aim("huge", "big")); h.hand(c + 1, top + 5, N, name="bulk-inserter")
            if (cols.index(c) * side) in skip or cols.index(c) in skip: continue
            h.put("rocket-turret", c, top + 8, **aim("medium", "small")); h.hand(c + 1, top + 7, S, name="bulk-inserter")
        two = [(-1 - 2 * (i + 1)) if side < 0 else (1 + 2 * i) for i in range(((-1 - x0) if side < 0 else (x1)) // 2)]
        for i, c in enumerate(two):
            if i in (3, 8): h.put("substation", c, top + 11)
            else: h.put("gun-turret", c, top + 11, **aim("medium", "small")); h.hand(c, top + 13, N, name="fast-inserter")
    h.belt((-1, top + 7), (-1, top + 6), (x0, top + 6)); h.belt((0, top + 7), (0, top + 6), (x1, top + 6)); h.split(-1, top + 8, N)
    h.belt((-1, top + 11), (-1, top + 9)); h.dive(-1, top + 18, N, 6)
    h.belt((-1, top + 15), (-1, top + 14), (x0, top + 14)); h.belt((0, top + 15), (0, top + 14), (x1, top + 14)); h.split(-1, top + 16, N)
    # the hub's north side feeds them: rounds from the west, rockets from the east, magazines round the corner
    h.belt((0, -7), (0, top + 17)); h.belt((-1, -6), (-1, top + 19)) if top + 19 < -6 else h.belt((-1, -6), (-1, -6, N))
    h.belt((-2, -6), (-2, -6, E)); h.hand(-2, -5, N, "railgun-ammo"); h.belt((0, -6), (0, -6, W)); h.hand(0, -5, N, "explosive-rocket")
    h.belt((1, -6), (1, -7), (1, -7, W)); h.hand(1, -5, N, mag)
def engine(h, n, x0, y0):
    """n thrusters edge to edge, every second two rows lower. Rows: y0 fuel main, y0+2 oxidizer main (dives under the fuel's risers), y0+3 thrusters (bench/rigs.py tells why)"""
    x1 = x0 + 4 * n - 1; fuel, ox, dives = set(), set(), []
    for i in range(n):
        a = x0 + 4 * i; low = i % 2; h.put("thruster", a, y0 + 3 + 2 * low)
        if low: ox.add((a, y0 + 3)); fuel.add((a + 3, y0 + 3)); h.floor(a, y0 + 3, a + 3, y0 + 4)
    fuel.add((x0 - 1, y0 + 3)); fc = {x for x, y in fuel}
    ox |= {(x1 + 1, y) for y in range(y0 + 2, (y0 + 3 if n % 2 else y0 + 5) + 1)}
    for x in fc: fuel |= {(x, y0 + 2), (x, y0 + 1)}
    fuel |= {(x, y0) for x in range(x0 - 1, max(fc) + 1)}
    for x in range(x0, x1 + 1):
        if x in fc or x + 1 in fc: continue
        if x - 1 in fc and x - 1 >= x0: continue
        ox.add((x, y0 + 2))
    h.pipes("fuel", sorted(fuel)); h.pipes("ox", sorted(ox))
    for x in fc:
        if x >= x0: h.pdive("ox", x - 1, y0 + 2, E, 2)
    h.floor(x0, y0 + 1, x1, y0 + 2)
