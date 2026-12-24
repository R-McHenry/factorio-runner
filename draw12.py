"""draw12.py: laser turrets behind the guns, at every place that has been attacked or will be."""
from draw11 import *
def guns_at(l, spots, kind="laser-turret", step=3):
    out = []
    for x, y, n in spots:
        k = 0; r = 0
        while k < n and r < 12:
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    if max(abs(a), abs(b)) != r or k >= n or a % 1: continue
                    X, Y = x + a * step, y + b * step
                    if any(c in W.occ or c in HARD or c in W.soft for c in foot(kind, X, Y)): continue
                    l.put(kind, X, Y); out.append((X, Y)); k += 1
            r += 1
    return out
z1 = W.layer("lasers1"); guns_at(z1, [(312, -72, 8), (310, -54, 6), (286, -72, 6), (262, -70, 5), (240, -67, 4), (213, -66, 4), (189, -57, 4), (312, -36, 5)]); z1.cover(MP); z1.write()
z2 = W.layer("lasers2"); guns_at(z2, [(-20, -36, 3), (10, -42, 3), (46, -40, 4), (80, -30, 3), (111, -29, 3), (150, -28, 3), (320, -20, 3), (272, 62, 3), (272, 110, 3), (-411, 232, 4), (-411, 210, 4), (-385, 232, 4), (-396, 188, 3)]); z2.cover(MP); z2.write()
open(H + "/plans/mil.inc", "w").write("".join(f"  carry military-science-pack 8 in @{LX + 3 * k},{y} --name lab\n" for k in range(NL) for y in (70, 76)))
