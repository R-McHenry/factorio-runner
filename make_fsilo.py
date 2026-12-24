"""Fulgora's own silo: structures and processing units off the scrap, rocket fuel brought along; its rockets lift the packs to the freighter."""
from make_fulgora import *
L = Lay("f_silo"); L.put("rocket-silo", -170, -94, recipe="rocket-part", use_transitional_requests=True)
L.ask(-160, -90, {"processing-unit": 20, "low-density-structure": 20, "rocket-fuel": 20}); L.ins(-161, -90, "E", kind="fast-inserter"); L.put("lightning-rod", -160, -94)
off = cells_of("f_rods", "f_yard") | wet(); print("clash", off & set(L.at))
L.save(pole="medium-electric-pole", stand=[p for p in poles_of("f_rods", "f_yard") if p[1] > -172 and p[2] < -70], off=off)
