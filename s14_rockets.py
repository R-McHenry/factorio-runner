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
    poles(p, [(73, -19), (73, -13), (73, -7), (73, -1), (73, 4)]+[(77+4*i, 8) for i in range(0, n, 2)]+[(73, 10), (77, 4), (85, 4), (93, 4), (65, -19), (65, -14)]); return p
def pod_chests():
    p = Plan("pod chests"); p.chest(69, 9, "passive-provider-chest"); p.chest(63, 15, "passive-provider-chest"); return p
def explosives():
    """one plant beside the sulfur belt; the coal belt is led on to it under the plastic belt, water comes over the top"""
    p = Plan("explosives")
    p.belt([(118, -1), (123, -1)]); p.ug(124, -1, 129, -1); p.belt([(130, -1), (134, -1)])
    p.add("chemical-plant", 131, 1, 8, recipe="explosives")
    p.ins(131, 0, S, "fast-inserter"); p.ins(132, 0, S, LH); p.ins(130, 2, W); p.chest(129, 2, "passive-provider-chest")
    for x, y in ((126, -8), (126, -9), (134, -9), (134, 2), (134, 3), (134, 4), (133, 4)): p.add("pipe", x, y)
    p.add("pipe-to-ground", 127, -9, 12); p.add("pipe-to-ground", 133, -9, 4); p.add("pipe-to-ground", 134, -8, 0); p.add("pipe-to-ground", 134, 1, 8)
    poles(p, [(130, 0), (130, 4)]); return p
def explosives2():
    p = Plan("explosives 2"); p.belt([(135, -1), (139, -1)]); p.add("chemical-plant", 136, 1, 8, recipe="explosives")
    p.ins(136, 0, S, "fast-inserter"); p.ins(137, 0, S, LH); p.ins(139, 2, E); p.chest(140, 2, "passive-provider-chest")
    p.add("pipe", 135, 4); p.add("pipe", 136, 4); poles(p, [(139, 0)]); return p
def lab_port():
    p = Plan("lab port"); p.add("roboport", 152, -12); poles(p, [(157, -10), (157, -2)]); return p
def tend(m, step=2, each=6):
    """time moves on while the labs get their military packs and the guns their rounds"""
    for i in range(int(m/step)):
        if (stock().get("military-science-pack") or 0) > 0: feed_labs("military-science-pack", each)
        mins(step)
def show(*names):
    s = stock(); print(f"  [{tick()/3600:.0f}m]", {k.replace("_", "-"): s.get(k.replace("_", "-"), 0) for k in names}, queue()[:3], queue()[-1])
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
