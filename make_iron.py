"""Iron on belts: two rows of drills on a belt (y 74), a column of 24 stone furnaces north of it (x -7..0, y 36..63), coal from the field in the east on the other lane, plates north to the base."""
import fac; from parts import *
fac.STANDING[:] = [n for n in "kit plant op_frame h1_gear h1_cable h1_circ h1_red labs1 labs2 smelt0 smelt1 ports1 mine_poles coal0 port_ne h2a h2b h2c h2d h3a h3b h3c h3d".split()]
def done(l): l.save(); fac.STANDING.append(l.name); return l
def smelter(l, fx, y0, y1, only=None, recipe=None):
    """Furnaces both sides of a feed belt at fx and an out belt at fx+1, both running north from y1 to y0; groups of three furnaces and a pole row."""
    y = y1 - 1; n = 0
    while y - 5 >= y0:
        for _ in range(3):
            a, b = y, y + 1          # the furnace's two rows
            l.add("stone-furnace", fx - 2, b); l.ins(fx - 1, b, "W"); l.ins(fx - 1, a, "E", "long-handed-inserter")
            l.add("stone-furnace", fx + 4, b); l.ins(fx + 2, b, "E", "long-handed-inserter"); l.ins(fx + 2, a, "W")
            y -= 2; n += 2
        l.pole(fx - 1, y + 1); y -= 1
    return n
c = Lay("coal_line")
MX = (39, 42, 46, 49)
for x in MX: c.add("electric-mining-drill", x, 54, "S"); c.add("electric-mining-drill", x, 58, "N")
c.belt((50, 56), (2, 56), (2, 64), (-3, 64)); c.cover(near=["ports1", "coal0"]); c.link(near=["ports1", "coal0"]); c.save()
print(sum(1 for e in c.e if e[0] == "transport-belt"), "coal belts")
fac.STANDING.append("coal_line")
s = Lay("fe1", over=["mine0", "mine1", "mine2"])
s.belt((-33, 74), (-5, 74), (-5, 64), (-4, 64), (-4, 36)); s.belt((-3, 63), (-3, 24))
print(smelter(s, -4, 36, 63), "furnaces")
for y in (26, 28):
    s.ins(-4, y, "W", "fast-inserter"); s.add("passive-provider-chest" if y == 26 else "storage-chest", -5, y)
s.pole(-4, 27); s.link(near=["mine_poles", "plant", "op_frame", "ports1", "coal_line"]); done(s)
d = Lay("fe1_drills", over=["mine_poles"])
for x in (-7, -11, -14, -18, -21, -25, -28, -32):
    d.add("electric-mining-drill", x, 72, "S"); d.add("electric-mining-drill", x, 76, "N")
d.pole(-34, 74)
d.save()
