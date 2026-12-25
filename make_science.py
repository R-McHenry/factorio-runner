"""Science: hubs the robots feed. Red on the old smelting hub's place, green by the hands and belts, a field of eight labs."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame h1_gear h1_circ h1_am h1_furn labs1 ports1 mine_poles coal0 port_ne h3a h3b h3c fe1 arm1 arm1e s_guns s_drill s_circ coal_line coal_more cu1 cu1_d0 cu1_d1 stone1".split(); fac.LATER[:] = []
def done(l): l.save(); fac.STANDING.append(l.name); return l
def hub(name, at, asks, near, sides, recipe, limit, chests):
    l = Lay(name); hub_core(l, *at, **asks)
    for s, c in zip(sides, chests): hub_side(l, *at, s, recipe, limit, chest=c)
    l.cover(near=near); l.link(near=near); return done(l)
P, S = "passive-provider-chest", "storage-chest"      # ten providers are all in use; a storage chest gives as well
R, G, L = (16, 27), (51, 4), (50, -16)
def ring(name, at, asks, recipe, near, limit=None, chest=S, kind="assembling-machine-1"):
    """Four machines round a requester; they hand their work to two chests between them (E and S to one, W and N to the other)."""
    x, y = at; l = Lay(name); hub_core(l, x, y, **asks)
    for (hx, hy), (mx, my), d in (((1, 0), (3, 0), "E"), ((0, 1), (0, 3), "S"), ((-1, 0), (-3, 0), "W"), ((0, -1), (0, -3), "N")):
        l.ins(x + hx, y + hy, d); l.add(kind, x + mx, y + my, recipe=recipe)
    lim = upto(recipe, limit) if limit else {}
    l.ins(x + 3, y + 2, "S", **lim); l.add(chest, x + 3, y + 3); l.ins(x + 2, y + 3, "E", **lim)
    l.ins(x - 3, y - 2, "N", **lim); l.add(chest, x - 3, y - 3); l.ins(x - 2, y - 3, "W", **lim)
    l.cover(near=near); l.link(near=near); l.save(); return l
ring("sc_red", R, dict(iron_gear_wheel=30, copper_plate=30), "automation-science-pack", ["kit", "op_frame"], 100)
ring("sc_green", G, dict(inserter=20, transport_belt=20), "logistic-science-pack", ["h3a", "port_ne"], 100)
for n, a, q, r, near in (("sc_red2", R, dict(iron_gear_wheel=40, copper_plate=40), "automation-science-pack", ["kit", "op_frame"]), ("sc_green2", G, dict(inserter=30, transport_belt=30), "logistic-science-pack", ["h3a", "port_ne"])):
    ring(n, a, q, r, near, 200, S, "assembling-machine-2")
fac.STANDING += ["sc_red", "sc_green"]
l = Lay("labs8"); x, y = L; l.add("requester-chest", x, y, request_filters=req(automation_science_pack=20, logistic_science_pack=20, military_science_pack=20)); l.pole(x + 1, y + 1)
for dx, dy, d in ((1, 0, "E"), (0, 1, "S"), (-1, 0, "W"), (0, -1, "N")):
    l.ins(x + dx, y + dy, d); l.add("lab", x + 3 * dx, y + 3 * dy); l.ins(x + 5 * dx, y + 5 * dy, d); l.add("lab", x + 7 * dx, y + 7 * dy)
l.cover(near=["port_ne"]); l.link(near=["port_ne"]); done(l)

# the arms depot: rounds and turrets come to the front by the logistic robots, so that the builders' trips are short
d = Lay("depot"); d.add("requester-chest", -20, 58, request_filters=req(firearm_magazine=100, gun_turret=6))
d.ins(-19, 58, "E"); d.add("passive-provider-chest", -18, 58); d.cover(near=["ports1", "mine_poles"]); d.link(near=["ports1", "mine_poles"]); d.save()

e = Lay("labs16", over=["labs8"]); x, y = L          # the field grows by eight: each lab hands on what it does not use
for dx, dy, d in ((1, 0, "E"), (0, 1, "S"), (-1, 0, "W"), (0, -1, "N")): e.ins(x + 9 * dx, y + 9 * dy, d); e.add("lab", x + 11 * dx, y + 11 * dy)
e.ins(53, -18, "N"); e.add("lab", 53, -20); e.ins(53, -14, "S"); e.add("lab", 53, -12); e.ins(46, -18, "N"); e.add("lab", 46, -20); e.ins(46, -14, "S"); e.add("lab", 45, -12)
e.cover("small-electric-pole", near=["labs8", "port_ne", "stone1", "sc_green"]); e.link("small-electric-pole", near=["labs8", "port_ne", "stone1", "sc_green"]); e.save()

# the two robot-fed rings become shops: every side its own work, its own limit
def mall(name, at, asks, works, near, skip=()):
    x, y = at; l = Lay(name, over=["sc_red", "sc_green"]); hub_core(l, x, y, **asks)
    for (hx, hy), (mx, my), d, (ox, oy, od) in (((1, 0), (3, 0), "E", (3, 2, "S")), ((0, 1), (0, 3), "S", (2, 3, "E")), ((-1, 0), (-3, 0), "W", (-3, -2, "N")), ((0, -1), (0, -3), "N", (-2, -3, "W"))):
        r, n = works[d]
        if d == "N" and r == "stone-brick": l.ins(x, y - 1, "N", **filt("stone", "coal")); l.add("stone-furnace", x, y - 2); l.ins(x - 2, y - 3, "W", **upto(r, n)); continue
        l.ins(x + hx, y + hy, d); l.add("assembling-machine-1" if r != "assembling-machine-2x" else "", x + mx, y + my, recipe=r); l.ins(x + ox, y + oy, od, **upto(r, n))
    l.add(S, x + 3, y + 3); l.add(S, x - 3, y - 3); l.cover(near=near); l.link(near=near); l.save()
mall("mall1", R, dict(iron_plate=60, steel_plate=20, iron_gear_wheel=40, electronic_circuit=30, transport_belt=20, pipe=30), dict(E=("assembling-machine-1", 34), S=("underground-belt", 110), W=("pipe-to-ground", 30), N=("splitter", 16)), ["sc_red", "kit", "op_frame"])
mall("mall2", G, dict(steel_plate=30, iron_gear_wheel=30, electronic_circuit=20, pipe=30, stone_brick=20, stone=30, coal=10, iron_plate=20, inserter=10), dict(E=("oil-refinery", 2), S=("pipe", 160), W=("long-handed-inserter", 40), N=("stone-brick", 200)), ["sc_green", "h3a", "port_ne"])
m = Lay("mall2_jack", over=["sc_red", "sc_green"]); m.ins(53, 7, "E", **upto("pumpjack", 3)); m.ins(51, 5, "S"); m.save()
m = Lay("mall1_chem", over=["sc_red", "sc_green"]); m.ins(16, 26, "N"); m.ins(14, 24, "W", **upto("chemical-plant", 3)); m.save()
