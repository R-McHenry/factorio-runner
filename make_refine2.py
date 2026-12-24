"""Two more refineries on the same mains: each main's underground pair is opened where the new one's port stands."""
from make_oil import *
L = Lay("refine2")
for x, cg, cp, w0 in ((-9, (-7, "E"), -6, -9), (1, (3, "E"), 4, 1)):
    L.put("oil-refinery", x, 75, recipe="advanced-oil-processing")
    L.put("pipe-to-ground", cg[0], 81, cg[1]); L.pipe((cp, 80), (cp, 81))                      # crude
    L.pipe_ug((x + 1, 80), (x + 1, 82)); L.put("pipe-to-ground", w0, 83, "E"); L.pipe((w0 + 1, 83), (w0 + 1, 83)); L.put("pipe-to-ground", w0 + 2, 83, "W")          # water
    L.pipe_ug((x, 74), (x, 69)); L.pipe_ug((x + 2, 74), (x + 2, 71)); L.pipe((x + 4, 74), (x + 4, 74))
L.pipe((5, 81), (5, 81)); L.pipe((-6, 68), (1, 68))
from make_launch import touch
P = {tuple(map(int, l.split()[0].split(","))) for l in open("/tmp/pipes.txt")}
print("on pipes", [c for c in L.at if c in P]); print("touch", touch(L))
off = {(x - 46, y + 26) for y, r in enumerate(open("/tmp/occ2.txt").read().split("\n")) for x, c in enumerate(r) if c != "."}
print("taken", sorted(off & set(L.at)))
L.save(pole=MED, stand=[p for p in poles_of("wells") if p[2] == 79 and p[1] == 8] , off=off)
