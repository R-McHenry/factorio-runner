"""The plant's second half: two more exchangers in the water line, four more turbines, and a hand that takes the spent cells out."""
from lib import *
L = Lay("power2"); M = "medium-electric-pole"
for x in range(33, 40): L.put("heat-pipe", x, 15)
for x in (35, 38):
    L.put("heat-exchanger", x, 16, "S"); L.put("steam-turbine", x, 18, "S"); L.put("steam-turbine", x, 23, "S")
L.ins(27, 12, "E"); L.put("iron-chest", 26, 12)
L.put(M, 34, 20); L.put(M, 42, 20)
L.wire_poles([(M, 30, 20)]); L.save()
O = Lay("power2_off")
print([sorted(cells_of("power2") & cells_of(n)) for n in ("plant", "boot_frame")])
