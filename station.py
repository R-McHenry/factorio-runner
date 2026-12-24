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
for x in (-4, -1, 2, 5): s.add("solar-panel", x, 6)
for x in (-4, -1): s.add("solar-panel", x, 9)
for x, y in ((-1, -5), (-5, 2), (0, 4), (4, 0)): s.pole(x, y)
s.write()
F = {(x, y) for x, y in space.cells if not (-5 <= x <= 4 and -5 <= y <= 4)}
print("foundation beyond the starter floor:", len(F))
