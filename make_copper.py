"""Copper: a row of drills on a belt (y 31), under the iron's plate belt, to a column of furnaces fed from the north end (x 5..12, y 33..53); coal by a splitter off the iron's coal line. And two drills on stone."""
import fac; from parts import *; import make_iron as mi
c = Lay("cu1")
fx = 8
c.belt((-57, 31), (-5, 31)); c.under(-4, 31, -2, 31); c.belt((-1, 31), (7, 31), (7, 32), (8, 32), last="S")
c.belt((8, 33), (8, 53))
c.belt((9, 53), (9, 34)); c.under(9, 33, 9, 31); c.belt((9, 30), (9, 23))
c.pole(fx - 1, 33); y = 34; n = 0
while y + 5 <= 53:
    for _ in range(3):
        a, b = y, y + 1
        c.add("stone-furnace", fx - 2, b); c.ins(fx - 1, a, "W"); c.ins(fx - 1, b, "E", "long-handed-inserter")
        c.add("stone-furnace", fx + 4, b); c.ins(fx + 2, a, "E", "long-handed-inserter"); c.ins(fx + 2, b, "W")
        y += 2; n += 2
    c.pole(fx - 1, y); y += 1
print(n, "copper furnaces")
c.add("splitter", 14, 56, "W"); c.belt((13, 55), (13, 32), (9, 32))
for y in (26, 28): c.ins(10, y, "E", "fast-inserter"); c.add("storage-chest", 11, y)
c.pole(10, 27)
c.e = [e for e in c.e]
c.link(near=["plant", "op_frame", "ports1", "coal_line", "fe1", "kit", "smelt0"])
fac.STANDING.append("cu1"); IDXOK = {(14, 56)}
c.save()
cu = GROUND.resources["copper-ore"]
prev = []
for nm, xs, ps in (("cu1_d0", (-49, -46, -42), (-44, -37)), ("cu1_d1", (-56, -53, -39), (-51,))):       # the first six carry the belt's first plates, the rest come after
    d = Lay(nm)
    for x in xs:
        for y, f in ((29, "S"), (33, "N")):
            k = sum(1 for a in range(-2, 3) for b in range(-2, 3) if (x + a, y + b) in cu)
            if k > 8: d.add("electric-mining-drill", x, y, f)
    for x in ps: d.pole(x, 30)
    d.cover(near=["ports1", "cu1"] + prev); d.link(near=["ports1", "cu1"] + prev); d.save(); fac.STANDING.append(nm); prev.append(nm)
s = Lay("stone1"); s.add("electric-mining-drill", 60, -15, "S"); s.add("storage-chest", 60, -13); s.add("electric-mining-drill", 60, -11, "N"); s.cover(near=["port_ne"]); s.link(near=["port_ne"]); s.save(); fac.STANDING.append("stone1")
a = Lay("cu0"); pinwheel(a, -42, 37, 12); a.save(); b = Lay("stone0"); pinwheel(b, 60, -12, 12); b.save()

cf = Lay("coalfeed2", over=["cu1"]); cf.add("transport-belt", 9, 32, "W"); cf.ins(10, 32, "W"); cf.add("requester-chest", 11, 32, request_filters=req(coal=30)); cf.pole(10, 34) if 0 else None; cf.save()
