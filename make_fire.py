"""What the fire ring needs: engines from the works' last engine maker into a chest, and the first shop's hands for flame turrets."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame port_ne stone1 mall1 block_belts block blue feed circ blue_port lab_belt".split(); fac.LATER[:] = []
t = Lay("eng_tap"); t.ins(32, -26, "E", **upto("engine-unit", 100)); t.add("storage-chest", 33, -26); t.cover(near=["blue"]); t.link(near=["blue"]); t.save()
v = Lay("mall1_fl", over=["mall1", "sc_red"]); v.ins(16, 26, "N"); v.ins(14, 24, "W", **upto("flamethrower-turret", 8)); v.save()
# one side of the first shop turned to a new work: its two hands, the last one with the new limit (the old hand may hold the old goods)
def turn(side, item, limit):
    v = Lay(f"m1{side}_{item}", over=["mall1", "sc_red"])
    if side == "n": v.ins(16, 26, "N"); v.ins(14, 24, "W", **upto(item, limit))
    if side == "w": v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto(item, limit))
    if side == "e": v.ins(17, 27, "E"); v.ins(19, 29, "S", **upto(item, limit))
    if side == "s": v.ins(16, 28, "S"); v.ins(18, 30, "E", **upto(item, limit))
    v.save()
for a in (("n", "passive-provider-chest", 14), ("n", "chemical-plant", 9), ("n", "gun-turret", 40), ("n", "rocket-silo", 1), ("n", "space-platform-foundation", 80), ("n", "space-platform-starter-pack", 1),
          ("w", "flying-robot-frame", 20), ("w", "construction-robot", 40), ("e", "flamethrower-turret", 6), ("s", "piercing-rounds-magazine", 400)): turn(*a)
for it, lim in (("steel-chest", 14), ("logistic-robot", 10), ("construction-robot", 10), ("repair-pack", 60)): v = Lay(f"h1n_{it}", over=["plant"]); v.ins(22, 3, "N"); v.ins(24, 2, "E", **upto(it, lim)); v.save()
P = "passive-provider-chest"
b = Lay("belt_tap", over=["h3a"]); b.ins(63, 34, "E", **{**filt("transport-belt"), **upto("transport-belt", 200)}); b.add(P, 64, 34); b.cover(near=["block", "block_labs" if os.path.exists(f"{OUT}/block_labs.fkp") else "block"]); b.link(near=["block", "block_labs"]); b.save()
m = Lay("mags3"); m.add(P, -9, 29); m.save()
v = Lay("h3_under", over=["plant", "h3a", "h3b", "h3c", "op_frame"]); v.ins(40, 5, "S"); v.ins(38, 7, "W", **upto("underground-belt", 40)); v.add("storage-chest", 37, 7); v.save()      # H3's south side: undergrounds for repairs and the coal belt

b = Lay("brick2", over=["silo_works"]); b.add("stone-furnace", 60, -28); b.save()
v = Lay("drill26", over=["s_drill"]); v.ins(-6, 18, "N", **upto("electric-mining-drill", 26)); v.save()
v = Lay("m1n_roboport", over=["mall1", "sc_red"]); v.ins(16, 26, "N"); v.ins(14, 24, "W", **upto("roboport", 3)); v.save()
v = Lay("m1w_roboport", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("roboport", 3)); v.save()
