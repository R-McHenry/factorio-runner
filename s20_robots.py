"""Stage 20: robots of our own: sulfur off the sulfur belt, acid and batteries at home, frames and robots in the pods."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s19_fuel_crude import *
def sulfur_tap():
    p = Plan("sulfur tap"); p.ins(144, -1, S, "fast-inserter", **{**fl("sulfur"), **K("sulfur", 400)}); p.chest(144, 0, "passive-provider-chest"); poles(p, [(143, -1)]); return p
def sulfur_tap2():
    p = Plan("sulfur tap 2"); p.ins(235, 3, E, "fast-inserter", **{**fl("sulfur"), **K("sulfur", 400)}); p.chest(236, 3, "passive-provider-chest"); poles(p, [(236, 4)]); return p
def battery_pod():
    p = Plan("battery pod")
    p.chest(40, -14, "requester-chest", req={"iron-plate": 60, "copper-plate": 60, "sulfur": 60})
    p.ins(39, -14, W, "fast-inserter"); p.add("chemical-plant", 36, -15, 0, recipe="sulfuric-acid")
    p.ins(41, -14, E, "fast-inserter"); p.add("chemical-plant", 42, -15, 8, recipe="battery"); p.ins(45, -14, E, **K("battery", 400)); p.chest(46, -14, "passive-provider-chest")
    for x in range(38, 43): p.add("pipe", x, -12)
    p.add("pipe-to-ground", 36, -7, 4); p.add("pipe", 37, -7)
    for x in (37, 36, 35, 34): p.add("pipe", x, -8)
    p.add("pipe-to-ground", 34, -9, 8); p.add("pipe-to-ground", 34, -15, 0)
    for x in (34, 35, 36): p.add("pipe", x, -16)
    poles(p, [(40, -16), (45, -12), (39, -11), (45, -8)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
