"""The opening: the kit's three assemblers round one hub, a hub that smelts the kit's ore, burner pits, first turrets."""
import fac; from parts import *
fac.STANDING[:] = ["kit", "plant"]
def done(l): l.save(); fac.STANDING.append(l.name); return l
H1, T, SM = (22, 4), (26, 13), (16, 27)
f = Lay("op_frame"); hub_core(f, *H1, copper_plate=60, iron_plate=40, copper_cable=60)
f.add("requester-chest", *T, request_filters=req(electronic_circuit=20, iron_gear_wheel=20, transport_belt=8)); f.pole(T[0] + 1, T[1] + 1); f.pole(T[0] + 5, T[1] - 1)
f.link(near=["plant"]); done(f)
def side(name, hub, s, recipe, limit=None, **k): l = Lay(name); hub_side(l, *hub, s, recipe, limit, **k); return done(l)
side("h1_gear", H1, "E", "iron-gear-wheel", 25, fast=True); side("h1_cable", H1, "W", "copper-cable", 130, fast=True)
side("h1_circ", H1, "N", "electronic-circuit", 40, fast=True); side("h1_red", H1, "S", "automation-science-pack", 8, fast=True)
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
# --- drills into chests: the belt mine of later, with a chest where its belt will run (y 74); robots carry the ore to the smelting hubs
s = Lay("smelt1"); x, y = 28, 25; s.add("requester-chest", x, y, request_filters=req(coal=20, iron_ore=100)); s.pole(x + 1, y + 1)
for sd, (hx, hy), (fx, fy), (ox, oy, od), (cx, cy) in (("E", (1, 0), (3, 0), (4, 0, "E"), (5, 0)), ("S", (0, 1), (1, 3), (0, 4, "S"), (0, 5)), ("W", (-1, 0), (-2, 0), (-2, 1, "S"), (-2, 2)), ("N", (0, -1), (1, -2), (2, -2, "E"), (3, -2))):
    s.ins(x + hx, y + hy, sd); s.add("stone-furnace", x + fx, y + fy); s.ins(x + ox, y + oy, od); s.add("passive-provider-chest" if sd == "E" else "storage-chest", x + cx, y + cy)
s.link(near=["kit", "smelt0", "op_frame"]); done(s)
fr = Lay("mine_poles")
for px in (-9, -16, -23, -30): fr.pole(px, 73)
fr.link(near=["ports1"]); done(fr)
for i, xs in enumerate(((-21, -18), (-28, -25), (-14, -11))):
    m = Lay(f"mine{i}")
    for k, mx in enumerate(xs):
        m.add("electric-mining-drill", mx, 72, "S"); m.add("electric-mining-drill", mx, 76, "N"); m.add("storage-chest" if k else "passive-provider-chest", mx, 74)
    m.save()
h = Lay("handW"); h.ins(21, 4, "W", "fast-inserter"); h.save()      # taken out and set again when its machine changes work: it may hold what the new recipe never wants
def hub(name, at, asks, near, **sides):
    l = Lay(name); hub_core(l, *at, **asks)
    for s, (r, n) in sides.items(): hub_side(l, *at, s, r, n)
    l.link(near=near); return done(l)
H2, H3 = (31, 4), (40, 4)
pn = Lay("port_ne"); pn.add("roboport", 38, -12); pn.pole(36, -9); pn.link(near=["op_frame", "kit"]); done(pn)
hub("h2", H2, dict(iron_plate=80, iron_gear_wheel=60, copper_plate=40, electronic_circuit=20), ["op_frame", "kit"], E=("gun-turret", 20), S=("firearm-magazine", 100), W=("assembling-machine-1", 4), N=("electric-mining-drill", 4))
hub("h3", H3, dict(iron_plate=80, iron_gear_wheel=40, electronic_circuit=30, inserter=10, transport_belt=20), ["h2"], E=("transport-belt", 200), S=("inserter", 50), W=("long-handed-inserter", 40), N=("underground-belt", 20))
