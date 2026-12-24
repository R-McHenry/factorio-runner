"""draw8.py: copper from the far west (-428..-384, 194..238, 8.6M), a belt of ore to the home arrays."""
from draw7 import *
GW = read_terrain(H + "/ground_w.txt"); HARD |= set(GW.blocking()) | set(GW.cliffs)
for k, v in GW.resources.items(): ORE[k].update(v) if k in ORE else ORE.__setitem__(k, dict(v))
WP = [(-66, 52), (-66, 96), (-116, 96), (-166, 96), (-216, 96), (-266, 96), (-316, 96), (-366, 96), (-380, 142), (-380, 186)]
for k, c in enumerate(WP):
    q = W.layer(f"wport{k}"); q.put("roboport", *c); q.cover(MP); q.write()
cw = W.layer("copperw"); ends = []
for x in (-406, -399, -392):
    n, b, a, g, u = mine(cw, "copper-ore", "v", x, 194, 226, "N", least=2500); mine_poles(cw, "v", x, g, u); print("copper W col", x, n, a, b); ends.append((x, a))
Y = min(e[1] for e in ends) - 2
cw.path([(ends[0][0], 224), (ends[0][0], Y), (-376, Y), (-376, 101), (-62, 101), (-62, 35)])
for x, a in ends[1:]: cw.path([(x, 224), (x, Y + 1)], last="N")
cw.put("splitter", -62, 34, "N")
cw.path([(-62, 33), (-62, 32), (-59, 32)]); cw.path([(-63, 33), (-63, 25), (-57, 25)])
cw.cover(MP); cw.write()
gw = W.layer("guardw"); GW_ = []
for x, y in ((-412, 236), (-396, 240), (-416, 214), (-416, 200), (-380, 232)):
    for dx in (0, 4):
        X, Yy = x + dx, y
        while any(c in W.occ or c in HARD for c in foot("gun-turret", X, Yy)): Yy += 1
        gw.put("gun-turret", X, Yy); GW_.append((X, Yy))
gw.write()
open(H + "/plans/guardw.inc", "w").write("".join(f"  carry firearm-magazine 20 in @{x},{y} --name gun-turret\n" for x, y in GW_))
