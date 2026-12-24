"""west_cu.py: the western copper, 8.7 million at (-404,216), 380 cells off, for a home whose copper ends at about 56 h. By hand, on ground asked of the game cell by cell (no obstacle on the way):
mine at y=216, belt east to x=-325, north to y=130, east to x=-175, north to the dead western iron trunk (y=82), and off it again at x=-59 up to the old copper drills' belt (y=29), which feeds the copper smelter.
Stages: wcu_bridge | wcu_a (to x=-313: four ports) | wcu_b (two ports, the rest of the way) | wcu_mine | guards wcu_ga, wcu_gb, wcu_gm."""
import json
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
# the mine lies past the robots' network, whose signal would read nothing and shut the drills: the gate is the road itself, read whole by its first belt piece, on a red wire over the mine's poles
GATE = "circuit_read_resources=false circuit_enabled=true circuit_condition=" + J({"first_signal": {"type": "item", "name": "copper-ore"}, "comparator": "<", "constant": 2600})
class S:
    def __init__(s, name): s.name, s.L, s.n, s.last = name, [f"fkp 3 {name}"], 0, None
    def e(s, name, x, y, rest=""): s.L.append(f"e w/{name[:4]}{s.n} {name} {x},{y} {rest}".rstrip()); s.n += 1; return f"w/{name[:4]}{s.n - 1}"
    def pole(s, x, y, name="big-electric-pole"):
        k = s.e(name, x, y)
        if s.last: s.L.append(f"w {s.n} copper {s.last} {k}")
        s.last = k; return k
    def belt(s, pts, name="transport-belt"):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = "E" if x1 > x0 else "W" if x1 < x0 else "S" if y1 > y0 else "N"; dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            while (x0, y0) != (x1, y1): s.e(name, x0, y0, d); x0 += dx; y0 += dy
    def clump(s, x, y):
        for a in (0, 3):
            for b in (0, 3): s.e("gun-turret", x + a, y + b)
    def write(s): open(f"out/{s.name}.fkp", "w").write("\n".join(s.L) + "\n"); print(s.name, s.n)
b = S("wcu_bridge"); b.belt([(-59, 81), (-59, 68), (-60, 68), (-60, 59)]); b.e("underground-belt", -60, 59, "N ug=in"); b.e("underground-belt", -60, 57, "N ug=out")          # under the end of the old fuel line
b.belt([(-60, 56), (-60, 29), (-56, 29)]); b.write()
a = S("wcu_a"); a.belt([(-325, 130), (-175, 130), (-175, 82), (-162, 82)])
for x, y in ((-172, 84), (-172, 104), (-178, 132), (-207, 133), (-236, 133), (-263, 133), (-291, 133), (-313, 133)):
    if not a.last: a.pole(-163, 83, "medium-electric-pole"); a.pole(-167, 84, "medium-electric-pole")          # the old line's last pole is 9.5 from the first big one
    a.pole(x, y)
for x, y in ((-169, 104), (-210, 133), (-260, 133), (-310, 133)): a.e("roboport", x, y)
a.write()
c = S("wcu_b"); c.belt([(-391, 216), (-325, 216), (-325, 130)])
c.pole(-313, 133)
for x, y in ((-328, 158), (-328, 182), (-328, 210), (-352, 212), (-380, 212)): c.pole(x, y)
for x, y in ((-331, 182), (-355, 212), (-383, 212)): c.e("roboport", x, y)
c.write()
m = S("wcu_mine"); m.belt([(-426, 216), (-391, 216)]); m.pole(-380, 212); m.pole(-386, 215, "medium-electric-pole")
m.L = [l for l in m.L if " transport-belt -426,216 " not in l]; m.e("transport-belt", -426, 216, "E circuit_read_hand_contents=true circuit_contents_read_mode=2"); read, was = f"w/tran{m.n - 1}", None
for k in range(6):
    g = -392 - 7 * k; p = m.pole(g, 215, "medium-electric-pole")
    if was: m.L.append(f"w {100 + k} red {was} {p}")
    was = p
    if k < 5:
        for x in (g - 2, g - 5):
            for y, d in ((214, "S "), (218, "N ")): m.L.append(f"w {200 + m.n} red {p} {m.e('electric-mining-drill', x, y, d + GATE)}")
m.L.append(f"w 300 red {was} {read}")
m.write()
g = S("wcu_ga")
for x, y in ((-168, 110), (-206, 138), (-256, 138), (-306, 138)): g.clump(x, y)
g.write()
g = S("wcu_gb")
for x, y in ((-338, 177), (-376, 204), (-376, 222)): g.clump(x, y)
g.write()
g = S("wcu_gm")
for x, y in ((-402, 206), (-418, 206), (-434, 214), (-408, 224)): g.clump(x, y)
g.write()
# a forward depot: builders take rounds and turrets only from open chests, and the store is 330 cells away; turrets stood dry for a minute and died
d = S("wcu_depot"); Q = lambda **k: "request_filters=" + J({"sections": [{"index": 1, "filters": [{"index": i + 1, "name": n.replace("_", "-"), "count": c, "comparator": "=", "quality": "normal"} for i, (n, c) in enumerate(k.items())]}]})
d.pole(-386, 215, "medium-electric-pole"); d.pole(-380, 218, "medium-electric-pole")
d.e("requester-chest", -382, 219, Q(firearm_magazine=400, gun_turret=24)); d.e("fast-inserter", -381, 219, "W"); d.e("storage-chest", -380, 219); d.e("requester-chest", -382, 220, Q(firearm_magazine=400)); d.e("fast-inserter", -381, 220, "W"); d.e("storage-chest", -380, 220)
d.write()

# the depot at the last safe port, filled before anything goes further
f = S("wcu_base"); f.pole(-328, 182); f.pole(-335, 186, "medium-electric-pole")
for y in (187, 188): f.e("requester-chest", -337, y, Q(firearm_magazine=400, gun_turret=24, roboport=1)); f.e("fast-inserter", -336, y, "W"); f.e("storage-chest", -335, y)
f.write()
g = S("wcu_gc")          # the bridgehead: twenty at once round the port at (-355,212)
for x, y in ((-362, 200), (-354, 200), (-346, 200), (-362, 206), (-364, 219)): g.clump(x, y)
g.write()

e = S("far_depot")          # the same at the far iron's port (267,-44)
e.pole(274, -44, "medium-electric-pole"); e.pole(271, -40, "medium-electric-pole")
for y in (-41, -40): e.e("requester-chest", 268, y, Q(piercing_rounds_magazine=100)); e.e("fast-inserter", 269, y, "W"); e.e("storage-chest", 270, y)
e.write()
o = S("of_depot")           # and at the southern oil's port (183,226)
o.pole(181, 230); o.pole(186, 229, "medium-electric-pole")
for y in (227, 228): o.e("requester-chest", 187, y, Q(piercing_rounds_magazine=100)); o.e("fast-inserter", 188, y, "W"); o.e("storage-chest", 189, y)
o.write()

# the second try: the mine at y=230, past every worm's reach (medium 30, the big one at (-385,187) 38), guns in a row between it and the nests, the old forward chests lit again as its depot
def clump1(g, x, y):
    for a in (0, 2): g.e("gun-turret", x + a, y)
p = S("wcu2_port"); p.pole(-352, 212); p.pole(-353, 232); k = p.last; p.pole(-378, 233); far = p.last; p.e("roboport", -364, 231); p.e("roboport", -372, 236)
p.last = far; p.pole(-385, 229, "medium-electric-pole"); p.last = far; p.pole(-379, 226, "medium-electric-pole"); p.pole(-379, 218, "medium-electric-pole"); p.write()
g = S("wcu2_g1")            # the first guns, about the first port, and south of it
for x, y in ((-361, 224), (-353, 224), (-361, 235), (-350, 236)): g.clump(x, y)
g.write()
g = S("wcu2_g2")            # the row north of the mine, its western end, its south
for x in (-416, -412, -407, -402, -397, -392, -387, -382): g.e("gun-turret", x, 226 if x > -384 else 225)
for x, y in ((-420, 228), (-420, 232), (-416, 235), (-408, 237), (-397, 237), (-388, 238), (-382, 236), (-376, 240)): g.e("gun-turret", x, y)
g.write()
m = S("wcu2_mine"); m.belt([(-415, 230), (-373, 230)])
m.L = [l for l in m.L if " transport-belt -415,230 " not in l]; m.e("transport-belt", -415, 230, "E circuit_read_hand_contents=true circuit_contents_read_mode=2"); read, was = f"w/tran{m.n - 1}", None
for j in range(5):
    gx = -385 - 7 * j; q = m.pole(gx, 229, "medium-electric-pole")
    if was: m.L.append(f"w {500 + j} red {was} {q}")
    was = q
    if j < 4:
        for x in (gx - 2, gx - 5):
            for y, d in ((228, "S "), (232, "N ")): m.L.append(f"w {600 + m.n} red {q} {m.e('electric-mining-drill', x, y, d + GATE)}")
m.L.append(f"w 700 red {was} {read}"); m.write()
q = S("wcu2_pw")            # a big pole feeds only its own feet: a medium one by each port
q.pole(-375, 236, "medium-electric-pole"); q.pole(-378, 233); q.pole(-353, 232); q.pole(-361, 232, "medium-electric-pole"); q.last = "w/big-1"; q.pole(-385, 229, "medium-electric-pole"); q.last = "w/big-1"; q.pole(-379, 226, "medium-electric-pole"); q.last = "w/big-2"; q.pole(-352, 212); q.write()
# the colony that settled under the flight line at (-245,180) and killed every builder on the diagonal: small worms only; three rows, each in reach of the ports at y=133
for i, rows in enumerate(([(x, 156) for x in range(-262, -228, 4)] + [(x, 153) for x in range(-258, -232, 4)], [(x, 170) for x in range(-258, -228, 4)] + [(x, 167) for x in range(-256, -232, 4)])):
    g = S(f"wcu_ra{i}")
    for x, y in rows: g.e("gun-turret", x, y)
    g.write()
g = S("wcu_ra2")
for x in range(-260, -230, 4): g.e("gun-turret", x, 162)
g.write()
f = S("wcu_road_depot"); f.pole(-263, 133); f.pole(-267, 135, "medium-electric-pole")
for y in (137, 138): f.e("requester-chest", -270, y, Q(firearm_magazine=300, gun_turret=12, piercing_rounds_magazine=50)); f.e("fast-inserter", -269, y, "W"); f.e("storage-chest", -268, y)
f.write()
g = S("wcu_ra3")
for x in (-254, -250, -246, -242, -238, -234): g.e("gun-turret", x, 173)
g.write()
g = S("wcu_ra4")
for x in range(-258, -226, 4): g.e("gun-turret", x, 167)
for x in range(-256, -228, 4): g.e("gun-turret", x, 170)
for x in range(-250, -230, 4): g.e("gun-turret", x, 173)
g.write()
g = S("wcu_ra5")
for x in range(-256, -230, 4): g.e("gun-turret", x, 178)
g.write()
r = S("wcu_road"); r.belt([(-372, 216), (-325, 216), (-325, 130)]); r.write()     # the belts alone, to mend them without the dead ports
r = S("wcu2_road"); r.belt([(-373, 230), (-372, 230), (-372, 233), (-325, 233), (-325, 215)]); r.write()     # past the port's south side: the first join at (-372,216..223) lay in the big worm's acid
g = S("wcu2_strike")        # the nests over the ore: three rows at once within 18 of the big worm at (-385,187), depot 12 cells behind
for y in (211, 208, 205): [g.e("gun-turret", x, y) for x in range(-402, -376, 3)]
g.write()
f = S("wcu2_depot")         # inside the reach of standing poles; fill once, then switch the asks off, or the depots trade rounds among themselves
for x in (-352, -359): f.e("requester-chest", x + 1, 230, Q(firearm_magazine=400, gun_turret=24, piercing_rounds_magazine=80)); f.e("fast-inserter", x, 230, "E"); f.e("storage-chest", x - 1, 230)
f.write()
g = S("wcu2_strike2")
for y in (202, 199, 196): [g.e("gun-turret", x, y) for x in range(-405, -384, 3)]
g.write()
g = S("wcu2_strike3")
for y in (189, 186, 183): [g.e("gun-turret", x, y) for x in range(-405, -384, 3)]
g.write()
g = S("wcu2_strike4")
for y in (181, 178): [g.e("gun-turret", x, y) for x in range(-411, -393, 3)]
g.write()
