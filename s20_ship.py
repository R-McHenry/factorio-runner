"""Stage 20: with coal by train, solid fuel and sixty builders the house carries itself; now the rocket, the platform and space science.
s20_ship.py SAVE|live STAGE; stages: starter, ship0, ship1, ship2"""
from s19_power import *
def begin20(name):
    r, sp, w, g = begin17(name); COAL.append(over); g.sheets["town 1"] = town1_now
    if name == "live": g.sheets["depots"] = depot_yard
    fleet(r, g, 8); quads(w); w.only = True; return r, sp, w, g
if __name__ == "__main__":
    r, sp, w, g = begin20(sys.argv[1]); a = sys.argv[2]
    if a == "starter": starter(r, sp, w, g); a = "ship0"
    if a.startswith("ship"): ship(r, sp, w, g, int(a[4:]))
