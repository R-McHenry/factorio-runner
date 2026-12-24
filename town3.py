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
def upairs(S, y, pairs, d=12):
    """Pipe-to-ground pairs along row y, each (from x, to x), running west."""
    for a, b in pairs: S.tile("pipe-to-ground", a, y, 4); S.tile("pipe-to-ground", b, y, 12)
def south(field=True):
    """The district line with its stops; chemeast.fk and oilfield.fk are pasted beside it. With field=False only what the refinery needs is left out."""
    from rocket import upipe
    S = Sheet2(); s, M = net3.south(x_end=320); S.merge(s)
    station(S, M["drop_coal"][0], "coal", "drop", keep=1); station(S, M["load_a"][0], "plastic-bar", "load", belt_dir=0); station(S, M["drop_crude"][0], "crude-oil", "drop", keep=1); station(S, M["load_crude"][0], "crude-oil", "load")
    S.belt((368, 84), (367, 84)); S.belt((367, 130), (370, 130), (370, 145))
    S.tile("pipe", 390, 207); upairs(S, 207, [(389, 381), (380, 372)]); upipe(S, (371, 207), (371, 174), (367, 174))                                  # crude
    S.tile("offshore-pump", 436, 165, 4); upipe(S, (435, 165), (397, 165), (397, 170), (390, 170)); upairs(S, 170, [(389, 381), (380, 372)]); [S.tile("pipe", x, 170) for x in range(367, 372)]   # water
    upipe(S, (205, 226), (205, 214), (304, 214), (304, 231), (303, 231))                                          # from the wells round the loop to the tank stop
    big(S, [(396, 47)] + [(381, y) for y in (68, 93, 119, 145, 167, 188, 214)] + [(358, 230), (350, 241)] + [(x, 241) for x in (322, 294, 266, 238, 210)] + [(196, 243)]); tie(S, (294, 241), (291.5, 232.5))
    tie(S, (381, 93), (372.5, 92.5)); tie(S, (381, 145), (372.5, 145.5)); tie(S, (381, 188), (389.5, 188.5)); return S, M
YARD_OUT = [("medium-electric-pole", 43.5, 56.5), ("medium-electric-pole", 36.5, 56.5), ("electric-mining-drill", 38.5, 55.5), ("electric-mining-drill", 41.5, 55.5), ("electric-mining-drill", 38.5, 59.5), ("electric-mining-drill", 41.5, 59.5)]   # four old coal drills
def yard(goods=("plastic-bar", "iron-plate")):
    """The home yard: a Drop for each good, its chests are provider chests. A roboport among them makes them part of the home network."""
    S = Sheet2(); s, N = net3.yard(len(goods)); S.merge(s)
    for nose, g in zip(N["drops"], goods): station(S, nose, g, "drop", keep=1, chest="passive-provider-chest", unload=False)
    S.chain(MP, [(31, 53), (39, 53), (45, 50)]); S.put("roboport", 24, 92); S.put("roboport", 24, 140); S.chain(MP, [(30, 92), (26, 92)]); S.chain(MP, [(30, 145), (26, 141)])
    big(S, [(46, 66), (39, 80), (39, 108), (39, 136), (39, 160)]); tie(S, (39, 80), (30.5, 85.5)) if 0 else None
    q = S.chain(MP, [(45, 50), (46, 57), (47, 63)]); tie(S, (47.5, 63.5), (46, 66)); big(S, [(39, 80), (39, 92)]); tie(S, (39, 92), (30.5, 92.5)); big(S, [(39, 136), (39, 152)]); tie(S, (39, 152), (30.5, 152.5)); return S, N
if __name__ == "__main__":
    S, M = south(); print({k: v for k, v in M.items()}); print("south clash", clashes(S)); T = town2_now(); taken = {c for k in T.e for c in tiles(*k) if k not in S.e}; print("with 2", clashes(S, taken)[:6])
    from fk.api import read_layout, Catalog
    cat = Catalog.load(); t2 = {tuple(q)[:2]: n + " " + e.name for n in ("chemeast", "oilfield") for e in read_layout(f"out/{n}.fkp").entities.values() for q in read_layout.__self__ or [] } if 0 else {}
    for n in ("chemeast", "oilfield"):
        L = read_layout(f"out/{n}.fkp")
        for e in L.entities.values():
            for q in L.cells(cat, e): t2[tuple(q)[:2]] = n + " " + e.name
    print("with works", [(k, t2[c]) for k in S.e for c in tiles(*k) if c in t2][:8]); print(S.bill()); print([k for k in S.e if k[0] == MP]); print([k for k in S.e if k[0] == "pipe" and k[1] > 295 and k[1] < 305][-3:])
if __name__ == "__main__":
    S, N3 = coal_north(); print("clash", clashes(S)); T = town2_now(); taken = {c for k in T.e for c in tiles(*k) if k not in S.e}
    print("with phase 2", clashes(S, taken)[:10]); print(S.bill()); 
    print([k for k in S.e if k[0] == MP][:12], [k for k in S.e if k[0] == "transport-belt" and k[1] > 454][:3])
    S, N = yard(); print("yard", N, clashes(S)); from works import town_now; T = town_now(); taken = {c for k in T.e for c in tiles(*k) if k not in S.e}; print("with 1", clashes(S, taken)[:8]); print(S.bill()); print([k for k in S.e if k[0] == MP])
