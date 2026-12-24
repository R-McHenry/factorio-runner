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
def concrete_chest():
    """the requester of the idle locomotive pod (48,12) goes to the concrete maker: robots do not fill an assembler by request"""
    p = Plan("concrete chest"); p.chest(139, -4, "requester-chest", req={"stone-brick": 200, "iron-ore": 40}); p.ins(139, -5, N, "fast-inserter"); return p
def silo_site():
    """west works: PU and LDS on the two lanes of one belt, rocket fuel on its own, into a silo south of the output chests"""
    p = Plan("silo")
    p.ins(-114, 159, N, "fast-inserter"); p.belt([(-114, 158), (-113, 158), (-113, 166)]); p.ins(-111, 158, W, "fast-inserter"); p.add("transport-belt", -112, 158, W)
    p.ins(-111, 162, W, "fast-inserter"); p.belt([(-112, 162), (-112, 166)])
    p.ins(-113, 167, S, "fast-inserter"); p.ins(-112, 167, S, "fast-inserter"); p.add("rocket-silo", -116, 168, 0, recipe="rocket-part")
    poles(p, [(-111, 160), (-111, 166), (-115, 157)]); return p
def west_port():
    p = Plan("west port"); p.add("roboport", -100, 166); poles(p, [(-104, 166), (-107, 166)]); return p
def loot(ys=(158, 164)):
    """the spider's robots take up the west works' output chests with what is in them, and set them again; at home the trunk is cleared into the store"""
    go((-104, 172))
    for y in ys: decon(-110, y, -109, y+1)
    run(900); wait_robots(); T = trunk(); p = Plan("chests")
    for y in ys: p.chest(-110, y, "passive-provider-chest")
    p.place(poles=False, show=False); run(600); wait_robots(); print("  looted", {k: v for k, v in T.items() if v > 30}, "left", wants((-112, 150, -106, 170))); go((36, 26)); return T
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
