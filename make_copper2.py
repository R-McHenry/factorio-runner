"""A second pair of drill rows on the copper (belt y 24, drills y 22 and y 26), joining the first copper belt from the north at x -36."""
import fac; from parts import *
cu = GROUND.resources["copper-ore"]
c = Lay("cu2"); 
for y, xs, f in ((26, (-57, -54, -51, -48, -45), "N"), (22, (-53, -50, -47), "S")):
    for x in xs:
        k = sum(1 for a in range(-2, 3) for b in range(-2, 3) if (x + a, y + b) in cu); print(x, y, k)
        c.add("electric-mining-drill", x, y, f)
c.belt((-58, 24), (-36, 24), (-36, 30), last="S")
for x in (-55, -45, -40): c.pole(x, 23)
c.cover(near=["ports1", "cu1", "cu1_d0", "cu1_d1"]); c.link(near=["ports1", "cu1", "cu1_d0", "cu1_d1"]); c.save()
