"""The opening: the kit's three assemblers round one hub, a hub that smelts the kit's ore, burner pits, first turrets."""
import fac; from parts import *
fac.STANDING[:] = ["kit", "plant"]
def done(l): l.save(); fac.STANDING.append(l.name); return l
H1, T, SM = (22, 4), (26, 13), (16, 27)
f = Lay("op_frame"); hub_core(f, *H1, copper_plate=60, iron_plate=40, copper_cable=60)
f.add("requester-chest", *T, request_filters=req(electronic_circuit=20, iron_gear_wheel=20, transport_belt=8)); f.pole(T[0] + 1, T[1] + 1); f.pole(T[0] + 5, T[1] - 1)
f.link(near=["plant"]); done(f)
def side(name, hub, s, recipe, limit=None, **k): l = Lay(name); hub_side(l, *hub, s, recipe, limit, **k); return done(l)
side("h1_gear", H1, "E", "iron-gear-wheel", 40, fast=True); side("h1_cable", H1, "W", "copper-cable", 130, fast=True)
side("h1_circ", H1, "N", "electronic-circuit", 40, fast=True); side("h1_red", H1, "S", "automation-science-pack", 60, fast=True)
b = Lay("t_bench"); x, y = T; b.ins(x + 1, y, "E"); b.add("assembling-machine-1", x + 3, y, recipe="stone-furnace"); b.ins(x + 5, y, "E"); b.add("passive-provider-chest", x + 6, y); b.save()
l = Lay("labs1"); l.ins(x - 1, y, "W"); l.add("lab", x - 3, y); l.ins(x, y + 1, "S"); l.add("lab", x, y + 3); done(l)
l = Lay("labs2"); l.ins(x + 1, y, "E"); l.add("lab", x + 3, y); l.ins(x, y - 1, "N"); l.add("lab", x, y - 3); done(l)
s = Lay("smelt0"); x, y = SM; s.add("requester-chest", x, y, request_filters=req(coal=20, iron_ore=100, copper_ore=30)); s.pole(x + 1, y + 1)
for sd, (hx, hy), (fx, fy), (ox, oy, od), (cx, cy), ore in (("E", (1, 0), (3, 0), (4, 0, "E"), (5, 0), "iron-ore"), ("S", (0, 1), (1, 3), (0, 4, "S"), (0, 5), "iron-ore"), ("W", (-1, 0), (-2, 0), (-2, 1, "S"), (-2, 2), "iron-ore"), ("N", (0, -1), (1, -2), (2, -2, "E"), (3, -2), "copper-ore")):
    s.ins(x + hx, y + hy, sd, **filt(ore, "coal")); s.add("stone-furnace", x + fx, y + fy); s.ins(x + ox, y + oy, od); s.add("passive-provider-chest" if sd == "E" else "storage-chest", x + cx, y + cy)
s.link(near=["kit", "op_frame"]); done(s)
p = Lay("ports1"); p.add("roboport", -40, 56); p.pole(-38, 53); p.add("roboport", 40, 38); p.pole(37, 38)
p.link(near=["plant", "op_frame", "smelt0"]); done(p)
for i, (cx, cy, ore) in enumerate(((-13, 68, "iron-ore"), (-21, 68, "iron-ore"), (-29, 68, "iron-ore"), (-47, 35, "copper-ore"))):
    q = Lay(f"pit{i}"); pit(q, cx, cy, ore); q.cover(near=["ports1"] + [f"pit{k}" for k in range(i)]); q.link(near=["ports1"] + [f"pit{k}" for k in range(i)]); done(q)
c = Lay("coal0"); coalpair(c, 44, 46); c.cover(near=["ports1"]); c.link(near=["ports1"]); done(c)
g = Lay("guns0")
for x, y in ((-32, 78), (-29, 78), (-26, 78), (-35, 78), (-35, 75), (-38, 75), (-38, 72), (-23, 78)): g.add("gun-turret", x, y, **AMMO(10))
g.save()
