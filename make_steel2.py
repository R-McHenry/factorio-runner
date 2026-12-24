"""Steel for the floors and the ships: a second smelter of 24 furnaces south of the blue block, off the tail of the second iron lane and a branch of the coal;
its plates leave by hands into chests that offer them to the robots."""
from base import *
from make_boot import limit
C, M = 72, -96
def steel2():
    L, f, belt = smelter("steel2", C, mirror=M)
    ox, oy = f(XO - 1), C + 2; cx, cy = f(XH + 5), C - 2
    L.belt((-46, 50), (-46, 57)); L.ug((-46, 58), (-46, 60)); L.belt((-46, 61), (-46, 63), (ox - 1, 63), (ox - 1, oy), last="E")
    L.put("splitter", -62, 55, "S"); L.belt((-62, 56), (-62, 61), (cx - 1, 61), (cx - 1, cy), last="E")
    o = f(-36); L.belt((o - 1, C), (o + 4, C))
    for i in range(4): L.ins(o + 1 + i, C - 1, "S", kind="fast-inserter", **limit("steel-plate", 4000)); L.put("passive-provider-chest", o + 1 + i, C - 2)
    return L
if __name__ == "__main__":
    L = steel2(); off = cells_of("blue", "bus1", "bus2", "bus3", "works", "chem_all", "port7", "whiteway", "pad", "guard_home")
    print("clash", sorted(off & set(L.at)))
    L.save(pole="medium-electric-pole", stand=[p for p in poles_of("blue") if p[2] > 47 and p[1] > -90], off=off); dark(L)
    show(L, -112, 48, -44, 80)
