"""Town, phase 2: the smelter block again, 94 tiles on and for copper; the far copper mine; power out there."""
from town1 import *
import net2
DX = 94
def whole2():
    s, M = net2.draw(); S = Sheet2()
    assert all(M[a][0][:2] == (N[b][0][0] + DX, N[b][0][1]) for a, b in (("drop", "drop_ore"), ("back", "load_plate"))), M
    S.merge(block("copper-ore", "copper-plate", DX)); S.merge(s)
    station(S, M["load"][0], "copper-ore", "load", belt_dir=8)
    S.belt((201, 58), (201, 60), (292, 60), (292, 57), (298, 57))                  # coal, from a splitter to be put into the line at 200,57
    S.put(BIG, 231, 10)
    big(S, [(231, 10), (254, 23), (284, 23), (308, 23), (334, 22), (357, 36), (368, 47), (396, 47), (424, 47), (450, 47), (475, 31)] + [(475, y) for y in (3, -25, -53, -85, -113)] + [(496, -128), (497, -148), (521, -151)])
    tie(S, (284, 23), (285.5, 31.5)); tie(S, (284, 23), (286.5, 14.5)); tie(S, (475, -85), (483.5, -85.5))
    a = mine(S, 529, -147, 4); b = mine(S, 529, -140, 4); S.wire(a[0], b[0]); tie(S, (521, -151), (528.5, -147.5))
    S.belt((556, -147), (525, -147)); S.belt((556, -140), (526, -140), (526, -146), (525, -146)); S.splitter(524, -147, 12)
    S.belt((523, -147), (491, -147), (491, -85), (486, -85)); return S, M
if __name__ == "__main__":
    S, M = whole2(); print({k: v for k, v in M.items() if k != "tee"}); print("clash", clashes(S)); T = whole(); taken = {c for k in T.e for c in tiles(*k) if k not in S.e}
    print("with phase 1", clashes(S, taken)[:10]); print(S.bill())
