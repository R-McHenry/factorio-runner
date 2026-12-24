"""draw17.py: iron from the small western patch into the south half of home's second array; its lane of plates sorted out to the head of the iron row."""
from draw16 import *
io = ORE["iron-ore"]
ow = W.layer("oreweste"); ends = []
for y in (76, 83):
    n, a, b, g, u = mine(ow, "iron-ore", "h", y, -162, -138, "E", least=1500); mine_poles(ow, "h", y, g, u); print("iron west row", y, n, a, b); ends.append((y, a, b))
(y1, a1, b1), (y2, a2, b2) = ends
for y, a, b in ends: ow.path([(a, y), (b, y)])          # the first try drew no belt under the drills
e = max(b1, b2) + 2
ow.path([(b2 + 1, y2), (e, y2), (e, y1 + 1)]) if b2 + 1 < e else ow.path([(e, y2), (e, y1 + 1)])
ow.path([(b1 + 1, y1), (e, y1), (e + 1, y1)]) if b1 + 1 <= e else None
wander(ow, (e + 2, y1), (-30, 46), last="E", first="E", box=(e + 1, 30, -30, 90))
# coal comes to the south half from the north (column -29), copper ore from the south (splitter at -30,57): the iron takes the ore's place
for c in ((-30, 56), (-30, 57), (-30, 46)): W.occ.pop(c, None)
ow.e = {k: v for k, v in ow.e.items() if (v[1], v[2]) != (-30, 46)}
for y in range(46, 56): ow.put("transport-belt", -30, y, "S", force=True)
ow.put("transport-belt", -30, 56, "E", force=True); ow.put("transport-belt", -30, 57, "E", force=True)
ow.cover(MP); ow.write()
gw = W.layer("lasers7"); guns_at(gw, [(-163, 74, 3), (-150, 68, 3), (-134, 82, 3), (-150, 91, 3)]); gw.cover(MP); gw.write()
so = W.layer("ironsort")                # the lane the south furnaces lay on is iron now
for c in ((25, 49), (25, 48)): W.occ.pop(c, None)
so.put("splitter", 25, 49, "E", force=True, filter={"name": "iron-plate", "quality": "normal", "comparator": "="}, output_priority="left")
wander(so, (26, 48), (28, 29), last="E", first="E", box=(24, 22, 34, 49)); so.write()
st8 = W.layer("lasers8")                # eleven engines lost at 17h20 to a few small spitters: the steam plant had no guns of its own
guns_at(st8, [(10, 80, 3), (8, 94, 3), (12, 108, 4), (32, 112, 4), (54, 110, 4)]); st8.cover(MP); st8.write()

sg = W.layer("lasers9")                 # the silo stands outside the eastern wall and fell to a raid at 16h45: its own ring
guns_at(sg, [(296, 50, 4), (296, 62, 4), (290, 72, 4), (296, 30, 4), (276, 72, 2)]); sg.cover(MP); sg.write()
wg = W.layer("lasers10")                # the western copper was overrun from the north and the west at 17h35
guns_at(wg, [(-418, 186, 4), (-404, 184, 4), (-386, 184, 4), (-376, 200, 3), (-376, 222, 3), (-404, 240, 4), (-426, 226, 4)]); wg.cover(MP); wg.write()
