"""s11: a hands that take stock off the ring's east side, each up to its limit; b the rocket silo and its feeds; slot files for the silo."""
from lib import *
from make_s1 import slot
POLES.pop("P_-63_-115", None)      # stands where the silo goes: a later paste that listed it would order the silo out
a = Lay("s11a_stock")
TAKE = [("processing-unit", 1500), ("low-density-structure", 1500), ("steel-plate", 1300), ("concrete", 1300), ("holmium-ore", 400), None, ("battery", 400), ("stone", 200), ("advanced-circuit", 500), ("copper-cable", 1500),
        ("solid-fuel", 1000), ("ice", 400), ("copper-plate", 400), ("iron-plate", 800)]
for i, t in enumerate(TAKE):
    if t: a.ins(-27, -95 + i, "W", FAST, only=t[0], **limit(*t)); a.add(PASS, -26, -95 + i)
a.pole((-25, -93), (-25, -86)); a.write()
# the silo stands where the kit's six solar panels and eight of the accumulators were: the plan takes those and one pole away first
b = Lay("s11b_silo"); X, Y = -62, -115
for y in range(-118, -106, 2): b.add("accumulator", -68, y)
b.pole((-67, -112), (-67, -118))
b.add("rocket-silo", X, Y, recipe="rocket-part", use_transitional_requests="true"); b.ins(X + 5, Y + 1, "E", FAST); b.add(REQ, X + 6, Y + 1, **reqs(processing_unit=100, low_density_structure=100, rocket_fuel=100)); 
b.pole((X + 5, Y + 2)); b.write()
s = Lay("_slot_silo"); slot(s, -40, recipe="rocket-silo", stock=1, bar=2, out=PASS, am=A2, steel_plate=1000, processing_unit=200, electric_engine_unit=200, pipe=100, concrete=1000); s.write()
s = Lay("_slot_pack"); slot(s, -40, recipe="space-platform-foundation", stock=60, bar=2, out=PASS, am=A2, steel_plate=100, copper_cable=100); s.write()
