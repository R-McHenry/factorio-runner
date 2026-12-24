"""Stage 14: bricks from the stone patch at home, a roboport at the labs, military packs, and rockets for the spider."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s13_turn import *
from care import *
def brickworks(n=6):
    """eight drills on the stone, a belt south, electric furnaces that put bricks into provider chests within home's logistic zone"""
    p = Plan("brickworks")
    for y in (-21, -18, -15, -12): p.add("electric-mining-drill", 66, y, E); p.add("electric-mining-drill", 70, y, W)
    p.belt([(69, -21), (69, 3), (74+4*n-3, 3)])
    for i in range(n):
        x = 74+4*i
        p.ins(x+1, 4, S); p.add("electric-furnace", x, 5); p.ins(x+1, 8, S); p.chest(x+1, 9, "passive-provider-chest")
    poles(p, [(73, -19), (73, -13), (73, -7), (73, -1), (73, 4)]+[(77+4*i, 8) for i in range(0, n, 2)]+[(73, 10)]); return p
def lab_port():
    p = Plan("lab port"); p.add("roboport", 152, -12); poles(p, [(157, -10), (157, -2)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
