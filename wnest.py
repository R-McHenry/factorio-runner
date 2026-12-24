"""wnest.py: the colony that settled at (-108,-6), forty cells from the smelter (55 h). wn_base: poles, port, depot out of the big worm's reach (38 from (-107,-11)); wn_guard: the line that was missing on this side; wn_a: 24 guns at once within 18 of the worm; wn_b: the rest."""
exec(open("west_cu.py").read().split('b = S("wcu_bridge")')[0])
Q = lambda **k: "request_filters=" + J({"sections": [{"index": 1, "filters": [{"index": i + 1, "name": n.replace("_", "-"), "count": c, "comparator": "=", "quality": "normal"} for i, (n, c) in enumerate(k.items())]}]})
b = S("wn_base"); b.pole(-50, 30, "medium-electric-pole"); b.pole(-53, 27); b.pole(-62, 7); b.pole(-64, 8, "medium-electric-pole"); b.e("roboport", -64, 4)
b.e("requester-chest", -62, 10, Q(firearm_magazine=400, gun_turret=24)); b.e("fast-inserter", -63, 10, "E"); b.e("storage-chest", -64, 10); b.write()
g = S("wn_guard")
for y in range(-14, 20, 4): g.e("gun-turret", -68, y)
g.write()
a = S("wn_a")
for x in (-92, -89, -86): [a.e("gun-turret", x, y) for y in range(-20, 4, 3)]
a.write()
c = S("wn_b")
for x in (-104, -101, -98): [c.e("gun-turret", x, y) for y in range(-16, 6, 3)]
c.write()
