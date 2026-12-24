"""Gun turrets round the far places, in pairs, on the side the nests are first."""
from lib import *
def ring(name, spots, off):
    L = Lay(name)
    for x, y in spots:
        for k in (0, 3):
            if not any((x + k + i, y + j) in off for i in (0, 1) for j in (0, 1)): L.put("gun-turret", x + k, y)
    L.save(); return L
import os
mine = lambda *n: cells_of(*[m for m in n if os.path.exists(f"out/{m}.fkp")])
I = mine("line_iron", "mine_iron2", "line_iron2"); C = mine("line_copper", "mine_copper2", "line_copper2")
ring("guard_iron", [(400, -8), (418, -8), (436, -8), (454, -8), (464, -22), (430, -33), (396, -33)], I)
ring("guard_copper", [(-405, -8), (-425, -8), (-445, -8), (-452, -22), (-425, -33)], C)
N = mine("line_north", "mine_coal2")
ring("guard_north", [(28, -442), (46, -430), (46, -405), (28, -385), (116, -350), (132, -334)], N)
ring("guard_wells", [(40, 414), (60, 414), (40, 444), (60, 444)], mine("wells"))
# the second round: each pair on the nests' side grown to a block of six; and home's own ring, in blocks of four
def block(name, spots, offs, off):
    L = Lay(name)
    for x, y in spots:
        for a, b in offs:
            if not any((x + a + i, y + b + j) in off for i in (0, 1) for j in (0, 1)): L.put("gun-turret", x + a, y + b)
            else: print(name, "no room", x + a, y + b)
    L.save(); return L
six = [(6, 0), (0, 3), (3, 3), (6, 3)]
block("guard2_iron", [(400, -8), (418, -8), (436, -8), (454, -8)], six, I)
block("guard2_copper", [(-405, -8), (-425, -8), (-445, -8)], six, C)
block("guard3_iron", [(464, -22)], [(0, 3), (3, 3), (0, 6), (3, 6)], I); block("guard3_copper", [(-452, -22)], [(0, 3), (3, 3), (0, 6), (3, 6)], C)
import glob
H = set().union(*[cells_of(os.path.basename(p)[:-4]) for p in glob.glob("out/*.fkp") if "guard" not in p and "station" not in p])
HOME = [(-135, -16), (-128, 24), (-118, 66), (-112, -106), (-60, -112), (-6, -64), (44, -40), (66, -18), (112, 30), (62, 92), (-60, 124), (-20, 132)]
G = block("guard_home", HOME, [(0, 0), (3, 0), (0, 3), (3, 3)], H)
# the magazine press: iron straight off the first lane, held at 400 in stock
from make_boot import limit
P = Lay("press"); P.put("assembling-machine-2", -41, -14, recipe="firearm-magazine"); P.ins(-42, -13, "W", kind="fast-inserter"); P.ins(-38, -13, "W", **limit("firearm-magazine", 400)); P.put("passive-provider-chest", -37, -13)
q = P.put("medium-electric-pole", -42, -15); print("press clash", H & set(P.at)); P.save(pole="medium-electric-pole", stand=[p for n in ("port3", "smelt_i0", "bus1", "joins", "mall_w") for p in poles_of(n) if abs(p[1] + 38) < 3 and abs(p[2] + 14) < 3], off=H)
