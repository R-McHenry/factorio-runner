"""Turrets for the two mines outside the wall: round the north copper drills, two stands down its belt, and the west end of the rust field,
where the first stands (x=-171) lay outside every port's reach and were never built. Writes out/guard2.fkp."""
from make_white import *
from fk.api import read_terrain
off = set(read_terrain(HERE + "/ground.txt").blocking()) | set(read_terrain(HERE + "/ground_north.txt").blocking()) | set(read_terrain(HERE + "/ground_oil.txt").blocking()) | set(read_terrain(HERE + "/ground_east.txt").blocking())
for f in ("full1", "guard", "guard_far"):
    for l in open(f"{OUT}/{f}.fkp"):
        w = l.split()
        if w[0] == "e" and not w[3].startswith("-171,") and not w[3].startswith("-169,"):
            for c in cells_of(w[2], *map(int, w[3].split(","))): off.add(c)
G = Lay()
for x, y in ((-106, -43), (-86, -43), (-80, -39), (-100, -42), (-92, -46), (-104, -47), (-86, -47), (-110, -47), (-98, -47), (-80, -46), (-111, -41), (-108, -52), (-100, -53), (-92, -52), (-84, -53), (12, -218), (24, -220), (37, -217), (40, -209), (30, -203), (18, -203), (0, -208), (-2, -190), (12, -165), (168, 228), (192, 228), (180, 250), (262, -56), (272, -66), (270, -40), (290, -74), (290, -36), (312, -62), (312, -46), (225, -52), (-2, -140), (14, -140), (14, -95), (-160, 68), (-160, 80), (-158, 91)):
    ok = lambda a, b: all((i, j) not in off and (i, j) not in G.at for i in range(a - 1, a + 4) for j in range(b - 1, b + 4))
    c = min(((a, b) for a in range(x - 8, x + 9) for b in range(y - 8, y + 9) if ok(a, b)), key=lambda c: math.dist(c, (x, y)))
    for a, b in ((0, 0), (2, 0), (0, 2), (2, 2)): G.put("gun-turret", *corner("gun-turret", c[0] + a, c[1] + b), tag="guard2")
    print(c, end=" ")
G.write("guard2")
