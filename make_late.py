"""Late small works: stone for the concrete (two drills to one chest, and the first drill's chest again), the small shop's south side for fast hands."""
import fac; from parts import *
fac.STANDING[:] = ["silo_works", "taps", "blue", "blue_port", "port_ne", "ring", "coalway"]; fac.LATER[:] = []
s = Lay("stone2", over=[]); s.add("electric-mining-drill", 62, -18, "W"); s.add("electric-mining-drill", 58, -18, "E"); s.add("passive-provider-chest", 60, -18); s.add("passive-provider-chest", 60, -13)
s.cover(near=["silo_works", "port_ne"]); s.link(near=["silo_works", "port_ne"]); s.save()
v = Lay("h1s_fast-inserter", over=["plant", "op_frame"]); v.ins(22, 5, "S"); v.ins(20, 7, "W", **upto("fast-inserter", 14)); v.save()
v = Lay("pu_hand", over=["silo_works"]); v.ins(54, -34, "E", "fast-inserter"); v.save()
v = Lay("lds_hand", over=["silo_works"]); v.ins(50, -36, "N", **upto("low-density-structure", 200)); v.save()
v = Lay("m1w_steel-furnace", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("steel-furnace", 9)); v.save()
for it, lim in (("asteroid-collector", 2), ("crusher", 2)): v = Lay(f"m1w_{it}", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto(it, lim)); v.save()
v = Lay("m1w_low-density-structure", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("low-density-structure", 200)); v.save()
v = Lay("m1w_steel-furnace", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("steel-furnace", 9)); v.save()
v = Lay("h1n_engine-unit", over=["plant"]); v.ins(22, 3, "N"); v.ins(24, 2, "E", **upto("engine-unit", 40)); v.save()
v = Lay("m1n_cargo-landing-pad", over=["mall1", "sc_red"]); v.ins(16, 26, "N"); v.ins(14, 24, "W", **upto("cargo-landing-pad", 1)); v.save()
j = Lay("west_join", over=[]); j.add("transport-belt", -140, 82, "S"); j.add("transport-belt", -140, 83, "E"); j.save()          # a belt cannot enter a splitter from its side: the north row runs in from the side of the south one
v = Lay("plastic_hand", over=["blue", "taps"]); v.ins(40, -34, "S", **upto("plastic-bar", 4000)); v.save()
for it, lim in (("pipe-to-ground", 40),): v = Lay(f"h1n_{it}", over=["plant"]); v.ins(22, 3, "N"); v.ins(24, 2, "E", **upto(it, lim)); v.save()
v = Lay("steel_hands", over=["steel", "steel_b", "steel_d"])
for y in (34, 36, 38, 41, 43, 45, 48, 50, 52): v.ins(19, y, "W")
v.save()
v = Lay("m1n_floor", over=["mall1", "sc_red"]); v.ins(16, 26, "N", "fast-inserter"); v.ins(14, 24, "W", **upto("space-platform-foundation", 130)); v.save()
for it, lim in (("thruster", 1), ("chemical-plant", 3)): v = Lay(f"m1w_{it}", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto(it, lim)); v.save()
v = Lay("ore_hand", over=["taps", "steel", "steel_b"]); v.ins(24, 34, "E", **{**filt("iron-ore"), **upto("iron-ore", 400)}); v.save()
v = Lay("m1w_pipe-to-ground", over=["mall1", "sc_red"]); v.ins(15, 27, "W"); v.ins(13, 25, "N", **upto("pipe-to-ground", 6)); v.save()
