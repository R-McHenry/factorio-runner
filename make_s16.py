"""s16: refined concrete on the south shore (its own ice melter beside it); more shops on the ring; modules into what stands."""
from lib import *
from make_s13 import shop
if __name__ == "__main__":
    a = Lay("s16a_refined")
    a.add(CHEM, -49, -71, "W", recipe="ice-melting"); a.add(A2, -45, -71, "W", recipe="refined-concrete"); a.pipe((-47, -72), (-47, -70))
    a.ins(-49, -73, "N"); a.add(REQ, -49, -74, **reqs(ice=20)); a.ins(-45, -73, "N"); a.add(REQ, -45, -74, **reqs(concrete=60, steel_plate=5, iron_stick=40))
    a.ins(-43, -71, "W", **limit("refined-concrete", 300)); a.add(PASS, -42, -71, bar=4); a.write()
    shop("steelchest", -40, "steel-chest", 40); shop("requester", -36, "requester-chest", 20, steel_chest=10); shop("stick", -56, "iron-stick", 300); shop("eff", -56, "efficiency-module", 100, bar=5)
    shop("prod", -56, "productivity-module", 60, bar=4); shop("accu", -36, "accumulator", 40); shop("passive", -36, "passive-provider-chest", 20, steel_chest=10)
    shop("emp", -40, "electromagnetic-plant", 4, holmium_plate=150, refined_concrete=50); shop("speed", -40, "speed-module", 60, bar=4)
    shop("pump", -40, "pump", 4, engine_unit=5, pipe=10); shop("chem40", -40, "chemical-plant", 8, pipe=20); shop("thruster", -40, "thruster", 4, electric_engine_unit=10); shop("steel36", -36, "steel-chest", 40)
    shop("pipe40", -40, "pipe", 160, bar=3); shop("repair", -36, "repair-pack", 200, bar=3); shop("collector36", -36, "asteroid-collector", 5); shop("solar36", -36, "solar-panel", 24); shop("long", -36, "long-handed-inserter", 24); shop("turret36", -36, "gun-turret", 16); shop("floor36", -36, "space-platform-foundation", 600, bar=14, steel_plate=200)
