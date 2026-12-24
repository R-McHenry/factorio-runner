"""station.py: the first space station, over Vulcanus. Its hub's middle is the cell corner 0,0 (hub cells -4..3).
Collectors north and west bring oxide chunks into the hold, a crusher makes ice of them, an assembler makes white packs of ice,
iron and carbon. Iron and carbon ride up from the ground. `python challenge/station.py` writes out/station.fkp"""
from b import *
space = Site()
for x in range(-4, 4):
    for y in range(-4, 4): space.cells[(x, y)] = "the hub"
s = space.layer("station")
OX = {"chunk-filter": J(["oxide-asteroid-chunk"])}
for x in (-3, 1):
    s.add("asteroid-collector", x, -7, "N", **OX); s.add("inserter", x, -5, "N")
s.add("asteroid-collector", -7, 0, "W", **OX); s.add("inserter", -5, 0, "W")
s.add("crusher", 6, -2, "N", recipe="oxide-asteroid-crushing")
s.add("inserter", 4, -3, "W", **filters(["oxide-asteroid-chunk"])); s.add("inserter", 4, -1, "E")
s.add("assembling-machine-2", 6, 2, recipe="space-science-pack")
s.add("inserter", 4, 1, "W"); s.add("inserter", 4, 3, "E")
# medium asteroids come too, even to a station that stands still: five guns fed out of the hold, their rounds pressed aboard.
# The press's hand is wired to the hub (the plan's `wire`), so it stops at sixty rounds
for hx, hy, d, tx, ty in ((3, -5, "S", 4, -6), (-5, -3, "E", -6, -3), (-5, 3, "E", -6, 4), (4, -4, "W", 6, -4), (2, 4, "N", 3, 6)):
    s.add("inserter", hx, hy, d); s.add("gun-turret", tx, ty)
s.add("assembling-machine-2", -3, 6, recipe="firearm-magazine"); s.add("inserter", -2, 4, "S")
s.add("inserter", -4, 4, "N", circuit_enabled="true", circuit_condition=J({"comparator": "<", "constant": 60, "first_signal": {"name": "firearm-magazine", "type": "item"}}))
for x, y in ((0, 6), (5, 6), (-1, 9), (2, 9), (5, 9), (-1, 13), (2, 13), (5, 13)): s.add("solar-panel", x, y)
for x, y in ((-1, -5), (2, -5), (-5, -2), (-5, 2), (0, 4), (4, 0), (2, 7), (2, 11)): s.pole(x, y)
s.write()
F = {(x, y) for x, y in space.cells if not (-5 <= x <= 4 and -5 <= y <= 4)}
print("foundation beyond the starter floor:", len(F))
