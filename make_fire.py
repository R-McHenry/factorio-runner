"""What the fire ring needs: engines from the works' last engine maker into a chest, and the first shop's hands for flame turrets."""
import fac; from parts import *
fac.STANDING[:] = "kit plant op_frame port_ne stone1 mall1 block_belts block blue feed circ blue_port lab_belt".split(); fac.LATER[:] = []
t = Lay("eng_tap"); t.ins(32, -26, "E", **upto("engine-unit", 100)); t.add("storage-chest", 33, -26); t.cover(near=["blue"]); t.link(near=["blue"]); t.save()
v = Lay("mall1_fl", over=["mall1", "sc_red"]); v.ins(16, 26, "N"); v.ins(14, 24, "W", **upto("flamethrower-turret", 8)); v.save()
