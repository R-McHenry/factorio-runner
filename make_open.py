"""The opening: the kit's three assemblers round one hub, a hub that smelts the kit's ore, burner pits, first turrets."""
import fac; from parts import *
fac.STANDING[:] = ["kit", "plant"]; fac.LATER[:] = ["fe1", "cu1", "coal_line", "coal_more", "arm1", "arm1e", "coalfeed", "s_guns", "s_drill", "s_circ", "s_mags"] + [f"fe1_d{i}" for i in range(4)]
def done(l): l.save(); fac.STANDING.append(l.name); return l
H1, T, SM = (22, 4), (26, 13), (16, 27)
f = Lay("op_frame"); hub_core(f, *H1, copper_plate=60, iron_plate=40, copper_cable=60)
f.add("requester-chest", *T, request_filters=req(electronic_circuit=20, iron_gear_wheel=20, transport_belt=8)); f.pole(T[0] + 1, T[1] + 1); f.pole(T[0] + 5, T[1] - 1)
f.link(near=["plant"]); done(f)
def side(name, hub, s, recipe, limit=None, **k): l = Lay(name); hub_side(l, *hub, s, recipe, limit, **k); return done(l)
side("h1_gear", H1, "E", "iron-gear-wheel", 25, fast=True); side("h1_cable", H1, "W", "copper-cable", 60, fast=True)
side("h1_circ0", H1, "N", "electronic-circuit", 100, fast=True); fac.STANDING.remove("h1_circ0"); side("h1_circ", H1, "N", "electronic-circuit", 30, fast=True); side("h1_red", H1, "S", "automation-science-pack", 8, fast=True)
b = Lay("t_bench"); x, y = T; b.ins(x + 1, y, "E"); b.add("assembling-machine-1", x + 3, y, recipe="stone-furnace"); b.ins(x + 5, y, "E"); b.add("passive-provider-chest", x + 6, y); b.save()
l = Lay("labs1"); l.ins(x - 1, y, "W"); l.add("lab", x - 3, y); l.ins(x, y + 1, "S"); l.add("lab", x, y + 3); done(l)
l = Lay("labs2"); l.ins(x + 1, y, "E"); l.add("lab", x + 3, y); l.ins(x, y - 1, "N"); l.add("lab", x, y - 3); done(l)
s = Lay("smelt0"); x, y = SM; s.add("requester-chest", x, y, request_filters=req(coal=20, iron_ore=100, copper_ore=30)); s.pole(x + 1, y + 1)
for sd, (hx, hy), (fx, fy), (ox, oy, od), c, ore in (("E", (1, 0), (3, 0), (3, 1, "S"), (3, 2), "iron-ore"), ("S", (0, 1), (1, 3), (2, 2, "E"), None, "iron-ore"), ("W", (-1, 0), (-2, 0), (-2, 1, "S"), (-2, 2), "iron-ore"), ("N", (0, -1), (1, -2), (2, -2, "E"), (3, -2), "copper-ore")):
    s.ins(x + hx, y + hy, sd); s.add("stone-furnace", x + fx, y + fy); s.ins(x + ox, y + oy, od); c and s.add("storage-chest", x + c[0], y + c[1])
s.link(near=["kit", "op_frame"]); done(s)
p = Lay("ports1"); p.add("roboport", -25, 56); p.pole(-23, 52); p.add("roboport", 40, 38); p.pole(37, 38)
p.link(near=["plant", "op_frame", "smelt0"]); done(p)
for i, (cx, cy, ore) in enumerate(((-13, 68, "iron-ore"), (-21, 68, "iron-ore"), (-29, 68, "iron-ore"), (-47, 35, "copper-ore"))):
    q = Lay(f"pit{i}"); pit(q, cx, cy, ore); q.cover(near=["ports1"] + [f"pit{k}" for k in range(i)]); q.link(near=["ports1"] + [f"pit{k}" for k in range(i)]); done(q)
c = Lay("coal0"); coalpair(c, 44, 46); c.cover(near=["ports1"]); c.link(near=["ports1"]); done(c)
g = Lay("guns0")
for x, y in ((-38, 72), (-40, 72), (-38, 70), (-40, 70), (-38, 68), (-40, 68), (-38, 74), (-40, 74)): g.add("gun-turret", x, y, **AMMO(10))
g.save()
# --- drills into chests: the belt mine of later, with a chest where its belt will run (y 74); robots carry the ore to the smelting hubs
s = Lay("smelt1"); x, y = 28, 25; s.add("requester-chest", x, y, request_filters=req(coal=20, iron_ore=100)); s.pole(x + 1, y + 1)
for sd, (hx, hy), (fx, fy), (ox, oy, od), c in (("E", (1, 0), (3, 0), (3, 1, "S"), (3, 2)), ("S", (0, 1), (1, 3), (2, 2, "E"), None), ("W", (-1, 0), (-2, 0), (-2, 1, "S"), (-2, 2)), ("N", (0, -1), (1, -2), (2, -2, "E"), (3, -2))):
    s.ins(x + hx, y + hy, sd); s.add("stone-furnace", x + fx, y + fy); s.ins(x + ox, y + oy, od); c and s.add("storage-chest", x + c[0], y + c[1])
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
ASK2 = dict(iron_plate=80, iron_gear_wheel=60, copper_plate=30, electronic_circuit=9)
hub("h2a", H2, ASK2, ["op_frame", "kit"], W=("assembling-machine-1", 2))
for n, s, r, k in (("h2b", "N", "electric-mining-drill", 8), ("h2c", "E", "gun-turret", 2), ("h2d", "S", "firearm-magazine", 60)): side(n, H2, s, r, k)
ASK3 = dict(iron_plate=80, iron_gear_wheel=20, electronic_circuit=8, inserter=6)
hub("h3a", H3, ASK3, ["op_frame", "kit", "port_ne"], S=("inserter", 26))
side("h3b", H3, "N", "transport-belt", 150, chest="active-provider-chest"); side("h3c", H3, "W", "long-handed-inserter", 18, chest="storage-chest"); side("h3d", H3, "E", "transport-belt", 100)
H4 = (22, -6)
fac.STANDING.remove("h2c")
l = Lay("h4"); hub_core(l, *H4, iron_plate=60, iron_gear_wheel=60, copper_plate=60)
for s in "EW": hub_side(l, *H4, s, "gun-turret", 40, chest="storage-chest")
l.link(near=["op_frame", "h2a"]); done(l)
side("h2e", H2, "E", "gun-turret", 14)

fac.STANDING.append("h2e")
q = Lay("cuA")          # two pairs of electric drills on copper, chests where the belt will run; robots haul to the kit's smelting hub
for x, ch in ((-46, "storage-chest"), (-49, "storage-chest")):
    q.add("electric-mining-drill", x, 29, "S"); q.add("electric-mining-drill", x, 33, "N"); q.add(ch, x, 31)
q.pole(-44, 30); fac.LATER.append("cu1_d0"); q.link(near=["ports1"]); q.save()

fac.STANDING.remove("h1_red"); side("h1_guns", H1, "S", "gun-turret", 14, fast=True)

side("h1_am", H1, "S", "assembling-machine-1", 4, fast=True)
side("h1_mags", H1, "S", "firearm-magazine", 60, fast=True); side("h1_mags_x", H1, "S", "firearm-magazine", 900)
side("h1_furn", H1, "W", "stone-furnace", 40, fast=True); side("h1_ins", H1, "W", "inserter", 40, fast=True)
side("h1_lab", H1, "W", "lab", 10, fast=True)
side("h1_amN", H1, "N", "assembling-machine-1", 8)
side("h1_am2", H1, "W", "assembling-machine-2", 8)
side("h1_poles", H1, "W", "small-electric-pole", 30); side("h1_mpoles", H1, "W", "medium-electric-pole", 30)
side("h1_stick", H1, "N", "iron-stick", 60)
side("h1_amS", H1, "S", "assembling-machine-1", 16); side("h1_labs", H1, "W", "lab", 14)
side("h1_insS", H1, "S", "inserter", 60)
