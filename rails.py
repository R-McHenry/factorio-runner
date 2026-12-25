"""rails.py: a rail bench of its own on the robots (the ring gave rails crumb by crumb and purple packs waited on them): sticks -> rails under 400 in the store; ring 1's feeder lays them on the loop (lua/feedset.lua rail 60)."""
exec(open("fsilo.py").read().split('a = S("flube")')[0])
r = S("rails"); g = G("rail", 400)
r.e("requester-chest", 108, -35, Q({"iron-plate": 100})); r.e("fast-inserter", 109, -35, "W " + g); r.e("assembling-machine-2", 111, -35, "N recipe=iron-stick " + g)
r.e("fast-inserter", 113, -35, "W " + g); r.e("assembling-machine-2", 115, -35, "N recipe=rail " + g)
r.e("fast-inserter", 117, -35, "E " + g); r.e("requester-chest", 118, -35, Q({"stone": 100})); r.e("fast-inserter", 117, -34, "E " + g); r.e("requester-chest", 118, -34, Q({"steel-plate": 100}))
r.e("fast-inserter", 115, -33, "N " + g); r.e("storage-chest", 115, -32)
p = [r.e("medium-electric-pole", *q) for q in ((106, -33), (109, -37), (113, -37), (117, -37), (113, -32))]
for a, b in ((0, 1), (1, 2), (2, 3), (2, 4)): r.w(p[a], p[b])
r.write()
