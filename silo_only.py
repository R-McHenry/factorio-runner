"""The rocket silo on its ground between the two hands of the silo works, with a roboport over it so that robots reach it: out/silo.fkp"""
import fac; from parts import *
fac.STANDING[:] = ["silo_works", "taps", "blue", "blue_port", "port_ne", "ring", "coalway"]; fac.LATER[:] = []
s = Lay("silo", over=[]); s.add("rocket-silo", 54, -43, recipe="rocket-part"); s.add("roboport", 60, -50)
s.cover(near=["silo_works"]); s.link(near=["silo_works", "blue"]); s.save()
v = Lay("ac_hub", over=fac.STANDING + ["s_drill", "s_circ", "s_mags", "s_guns"]); v.ins(-8, 20, "E", "fast-inserter"); v.ins(-6, 18, "N", **upto("advanced-circuit", 60)); v.save()
