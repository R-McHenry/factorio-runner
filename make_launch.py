"""What a launch every four minutes takes: rocket fuel eightfold (four cells: one plant of solid fuel between two makers), five more structure makers and a floor
press on the two belts the first three stand on."""
from make_oil import *
from make_boot import limit
import sys
def live(L, x0=-46, y0=26, f="/tmp/occ2.txt"):
    """cells of the drawing that are taken in the game (f: lua/occupied.lua)"""
    R = open(f).read().split("\n"); return sorted(c for c in L.at if 0 <= c[1] - y0 < len(R) and 0 <= c[0] - x0 < len(R[c[1] - y0]) and R[c[1] - y0][c[0] - x0] != ".")
def fuel():
    """light oil to the makers alone, by the outer rows; petroleum to the plants between them, by the middle row: so neither ever stops the refineries"""
    L = Lay("fuel8"); L.pipe_ug((14, 70), (20, 70)); L.pipe((21, 68), (21, 78))
    for y in (68, 78):
        L.pipe((21, y), (24, y)); L.pipe_ug((25, y), (29, y)); L.pipe((30, y), (36, y)); L.pipe_ug((37, y), (41, y)); L.pipe((42, y), (43, y))
    L.pipe_ug((18, 73), (25, 73)); L.pipe((26, 73), (28, 73)); L.pipe_ug((29, 73), (37, 73)); L.pipe((38, 73), (40, 73))
    for x in (26, 28, 38, 40): L.pipe((x, 72), (x, 72)); L.pipe((x, 74), (x, 74))
    for x in (22, 34):
        for d, my, hy, oy in (("N", 69, 70, 72), ("S", 75, 76, 74)):
            L.put(AM2, x, my, d, recipe="rocket-fuel"); L.put(CP, x + 4, my, BACK[d], recipe="solid-fuel-from-petroleum-gas"); L.put(AM2, x + 8, my, d, recipe="rocket-fuel")
            L.ins(x + 3, hy, "E", kind=FI); L.ins(x + 7, hy, "W", kind=FI)
            for u in (x + 1, x + 9): L.ins(u, oy, "N" if d == "N" else "S", **limit("rocket-fuel", 500))
        for u in (x + 1, x + 9): L.put("passive-provider-chest", u, 73)
    return L
def structure():
    L = Lay("lds5"); L.belt((-21, 44), (-10, 44)); L.belt((-21, 45), (-10, 45))
    def low(u): L.ins(u, 46, "N"); L.ins(u + 1, 46, "N", kind=LI); L.ins(u + 2, 46, "N", kind=LI); L.put(AM2, u, 47, recipe="low-density-structure"); L.ins(u + 1, 50, "N", **limit("low-density-structure", 400)); L.put("passive-provider-chest", u + 1, 51)
    def up(u): L.ins(u, 43, "S"); L.ins(u + 1, 43, "S", kind=LI); L.ins(u + 2, 43, "S", kind=LI); L.put(AM2, u, 40, recipe="low-density-structure"); v = u if u == -16 else u + 1; L.ins(v, 39, "S", **limit("low-density-structure", 400)); L.put("passive-provider-chest", v, 38)
    low(-20); low(-12)
    x = -32                                     # floor: cable maker between two presses
    for u in (x, x + 8):
        L.put(AM2, u, 40, recipe="space-platform-foundation"); L.ins(u, 43, "S", kind=LI); L.ins(u + 2, 43, "S", kind=LI); L.ins(u + 1, 39, "S", **limit("space-platform-foundation", 1000)); L.put("passive-provider-chest", u + 1, 38)
    L.put(AM2, x + 4, 40, recipe="copper-cable"); L.ins(x + 4, 43, "S", kind=FI); L.ins(x + 6, 43, "S", kind=FI)
    L.ins(x + 3, 41, "E", kind=FI); L.ins(x + 7, 41, "W", kind=FI)
    for u in (-20, -16, -12): up(u)
    return L
def touch(L, meant=(), f="/tmp/pipes.txt"):
    """pipes of the drawing beside pipes that stand (f: lua/pipes.lua's lines): the game joins any two that face each other, whatever they carry"""
    S = {}
    for l in open(f):
        w = l.split()
        if len(w) > 2: S[tuple(map(int, w[0].split(",")))] = (w[1], int(w[2]))
    M = {0: (0, -1), 4: (1, 0), 8: (0, 1), 12: (-1, 0)}; out = []
    opens = lambda n, d: list(M.values()) if n == "pipe" else [M[d]]
    for e in L.e.values():
        if not e[0].startswith("pipe"): continue
        c = (e[1], e[2])
        for v in opens(e[0], {"N": 0, "E": 4, "S": 8, "W": 12}[e[3]]):
            q = (c[0] + v[0], c[1] + v[1]); s = S.get(q)
            if s and q not in L.at and (-v[0], -v[1]) in opens(*s) and q not in meant: out.append((c, q))
    return out
if __name__ == "__main__":
    F, S = fuel(), structure(); print("taken", live(F), live(S))
    R = open("/tmp/occ2.txt").read().split("\n"); off = {(x - 46, y + 26) for y, r in enumerate(R) for x, c in enumerate(r) if c != "."}
    st = [p for p in poles_of("wells") if p[2] == 79 and 8 < p[1] < 50]; print(st)
    print('touch', touch(F, meant=((13, 70), (17, 73))))
    F.save(pole=MED, stand=st, off=off); dark(F)
    S.save(pole=MED, stand=[p for p in poles_of("works", "silo", "bench", "port7") if -36 < p[1] < -4 and 36 < p[2] < 54], off=off); show(S)
