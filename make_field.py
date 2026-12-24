"""The southern oil. The three home wells gave a few hundred crude a minute at hour 32 and plastic ran out; seven wells at (180,238), a thousand per cent
in all, found by the spidertron. One crude line, most of it underground, runs north and joins the old wells' header at its east end."""
from make_east import *
SIZE.setdefault("pumpjack", (3, 3))
def pipe(cells):
    for x, y in cells: L.put("pipe", x, y, tag="field.pipe")
def under(x, y, dx, dy, n):
    """n cells from x,y on, in dives of eleven; what is left over is a shorter dive or plain pipe."""
    i = 0
    while i < n:
        k = min(11, n - i)
        if k < 3: pipe([(x + dx * (i + j), y + dy * (i + j)) for j in range(k)])
        else:
            a, b = i, i + k - 1
            L.put("pipe-to-ground", x + dx * a, y + dy * a, D[-dx, -dy], tag="field.pipe"); L.put("pipe-to-ground", x + dx * b, y + dy * b, D[dx, dy], tag="field.pipe")
        i += k
TX = 181
pipe([(18, -12)]); under(18, -13, 0, -1, 20); pipe([(18, -33)]); under(19, -33, 1, 0, TX - 19); pipe([(TX, -33)]); under(TX, -32, 0, 1, 266)
for (x, y), d in (((176, 236), "E"), ((176, 241), "E"), ((186, 234), "W"), ((186, 240), "W"), ((192, 238), "W"), ((168, 239), "E"), ((173, 244), "N")): L.put("pumpjack", x, y, d, tag="field.well")
pipe([(TX, y) for y in range(234, 242)]); pipe([(x, 235) for x in (178, 179, 180, 182, 183, 184)]); pipe([(x, 240) for x in (178, 179, 180)]); pipe([(x, 241) for x in (182, 183, 184)])
pipe([(190, y) for y in (239, 238, 237)] + [(x, 237) for x in range(189, TX, -1)]); pipe([(x, 238) for x in range(170, TX)] + [(174, y) for y in (239, 240, 241, 242)])
# an east or west pumpjack's mouth is at (2, 1) or (-2, -1) in this version, not at (2, -1) and (-2, 1): five wells stood full and gave nothing until hour 45
pipe([(170, 239), (170, 240), (178, 237), (178, 241), (178, 242), (184, 234), (184, 233), (184, 240), (184, 239)])
for y in (23, 71, 119, 167, 215): L.put("roboport", 177, y, tag="field.port")
L.line((180, 20), (180, 232), tag="field.line"); L.line((169, 44), (180, 45), tag="field.line"); [L.pole(*q, tag="field.line") for q in ((179, 237), (183, 238), (189, 238 + 1), (171, 240))]
# coal: the strips beside the black ring are dug out at hour 33; twelve drills in the middle of the field, one belt, a gate onto the ring
CX, CY = 41, 65
for p in (42, 49, 56):
    L.pole(CX - 1, p, tag="coal.line")
    for y in (p + 2, p + 5):
        if y != 47: L.put("electric-mining-drill", CX - 2, y, "E", tag="coal.drills")      # an old pole stands there
        L.put("electric-mining-drill", CX + 2, y, "W", tag="coal.drills")
for y in range(42, CY): L.put("transport-belt", CX, y, "S", tag="coal.belt")
for x in range(CX, 53): L.put("transport-belt", x, CY, "E", tag="coal.belt")
CG = (L.put("transport-belt", 53, CY, "E", tag="coal.gate", circuit_enabled=True, circuit_condition=cond("coal", "<", 14)), (54, CY))
L.line((40, 56), (40, 63), tag="coal.line")
# rocket fuel: one plant made 30 solid fuel a minute and a rocket wants 500. Two more from light oil and two more rocket fuel makers, west of the silo;
# the light oil runs on from the first two makers' header, under the silo
pipe([(-81, y) for y in (-34, -35, -36)]); under(-82, -36, -1, 0, 8); under(-90, -36, -1, 0, 11); pipe([(x, -36) for x in range(-101, -120, -1)])
for x in (-110, -113, -116, -119): pipe([(x, y) for y in (-35, -34, -33)])
for x in (-109, -112): L.put("chemical-plant", x, -31, tag="field.solid", recipe="solid-fuel-from-light-oil"); W.hand(x, -29, "N", "fast-inserter", limit=("solid-fuel", 60), tag="solid")
for u in (-116, -119): L.put("assembling-machine-2", u, -31, tag="field.rfuel", recipe="rocket-fuel"); wet(u, "rocket-fuel", 24, "rfuel")
# the core's own iron is gone too (hour 37: no gears, no red or green packs): half the eastern ore goes north under the black ring into its corner
for k in [L.at[-2, 95]]: L.e.pop(k); L.at.pop((-2, 95))
L.put("splitter", -2, 94, "W", tag="east.belt")
belts2 = lambda cs, d: [L.put("transport-belt", x, y, d, tag="east.belt") for x, y in cs]
def hop(x, y, d, dx, dy): L.put("underground-belt", x, y, d, tag="east.belt", ug="in"); L.put("underground-belt", x + 2 * dx, y + 2 * dy, d, tag="east.belt", ug="out")
belts2([(-3, y) for y in range(94, 89, -1)], "N"); hop(-3, 89, "N", 0, -1); belts2([(-3, y) for y in range(86, 74, -1)], "N"); hop(-3, 74, "N", 0, -1)
belts2([(-3, 71), (-4, 71), (-5, 71)], "W"); belts2([(-6, 71), (-6, 72)], "S")
IG = (L.put("transport-belt", -6, 73, "W", tag="east.gate", circuit_enabled=True, circuit_condition=cond("iron-ore", "<", 7)), (-7, 73))
# the rust ring's field is dug out too (hour 43: sixteen furnaces without ore): a third branch of the eastern line runs west into its lower side
RX = -62
for x in (-5,): L.e.pop(L.at[x, 95]); L.at.pop((x, 95))
L.put("splitter", -5, 95, "W", tag="east.belt")
belts2([(x, 96) for x in range(-6, RX, -1)], "W"); belts2([(RX, y) for y in range(96, 92, -1)], "N")
UG = (L.put("transport-belt", RX, 92, "N", tag="east.gate", circuit_enabled=True, circuit_condition=cond("iron-ore", "<", 18)), (RX, 91))
# two ports for the turrets that no port reached (alerts: out-of-reach)
for x, y in ((36, 92), (50, -42)):
    L.put("roboport", x, y, tag="field.port"); near = min(((e["x"], e["y"]) for k, e in L.e.items() if k in L.poles), key=lambda q: math.dist(q, (x, y - 3 if y > 0 else y + 3)))
    L.line(near, (x, y - 3 if y > 0 else y + 3), tag="field.line")
if __name__ == "__main__":
    from fk.api import read_terrain
    b = set().union(*(read_terrain(HERE + f"/ground{k}.txt").blocking() for k in ("", "_north", "_east", "_oil")))
    L.wire_up(); [L.even(r) for r in (R, K, B, W, U)]; gates_all(); L.powered(); L.check(b); print([l for l in L.bad][:9])
