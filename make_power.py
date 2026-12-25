"""Home's power after the kit's hundred fuel cells: fourteen boilers and twenty-eight engines (25 MW) by the lake, on the coal belt's end carried on from -2,-44, with rocket fuel
and stored coal by robot onto its empty lane."""
from lib import *
L = Lay("steam_home")
L.ug((-2, -44), (-2, -41)); L.belt((-2, -40), (-2, -32), (3, -32), (3, -26)); L.ug((3, -25), (3, -23)); L.belt((3, -22), (43, -22), (43, -1))
for i in range(7):
    y = -21 + 3 * i
    L.put("boiler", 40, y, "W"); L.ins(42, y + 1, "E"); L.put("steam-engine", 35, y, "E"); L.put("steam-engine", 30, y, "E")
    L.put("boiler", 45, y, "E"); L.ins(44, y + 1, "W"); L.put("steam-engine", 47, y, "E"); L.put("steam-engine", 52, y, "E")
L.pipe((41, 0), (46, 0)); L.pipe_ug((46, 1), (46, 10)); L.pipe_ug((46, 11), (46, 20)); L.pipe((46, 21), (46, 21)); L.put("offshore-pump", 46, 22, "S")
for x in (8, 11): L.ins(x, -21, "S", kind="fast-inserter"); L.ask(x, -20, {"coal": 200})
L.ins(14, -21, "S", kind="fast-inserter"); L.ask(14, -20, {"rocket-fuel": 20})
L.save(pole="medium-electric-pole", stand=[("medium-electric-pole", 18, -21)], off={(x, y) for x in range(-8, 80) for y in range(-60, 24) if x < 28 and not (4 <= x <= 27 and -21 <= y <= -17)} | {(x, -24) for x in range(-8, 80)})
