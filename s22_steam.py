"""Stage 22: the uranium cells ran out. A steam plant between the far coal field and the lake north of it: 16 boilers, 32 engines (28.8 MW), fed by its own 16 drills over one belt."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s21_far_coal import *
BX, Y0, ROWS = 402, -202, 8     # belt column, top row of boilers, rows a side
def steam_mine():
    p = Plan("steam mine"); xs = [378+3*i for i in range(8)]
    for x in xs:
        p.add(DR, x, -149, S)
        if x > 378: p.add(DR, x, -145, N)
    p.belt([(378, -146), (BX, -146), (BX, Y0)])
    poles(p, [(374, -150), (380, -142), (387, -142), (394, -142), (401, -142), (403, -150)]); return p
def steam_plant(shore=-222, X=400):
    p = Plan("steam plant")
    for r in range(ROWS):
        y = Y0+3*r
        p.ins(BX+1, y+1, E); p.add("boiler", BX+2, y, E); p.add("steam-engine", BX+4, y, E); p.add("steam-engine", BX+9, y, E)
        p.ins(BX-1, y+1, W); p.add("boiler", BX-3, y, W); p.add("steam-engine", BX-8, y, W); p.add("steam-engine", BX-13, y, W)
        if r % 2 == 0: poles(p, [(BX+1, y+2), (BX-1, y+2), (BX+14, y+2), (BX-14, y+2)])
    poles(p, [(BX+7, Y0-1), (BX+14, Y0-1), (BX-7, Y0-1), (BX-14, Y0-1), (BX+14, Y0+3*ROWS), (396, -173), (400, -178)])
    for x in range(BX-2, BX+3): p.add("pipe", x, Y0-1)
    y = Y0-2
    while y-10 > shore: p.add("pipe-to-ground", X, y, 8); p.add("pipe-to-ground", X, y-9, 0); y -= 10
    while y > shore: p.add("pipe", X, y); y -= 1
    p.add("offshore-pump", X, shore, N)
    return p
def second_line():
    """big poles from the plant's south end past the mine: the first line ran through the mine's own small poles and a raid there cut the whole base off"""
    p = Plan("second line"); big(p, [(386, -178), (360, -172), (338, -166)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
