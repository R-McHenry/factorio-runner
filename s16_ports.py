"""Stage 16: roboports between the smelter stubs, so robots mend and arm the smelters on their own, and taps that hand ore and plates to the robots there."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s15_west_runs import *
def smelter_ports():
    p = Plan("smelter ports")
    for x in (118, 158, 206): p.add("roboport", x, 68)
    poles(p, [(122, 72), (117, 78), (157, 72), (151, 76), (145, 80), (137+5, 86), (205, 72), (202, 78)]); return p
def taps():
    p = Plan("taps")
    p.ins(110, 86, E, "fast-inserter", **{**fl("iron-ore"), **K("iron-ore", 600)}); p.chest(111, 86, "passive-provider-chest")
    for y in (82, 85, 86): p.ins(131, y, W, "fast-inserter", **{**fl("iron-plate"), **K("iron-plate", 9000)}); p.chest(130, y, "passive-provider-chest")
    for y in (85, 86): p.ins(195, y, W, "fast-inserter", **{**fl("copper-plate"), **K("copper-plate", 6000)}); p.chest(194, y, "passive-provider-chest")
    return p
def concrete():
    p = Plan("concrete")
    for x in (135, 136, 137, 138, 139, 140, 141, 142): p.add("pipe", x, -9)
    for x in (137, 141): p.asm(x, -8, "concrete", "assembling-machine-2"); p.ins(x+1, -5, S); p.chest(x+1, -4, "passive-provider-chest")
    poles(p, [(140, -5), (136, -4)]); return p
def feed_concrete():
    return [bring(x, -7, {"stone-brick": (0, 100), "iron-ore": (1, 20)}) for x in (138, 142)]
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
