"""s5: two more scrap recyclers and drills (a); the kit's reactor plant with an ice melter on the ring (b); wells (c)."""
from lib import *
import json
DR = "electric-mining-drill"
a = Lay("s5a_scrap")
for y in (-91, -89): a.tl(REC, -68, y, "E"); a.ins(-69, y, "W")
for y in (-94, ): pass
for x, y in [(-42, -109), (-39, -105), (-39, -109), (-36, -105)]: a.add(DR, x, y, "S" if y == -109 else "N")
a.belt((-35, -107), (-42, -107)); a.pole((-69, -88), (-42, -111), (-36, -111)); a.write()

b = Lay("s5b_plant"); X, Y = -27, -115
sig = json.dumps({"type": "virtual", "name": "signal-T"}, separators=(",", ":"))
b.add("nuclear-reactor", X, Y, key="reactor", read_temperature="true", temperature_signal=sig)
b.add(INS, X - 3, Y, "W", key="feed", circuit_enabled="true", circuit_condition=json.dumps({"first_signal": {"type": "virtual", "name": "signal-T"}, "comparator": "<", "constant": 650}, separators=(",", ":")))
b.add(REQ, X - 4, Y, **reqs(uranium_fuel_cell=1))
for dx, dy in [(-2, 3), (-2, 4), (-2, 5), (-1, 5), (0, 5), (1, 5), (2, 3), (2, 4), (2, 5)]: b.add("heat-pipe", X + dx, Y + dy)
b.add(PIPE, X, Y + 6)
for dx in (-2, 2): b.add("heat-exchanger", X + dx, Y + 6, "S"); b.add("steam-turbine", X + dx, Y + 10, "S"); b.add("steam-turbine", X + dx, Y + 15, "S")
b.add(CHEM, -32, -99, "S", recipe="ice-melting"); b.ins(-32, -97, "S")
b.pipe((-31, -101), (-31, -109))
b.pole((-30, -113), (-27, -107), (-27, -102))
b.write()
