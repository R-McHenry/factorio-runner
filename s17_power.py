"""Stage 17: the reactor's second half. Two more exchangers and four more turbines on its north side; the spent-cell hand moves west."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s16_ports import *
def spent2():
    p = Plan("spent cells 2"); p.ins(-15, -16, W, **fl("depleted-uranium-fuel-cell")); p.chest(-16, -16, "iron-chest"); return p
def second_half():
    p = Plan("second half")
    for x, y in ((-10, -17), (-10, -18), (-11, -18), (-12, -18), (-13, -18), (-14, -18), (-15, -18)): p.add("heat-pipe", x, y)
    for x in (-12, -16):
        p.add("heat-exchanger", x, -20, 0); p.add("steam-turbine", x, -25, 0); p.add("steam-turbine", x, -30, 0)
    p.add("pipe", -13, -19); p.add("pipe", -9, -19); poles(p, [(-13, -24), (-13, -30)]); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
