"""west_cu.py: the western copper, 8.7 million at (-404,216), 380 cells off, for a home whose copper ends at about 56 h. By hand, on ground asked of the game cell by cell (no obstacle on the way):
mine at y=216, belt east to x=-325, north to y=130, east to x=-175, north to the dead western iron trunk (y=82), and off it again at x=-59 up to the old copper drills' belt (y=29), which feeds the copper smelter.
Stages: wcu_bridge | wcu_a (to x=-313: four ports) | wcu_b (two ports, the rest of the way) | wcu_mine | guards wcu_ga, wcu_gb, wcu_gm."""
import json
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
GATE = "connect_to_logistic_network=true logistic_condition=" + J({"first_signal": {"type": "item", "name": "copper-ore"}, "comparator": "<", "constant": 1000})
class S:
    def __init__(s, name): s.name, s.L, s.n, s.last = name, [f"fkp 3 {name}"], 0, None
    def e(s, name, x, y, rest=""): s.L.append(f"e w/{name[:4]}{s.n} {name} {x},{y} {rest}".rstrip()); s.n += 1; return f"w/{name[:4]}{s.n - 1}"
    def belt(s, pts, name="transport-belt"):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            d = "E" if x1 > x0 else "W" if x1 < x0 else "S" if y1 > y0 else "N"; dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            while (x0, y0) != (x1, y1): s.e(name, x0, y0, d); x0 += dx; y0 += dy
    def clump(s, x, y):
        for a in (0, 3):
            for b in (0, 3): s.e("gun-turret", x + a, y + b)
    def write(s): open(f"out/{s.name}.fkp", "w").write("\n".join(s.L) + "\n"); print(s.name, s.n)
b = S("wcu_bridge"); b.belt([(-59, 81), (-59, 68), (-60, 68), (-60, 29), (-56, 29)]); b.write()
a = S("wcu_a"); a.belt([(-325, 130), (-175, 130), (-175, 82), (-162, 82)])
for x, y in ((-172, 84), (-172, 104), (-178, 132), (-207, 133), (-236, 133), (-263, 133), (-291, 133), (-313, 133)): a.e("big-electric-pole", x, y)
for x, y in ((-169, 104), (-210, 133), (-260, 133), (-310, 133)): a.e("roboport", x, y)
a.write()
c = S("wcu_b"); c.belt([(-391, 216), (-325, 216), (-325, 130)])
for x, y in ((-328, 158), (-328, 182), (-328, 210), (-352, 212), (-380, 212)): c.e("big-electric-pole", x, y)
for x, y in ((-331, 182), (-383, 212)): c.e("roboport", x, y)
c.write()
m = S("wcu_mine"); m.belt([(-426, 216), (-391, 216)]); m.e("medium-electric-pole", -386, 215)
for k in range(6):
    g = -392 - 7 * k; m.e("medium-electric-pole", g, 215)
    if k < 5:
        for x in (g - 2, g - 5): m.e("electric-mining-drill", x, 214, "S " + GATE); m.e("electric-mining-drill", x, 218, "N " + GATE)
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
