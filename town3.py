"""Town, phase 3: what hangs on net3. North: the big coal field and its stop. South: chemistry by the lake (chem east), the oil field."""
from town2 import *
import net3
OLD = [("big-electric-pole", 450, 47, 0), ("rail-signal", 460.5, 43.5, 4)]          # what stood where the new tee goes
def town2_now():
    """Town 2 once the northern tee is in: the pole and the signal in its way are gone from the drawing too."""
    S = whole2()[0]
    for k in OLD: S.e.pop(k, None); S.wires = [w for w in S.wires if k not in (w[0], w[2])]
    return S
def coal_north():
    """Sixteen drills on the 4.5 million coal field, a belt 270 tiles down to Load coal, big poles beside it."""
    S = Sheet2(); s, N3 = net3.north(); S.merge(s); station(S, N3["coal"][0], "coal", "load", belt_dir=0)
    mine(S, 378, -147, 4); S.belt((378, -147), (425, -147), (425, -33), (437, -33), (437, 31), (439, 31)); S._one("transport-belt", 439, 31, 4)
    for x, y in ((440, 444), (445, 448)): S.tile("underground-belt", x, 31, 4, type="input"); S.tile("underground-belt", y, 31, 4, type="output")
    S.belt((449, 31), (455, 31), (455, 12)); S._one("transport-belt", 455, 12, 0)
    big(S, [(424, 47), (450, 53), (462, 53), (475, 31)]); big(S, [(424, 47), (440, 28), (440, 0), (440, -28), (423, -52), (423, -80), (423, -108), (423, -136), (408, -143)]); S.put(BIG, 462, 10); tie(S, (440, 0), (462, 10))
    tie(S, (408, -143), (405.5, -147.5)); tie(S, (462, 10), (453.5, 8.5))
    return S, N3
if __name__ == "__main__":
    S, N3 = coal_north(); print("clash", clashes(S)); T = town2_now(); taken = {c for k in T.e for c in tiles(*k) if k not in S.e}
    print("with phase 2", clashes(S, taken)[:10]); print(S.bill()); 
    print([k for k in S.e if k[0] == MP][:12], [k for k in S.e if k[0] == "transport-belt" and k[1] > 454][:3])
