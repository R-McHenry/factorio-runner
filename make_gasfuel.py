"""Petroleum burnt into rocket fuel: with research at rest nothing takes the gas, the refineries stop, and light oil (so rocket fuel) with them."""
from make_oil import *
from make_boot import limit
L = Lay("gasfuel")
L.put(CP, 12, 57, "S", recipe="solid-fuel-from-petroleum-gas"); L.ins(13, 60, "N")
L.put(CP, 13, 65, "S", recipe="solid-fuel-from-petroleum-gas"); L.ins(14, 64, "S")
L.pipe((5, 73), (17, 73)); L.pipe((15, 72), (15, 68)); L.pipe_ug((17, 72), (17, 62)); L.pipe((17, 61), (17, 60), (14, 60))
L.ins(15, 62, "W", **limit("rocket-fuel", 250))
off = cells_of("chem_all", "chem2", "wells", "concrete", "kiln", "silo", "bench2", "works", "bus3"); print("clash", off & set(L.at))
from lib import read_layout
C = Lay("x")
L.save(pole=MED, stand=[p for p in poles_of("chem_all") + poles_of("bench2") if 0 < p[1] < 22 and 50 < p[2] < 80], off=off); dark(L); print([p for p in poles_of("chem_all") + poles_of("bench2") if 0 < p[1] < 22 and 50 < p[2] < 80])
