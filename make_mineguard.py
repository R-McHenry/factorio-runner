"""Seventeen more guns at the iron mine, a third row toward the nests south of it (nearest 60 tiles) and the gaps in the second; and nine at the copper mine."""
from lib import *
I = [(x, -1) for x in (401, 404, 419, 422, 425, 437, 443, 458, 461)] + [(407, -4), (455, -4), (458, -4), (461, -4), (468, -18), (468, -15)]
C = [(x, -1) for x in (-444, -441, -438, -424, -421, -418, -404, -401, -398)]
for n, P in (("guard_iron", I), ("guard_copper", C)):
    L = Lay(n)
    for x, y in P: L.put("gun-turret", x - 1, y - 1)
    L.save()
