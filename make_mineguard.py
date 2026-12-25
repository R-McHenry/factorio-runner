"""Seventeen more guns at the iron mine, a third row toward the nests south of it (nearest 60 tiles) and the gaps in the second; and nine at the copper mine."""
from lib import *
I = [(x, -1) for x in (401, 404, 419, 422, 425, 437, 443, 458, 461)] + [(407, -4), (455, -4), (458, -4), (461, -4), (468, -18), (468, -15)]
C = [(x, -1) for x in (-444, -441, -438, -424, -421, -418, -404, -401, -398)]
for n, P in (("guard_iron", I), ("guard_copper", C)):
    L = Lay(n)
    for x, y in P: L.put("gun-turret", x - 1, y - 1)
    L.save()
# magazines made on the spot: a drill into an electric furnace into a maker (home's builders flew two at a time, 400 tiles, and did nothing else)
L = Lay("mine_rounds")
L.put("electric-mining-drill", 403, -11, "E"); L.put("electric-furnace", 406, -11); L.ins(409, -10, "W", kind="fast-inserter")
L.put("assembling-machine-2", 410, -11, recipe="firearm-magazine"); L.ins(413, -10, "W"); L.put("passive-provider-chest", 414, -10, bar=4)
L.save(pole="medium-electric-pole", stand=[("medium-electric-pole", 410, -17)], off={(x, y) for x in range(395, 473) for y in range(-34, -12)} | {(x, y) for x in range(395, 473) for y in range(-8, 1)})
# the southeast, between the benches, the fuel works and the nests at 100,100: nothing stood there, and a raid at 16h50 took the benches' chests with the ship's parts in them
L = Lay("guard_se")
for x, y in ((28, 44), (31, 44), (28, 47), (31, 47), (28, 54), (31, 54), (31, 57), (50, 62), (53, 62), (50, 75), (53, 75), (36, 85), (39, 85), (36, 88), (39, 88)): L.put("gun-turret", x, y)
L.save()
# the coal mine, overrun at 20h30: ten more round it
L = Lay("guard_coal")
for x, y in ((30, -434), (33, -434), (30, -416), (33, -416), (30, -398), (33, -398), (47, -417), (50, -417), (38, -447), (42, -447)): L.put("gun-turret", x, y)
L.save()
