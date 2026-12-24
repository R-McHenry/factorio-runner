"""Stage 1: the kit's plant, two more roboports, five burner pits, a coal pit, one hub that changes its recipes, one lab."""
from isle import *
W = kit_world(); dr = Draw()
plant = routed("opening.fk", "op_", W, ground=False, window=(20, -30, 52, 8))
dr.put("ports", "roboport", -28, 29); dr.put("ports", "roboport", -23, -28)
def pit(part, x, y, ore, plate):
    """Two burner drills dropping ore into two furnaces; one requester brings coal to all four; plates into storage chests."""
    dr.put(part, "requester-chest", x, y + 1, attrs=asks_attr({"coal": 10}))
    dr.put(part, "inserter", x - 1, y + 1, "E"); dr.put(part, "inserter", x + 1, y + 1, "W"); dr.put(part, "inserter", x, y + 2, "N")
    dr.put(part, "transport-belt", x, y + 3, "S"); dr.put(part, "inserter", x - 1, y + 3, "E"); dr.put(part, "inserter", x + 1, y + 3, "W")
    for dx, fx in ((-3, -2), (2, 3)):      # a drill that faces south is anchored at its north-west cell
        dr.put(part, "burner-mining-drill", x + dx, y, "S"); dr.put(part, "stone-furnace", x + fx, y + 3)
    dr.put(part + "p", "medium-electric-pole", x, y + 4)
    for ox in (-2, 2): dr.put(part, "inserter", x + ox, y + 4, "N"); dr.put(part, "storage-chest", x + ox, y + 5)
pit("fe1", -39, 47, "iron-ore", "iron-plate"); pit("fe2", -47, 47, "iron-ore", "iron-plate"); pit("cu1", -14, -52, "copper-ore", "copper-plate")
# coal: two burner drills that feed each other through their chests (robots take the rest)
cx, cy = -36, -9
dr.put("coal", "burner-mining-drill", cx, cy, "S"); dr.put("coal", "storage-chest", cx + 1, cy + 2); dr.put("coal", "inserter", cx + 2, cy + 2, "W")
dr.put("coal", "burner-mining-drill", cx + 4, cy + 3, "N"); dr.put("coal", "storage-chest", cx + 3, cy + 1); dr.put("coal", "inserter", cx + 2, cy + 1, "E")
# stone: two burner drills into one chest each, coal from one requester between
sx, sy = -23, 17
dr.put("stone", "requester-chest", sx, sy, attrs=asks_attr({"coal": 5}))
dr.put("stone", "inserter", sx - 1, sy, "E"); dr.put("stone", "burner-mining-drill", sx - 3, sy, "S"); dr.put("stone", "storage-chest", sx - 2, sy + 2)
dr.put("stone", "inserter", sx + 1, sy, "W"); dr.put("stone", "burner-mining-drill", sx + 2, sy, "S"); dr.put("stone", "storage-chest", sx + 3, sy + 2)
H1 = (-7, 7)
hub(dr, "h1", *H1, {"stone": 30, "iron-plate": 60, "copper-plate": 40, "copper-cable": 60, "iron-gear-wheel": 30, "electronic-circuit": 30, "transport-belt": 4})
arm(dr, "h1e_gear", *H1, "E", "iron-gear-wheel", 110); arm(dr, "h1s", *H1, "S", "copper-cable", 100); arm(dr, "h1w", *H1, "W", "electronic-circuit", 60)
for c in hub_poles(*H1): dr.put("polesx", "medium-electric-pole", *c)
# the first lab
dr.put("lab1", "requester-chest", 4, 4, attrs=asks_attr({"automation-science-pack": 6})); dr.put("lab1", "inserter", 3, 4, "E"); dr.put("lab1", "lab", 1, 4)
new = merge(plant, dr.layout()); w = {p: (lambda k, p=p: k.rsplit("_", 1)[0] == p) for p in dr.parts}
# later faces of the east arm, and the north arm
finish("open", W, new, {**w, "plant": lambda k: True}, keep=stands_on("base.fk") | stands_on("iron2.fk") | FRONTS | hubs_ground())
alt = Draw()
for r, n in (("stone-furnace", 8), ("lab", 1), ("automation-science-pack", 20), ("assembling-machine-1", 8)): arm(alt, "h1e_" + {"stone-furnace": "kiln"}.get(r, r.split("-")[0]), *H1, "E", r, n)
arm(alt, "h1n", *H1, "N", "iron-gear-wheel", 150)
for p in alt.parts: save(alt.layout(p), p)
