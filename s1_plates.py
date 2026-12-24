"""Stage 1: electric mines on the near fields; 24 furnaces of iron, 12 of copper, their coal on the ore belt's other lane."""
from s0_opening import *
from parts import *
def coal():
    S = Sheet2(); S.belt((42, 57), (33, 57), (33, 47), (3, 47)); S.tile("splitter", 2, 47, 12)
    for x in (37, 40): S.tile("electric-mining-drill", x, 54, 8); S.tile("electric-mining-drill", x, 58, 0)
    p = S.chain(MP, [(31, 53), (36, 56), (43, 56)]); link(S, 27, 50, p[0])
    S.belt((1, 47), (1, 45)); S.tile("transport-belt", 1, 44, 12)
    S.belt((1, 48), (1, 52)); S._one("transport-belt", 1, 52, 12); S.tile("underground-belt", 0, 52, 12, type="input"); S.tile("underground-belt", -2, 52, 12, type="output")
    S.belt((-3, 52), (-7, 52)); S._one("transport-belt", -7, 52, 0); S.tile("transport-belt", -7, 51, 0)
    return S
def iron_mine():
    S = Sheet2(); ps = mine(S, -33, 82, 4); link(S, -6, 73, ps[-1]) if False else None
    S.belt((-33, 82), (-1, 82), (-1, 45)); S._one("transport-belt", -1, 44, 4)
    p = S.chain(MP, [(-5, 78)]); S.wire(p[0], ps[-1]); link(S, -6, 73, p[0]); return S
def iron_smelter(half):
    S = Sheet2()
    if half == "frame":
        S.belt((0, 44), (0, 43)); S.tile("splitter", -1, 42, 0); S.belt((0, 41), (0, 36), (-32, 36)); S.belt((-1, 41), (-6, 41), (-6, 46), (-32, 46))
        S._one("transport-belt", -1, 41, 12); S.belt((-9, 41), (-34, 41), (-34, 31), (-19, 31), (-19, 10))
        for y in (12, 18): S.tile("fast-inserter", -18, y, 12); S.tile("fast-inserter", -18, y + 2, 12); S.tile("passive-provider-chest", -17, y); S.tile("storage-chest", -17, y + 2)
        return S
    a = half_row(S, -8, 36, 12, False) if half == "a" else half_row(S, -8, 46, 12, True)
    link(S, -4, 40, a[0]) if half == "a" else link(S, -4, 49, a[0]); return S
def copper():
    S = Sheet2()
    for i in range(4): S.tile("electric-mining-drill", -52 + 3 * i + (i // 2), 33, 8); S.tile("electric-mining-drill", -52 + 3 * i + (i // 2), 37, 0)
    p = S.chain(MP, [(-46, 35), (-39, 35)]); link(S, -44, 31, p[0])
    S.belt((-52, 36), (-36, 36), (-36, 48), (-7, 48)); S._one("transport-belt", -7, 48, 8); S.tile("transport-belt", -7, 49, 8)
    S.belt((-7, 50), (-36, 50)); a = half_row(S, -12, 50, 12, False); link(S, -4, 49, a[0])
    S.belt((-36, 55), (-12, 55)); S.tile("fast-inserter", -12, 56, 0); S.tile("storage-chest", -12, 57); 
    q = S.tile(MP, -13, 56); link(S, -6, 56, q); return S
if __name__ == "__main__":
    for f in (coal, iron_mine, lambda: iron_smelter("frame"), lambda: iron_smelter("a"), lambda: iron_smelter("b"), copper):
        S = f(); print(clashes(S)[:5], S.bill())
    A = Sheet2(); [A.merge(f()) for f in (coal, iron_mine, lambda: iron_smelter("frame"), lambda: iron_smelter("a"), lambda: iron_smelter("b"), copper)]
    O = Sheet2(); [pit(O, *p) for p in PITS]; [coalpit(O, *p) for p in COAL]
    O.put("roboport", -40, 10); O.put("roboport", -8, 56); O.put("roboport", 30, 50)
    taken = {t for k in O.e for t in tiles(*k)}
    print("all", clashes(A, taken)); print(A.bill())
