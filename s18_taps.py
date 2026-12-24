"""Stage 18: two roboports at the blue works, and hands that give its idle circuits, gears and advanced circuits to the robots; gear makers on the iron platform."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s17_power import *
def blue_ports():
    p = Plan("blue ports"); p.add("roboport", 191, -25); p.add("roboport", 238, -21); poles(p, [(195, -21), (237, -16)]); return p
def blue_taps(n=600):
    p = Plan("blue taps"); p.ins(236, -21, E, "fast-inserter", **{**fl("iron-gear-wheel"), **K("iron-gear-wheel", n)}); p.chest(237, -21, "passive-provider-chest")
    p.ins(230, -11, S, "fast-inserter", **{**fl("electronic-circuit"), **K("electronic-circuit", n)}); p.chest(230, -10, "passive-provider-chest"); poles(p, [(237, -20), (231, -11)]); return p
def gears(n=800):
    p = Plan("gears")
    for y in (88, 92):
        p.asm(128, y, "iron-gear-wheel", "assembling-machine-2"); p.ins(131, y+1, W, "fast-inserter", **fl("iron-plate")); p.ins(127, y+1, W, "fast-inserter", **K("iron-gear-wheel", n)); p.chest(126, y+1, "passive-provider-chest")
    poles(p, [(131, 91), (127, 91)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
