"""Iron on belts: two rows of drills on a belt (y 74), a column of 24 stone furnaces north of it (x -7..0, y 36..62), coal from the field in the east on the other lane, plates north to the base."""
import fac; from parts import *
fac.STANDING[:] = [n for n in "kit plant op_frame h1_gear h1_cable h1_circ h1_red labs1 labs2 smelt0 ports1 mine_poles coal0 port_ne h2a h2b h2c h2d h3a h3b h3c h3d".split()]
def done(l): l.save(); fac.STANDING.append(l.name); return l
def smelter(l, fx, y0, y1, only=None, recipe=None):
    """Furnaces both sides of a feed belt at fx and an out belt at fx+1, both running north from y1 to y0; groups of three furnaces and a pole row."""
    l.pole(fx - 1, y1); y = y1 - 2; n = 0
    while y - 5 >= y0 - 1:
        for _ in range(3):
            a, b = y, y + 1          # the furnace's two rows
            l.add("stone-furnace", fx - 2, b); l.ins(fx - 1, b, "W"); l.ins(fx - 1, a, "E", "long-handed-inserter")
            l.add("stone-furnace", fx + 4, b); l.ins(fx + 2, b, "E", "long-handed-inserter"); l.ins(fx + 2, a, "W")
            y -= 2; n += 2
        l.pole(fx - 1, y + 1); y -= 1
    return n
c = Lay("coal_line")
MX = (39, 42, 46, 49)
for x in MX[:2]: c.add("electric-mining-drill", x, 54, "S"); c.add("electric-mining-drill", x, 58, "N")
c.belt((50, 56), (2, 56), (2, 64), (-3, 64)); c.cover(near=["ports1", "coal0"]); c.link(near=["ports1", "coal0"]); c.save()
c2 = Lay("coal_more", over=["coal_line"])
for x in MX[2:]: c2.add("electric-mining-drill", x, 54, "S"); c2.add("electric-mining-drill", x, 58, "N")
c2.cover(near=["ports1", "coal0", "coal_line"]); c2.link(near=["ports1", "coal0", "coal_line"]); c2.save()
print(sum(1 for e in c.e if e[0] == "transport-belt"), "coal belts")
fac.STANDING.append("coal_line")
cf = Lay("coalfeed", over=["coal_line"]); cf.belt((-3, 64), (-3, 64)) if 0 else cf.add("transport-belt", -3, 64, "W"); cf.ins(-2, 64, "W"); cf.add("requester-chest", -1, 64, request_filters=req(coal=30)); cf.save()      # robots bring the coal until the line stands
s = Lay("fe1", over=["mine0", "mine1", "mine2"])
s.belt((-33, 74), (-5, 74), (-5, 64), (-4, 64), (-4, 36)); s.belt((-3, 63), (-3, 10))
print(smelter(s, -4, 36, 63), "furnaces")
# what no shop on the belt takes comes to its end, and the robots
s.ins(-4, 11, "W", "fast-inserter"); s.add("passive-provider-chest", -5, 11); s.ins(-2, 11, "E", "fast-inserter"); s.add("storage-chest", -1, 11)
s.pole(-4, 12); s.link(near=["mine_poles", "plant", "op_frame", "ports1", "coal_line"]); done(s)
for i, xs in enumerate(((-18, -14), (-11, -21), (-25, -7), (-28, -32))):
    d = Lay(f"fe1_d{i}")
    for x in xs: d.add("electric-mining-drill", x, 72, "S"); d.add("electric-mining-drill", x, 76, "N")
    if i == 3: d.pole(-34, 74)
    d.save(); fac.STANDING.append(d.name)
# rounds and gears straight off the plate belt: no robot carries their iron
def arms(name, rows, hand="fast-inserter"):
    m = Lay(name)
    for sx, y, r, k in rows:
        m.ins(-3 + sx, y, "E" if sx > 0 else "W", hand); m.add("assembling-machine-1", -3 + 3 * sx, y, recipe=r)
        if (sx, y) == (1, 33): m.ins(1, 31, "N", **upto(r, k)); m.add("storage-chest", 1, 30)        # its chest one cell inside the first port's reach
        else: m.ins(-3 + 5 * sx, y, "E" if sx > 0 else "W", **upto(r, k)); m.add("storage-chest", -3 + 6 * sx, y)
    return m
m = arms("arm1", ((-1, 33, "firearm-magazine", 90), (1, 28, "iron-gear-wheel", 80))); m.pole(-2, 30); m.pole(-5, 31); m.cover(near=["fe1", "plant"]); m.link(near=["fe1"]); done(m)
m = arms("arm1e", ((1, 33, "firearm-magazine", 900),), "inserter"); m.ins(-2, 32, "E"); m.ins(-2, 34, "E"); done(m)      # the second: only when twelve drills feed the belt, or it eats all the iron

def cell(name, sx, y, recipe, limit, asks, chest="passive-provider-chest", over=()):
    """A shop on the plate belt: a gear machine at Y hands its gears north to the machine; plates from the belt, the rest from a requester."""
    m = Lay(name, over=over); to, back = ("E", "W") if sx > 0 else ("W", "E")
    m.ins(-3 + sx, y, to, "fast-inserter"); m.add("assembling-machine-1", -3 + 3 * sx, y, recipe="iron-gear-wheel"); m.ins(-3 + 3 * sx, y - 2, "N")
    m.ins(-3 + sx, y - 4, to, "fast-inserter"); m.add("assembling-machine-1", -3 + 3 * sx, y - 4, recipe=recipe)
    if asks: m.ins(-3 + 5 * sx, y - 4, back); m.add("requester-chest", -3 + 6 * sx, y - 4, request_filters=req(**asks))
    m.ins(-3 + 3 * sx, y - 6, "N", **upto(recipe, limit)); m.add(chest, -3 + 3 * sx, y - 7)
    m.cover(near=["fe1", "arm1", "plant"]); m.link(near=["fe1"]); return done(m)
cell("s_guns", 1, 24, "gun-turret", 6, dict(copper_plate=40)); cell("s_drill", -1, 24, "electric-mining-drill", 8, dict(electronic_circuit=12))

m = Lay("s_circ")          # circuits on the plate belt: cable made beside them out of the robots' copper
m.ins(-4, 28, "W", "fast-inserter"); m.add("assembling-machine-1", -6, 28, recipe="electronic-circuit"); m.ins(-8, 28, "E", "fast-inserter"); m.add("assembling-machine-1", -10, 27, recipe="copper-cable")
m.ins(-12, 27, "E", "fast-inserter"); m.add("requester-chest", -13, 27, request_filters=req(copper_plate=80)); m.ins(-8, 29, "W", **upto("electronic-circuit", 80)); m.add("passive-provider-chest", -9, 29)
m.cover(near=["fe1", "arm1", "plant", "s_drill"]); m.link(near=["fe1", "arm1"]); done(m)

# the same shops with higher stocks, for when the base has grown (pasted over the first: only the last hand's limit changes)
def more(name, sx, y, recipe, limit): m = Lay(name, over=["s_guns", "arm1", "s_drill", "s_circ"]); m.ins(-3 + 3 * sx, y - 6, "N", **upto(recipe, limit)); m.save()
more("s_guns_x", 1, 24, "gun-turret", 30)
m = Lay("arm1_x", over=["arm1", "arm1e"]); m.ins(1, 31, "N", **upto("firearm-magazine", 900)); m.ins(-8, 33, "W", **upto("firearm-magazine", 600)); m.save()

m = Lay("s_mags")          # two more makers of rounds at the belt's end, into the two chests that stand there
for sx, dx in ((1, -1), (-1, -5)):
    for y in ((13, 14, 15) if sx > 0 else (14, 15)): m.ins(-3 + sx, y, "E" if sx > 0 else "W")
    m.add("assembling-machine-1", -3 + 3 * sx, 14, recipe="firearm-magazine"); m.ins(dx, 12, "N", **upto("firearm-magazine", 900))
m.cover(near=["fe1", "arm1", "plant", "s_drill", "s_guns"]); m.link(near=["fe1"]); done(m)
