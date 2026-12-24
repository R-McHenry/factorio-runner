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
