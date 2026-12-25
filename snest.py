"""snest.py: the colony at (96..121, 158..185), 40 cells south of the solar field and under the builders' way to the southern oil (62 h). sn_guard: the guns the field never had on that side; sn_a: 27 guns at once within 18 of the first worms; sn_b, sn_c: the leaps after it."""
exec(open("west_cu.py").read().split('b = S("wcu_bridge")')[0])
g = S("sn_guard")
for x in range(98, 188, 9): g.e("gun-turret", x, 124)
g.write()
def row(name, x0, x1, ys):
    s = S(name); [s.e("gun-turret", x, y) for y in ys for x in range(x0, x1, 3)]; s.write()
row("sn_a", 98, 125, (141, 144, 147)); row("sn_b", 96, 123, (153, 156)); row("sn_c", 96, 123, (165, 168))
exec(open("fsilo.py").read().split('a = S("flube")')[0])
d = S("sn_depot"); a = d.e("substation", 135, 128); b = d.e("substation", 141, 112); d.w(a, b)
for x in (128, 131): d.e("requester-chest", x, 126, Q({"firearm-magazine": 300, "gun-turret": 20})); d.e("fast-inserter", x, 127, "N"); d.e("storage-chest", x, 128)
d.write()
