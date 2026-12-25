"""Rockets for the spider: bricks for the military packs (p5), an explosives plant on the sulfur chest and a rocket hand at the small shop (p6)."""
import fac; from parts import *
b = Lay("bricks")          # round the stone drill's chest 60,-13; the furnaces come with their coal, no robot brings more
F = load("coal", 50, 1)
b.ins(59, -13, "W"); b.add("stone-furnace", 58, -13, **F); b.ins(58, -15, "N"); b.add("storage-chest", 58, -16)
b.ins(60, -14, "N"); b.add("stone-furnace", 61, -15, **F); b.ins(59, -16, "W")
b.cover(near=["port_ne", "stone1"]); b.link(near=["port_ne", "stone1"]); b.save()
x = Lay("explo")
x.ins(-2, -41, "W"); x.add("chemical-plant", -4, -41, recipe="explosives", **load("coal", 50, 2)); x.ins(-2, -40, "E"); x.add("passive-provider-chest", -1, -40)          # the chest stands where the port 24,-32 reaches (x >= -1)
for c in ((-3, -47), (-4, -47), (-5, -47), (-6, -47), (-6, -46), (-6, -45), (-6, -44), (-6, -43), (-5, -43)): x.add("pipe", *c)
x.cover(near=["blue", "taps"]); x.link(near=["blue", "taps"]); x.save()
r = Lay("h1s_rocket", over=["plant", "op_frame"]); r.ins(22, 5, "S"); r.ins(20, 7, "W", **upto("rocket", 200)); r.save()
