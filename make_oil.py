"""Oil: the wells at 60,430, 350 cells of pipe under the ground, three refineries and the chemistry south of the base."""
from base import *
from fluids import nets
AM2 = "assembling-machine-2"; CP = "chemical-plant"; FI = "fast-inserter"; LI = "long-handed-inserter"
X, Y = -34, 75                                # refineries' top row at y 75
class At:
    """draws on L with the corner moved to X, Y"""
    def __init__(self, L, X, Y): self.L, self.X, self.Y = L, X, Y
    def put(self, n, x, y, d="N", **k): return self.L.put(n, self.X + x, self.Y + y, d, **k)
    def belt(self, *p, **k): self.L.belt(*[(self.X + a, self.Y + b) for a, b in p], **k)
    def pipe(self, *p): self.L.pipe(*[(self.X + a, self.Y + b) for a, b in p])
    def ug(self, a, b): self.L.pipe_ug((self.X + a[0], self.Y + a[1]), (self.X + b[0], self.Y + b[1]))
    def bug(self, a, b): self.L.ug((self.X + a[0], self.Y + a[1]), (self.X + b[0], self.Y + b[1]))
    def ins(self, x, y, f, **k): return self.L.ins(self.X + x, self.Y + y, f, **k)
ROW = {"petro": -2, "light": -5, "heavy": -7, "water": -9}
def far(L, pts):
    """a pipeline mostly under the ground through the corner points: pairs ten apart, mouth to mouth"""
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        s = ((x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)); n = abs(x1 - x0) + abs(y1 - y0); L.pipe((x0, y0), (x0, y0)); at = 1
        while n - at >= 3:
            e = min(at + 10, n - 1); L.pipe_ug((x0 + s[0] * at, y0 + s[1] * at), (x0 + s[0] * e, y0 + s[1] * e)); at = e + 1
        while at <= n: L.pipe((x0 + s[0] * at, y0 + s[1] * at), (x0 + s[0] * at, y0 + s[1] * at)); at += 1
def site(adv=True):
    L = Lay("chem"); A = At(L, X, Y); REF = (0, 8, 16)
    for r in REF:
        A.put("oil-refinery", r, 0, recipe="advanced-oil-processing" if adv else "basic-oil-processing")
        A.pipe((r + 4, -1), (r + 4, ROW["petro"])); A.ug((r + 2, -1), (r + 2, -4)); A.ug((r, -1), (r, -6))
        A.pipe((r + 3, 5), (r + 3, 6)); A.ug((r + 1, 5), (r + 1, 7))
    A.pipe((3, 6), (REF[-1] + 3, 6)); A.pipe((1, 8), (REF[-1] + 1, 8))
    def plant(x, recipe, *cols, kind=CP):                     # inputs (column, row name); facing S the inputs are below, the first fluid on the right
        A.put(kind, x, -14, "S", recipe=recipe)
        for c, row in cols:
            v = ROW[row]
            if row == "water": A.pipe((x + c, -11), (x + c, -9))
            elif row == "heavy": A.ug((x + c, -11), (x + c, -8))
            else: A.ug((x + c, -11), (x + c, v - 1))
    for x in (3, 7):
        plant(x, "plastic-bar", (0, "petro")); A.ins(x, -15, "N"); A.ins(x + 1, -15, "S", kind=LI)
    A.belt((-5, -16), (8, -16)); A.belt((8, -17), (-4, -17))
    plant(13, "sulfur", (2, "water"), (0, "petro")); A.ins(12, -13, "E"); A.belt((11, -13), (11, -18), (-2, -18))
    A.ins(16, -13, "W"); plant(17, "sulfuric-acid", (2, "water")); A.ins(18, -15, "N"); A.put("iron-chest", 18, -16); A.pipe((19, -15), (19, -16))
    plant(22, "lubricant", (0, "heavy")); A.pipe((22, -15), (22, -16), (28, -16))
    for x in (21, 27): A.put(AM2, x, -19, "S", recipe="electric-engine-unit"); A.ins(x + 1, -20, "S"); A.put("passive-provider-chest", x + 1, -21)
    A.ins(24, -18, "E"); A.put("iron-chest", 25, -18); A.ins(26, -18, "W")
    plant(27, "heavy-oil-cracking", (2, "water"), (0, "heavy")); A.pipe((29, -15), (30, -15)); A.ug((30, -14), (30, -6))
    for x in (34, 39):
        plant(x, "light-oil-cracking", (2, "water"), (0, "light")); A.pipe((x, -15), (x - 1, -15)); A.ug((x - 1, -14), (x - 1, -4)); A.pipe((x - 1, -3), (x - 1, -2))
    plant(42, "solid-fuel-from-light-oil", (0, "light")); A.ins(45, -13, "W")
    plant(46, "rocket-fuel", (1, "light"), kind=AM2); A.ins(49, -13, "W"); A.put("passive-provider-chest", 50, -13)
    A.pipe((4, -2), (38, -2)); A.pipe((3, -2), (4, -2)); A.pipe((2, -5), (47, -5)); A.pipe((0, -7), (27, -7)); A.pipe((15, -9), (41, -9))
    return L, A, REF
def supply(L):
    """water from the lake to both rows, crude from the south"""
    L.put("offshore-pump", 49, 57, "E"); L.pipe((48, 57), (48, 57)); far(L, [(48, 58), (48, 66)]); far(L, [(47, 66), (21, 66)]); far(L, [(20, 66), (8, 66)])
    far(L, [(-16, 83), (18, 83)]); far(L, [(18, 82), (18, 67)]) ; L.drop((18, 66)); 
def wells():
    L = Lay("wells")
    W = [(46, 420, "E"), (48, 429, "E"), (46, 438, "E"), (55, 420, "W"), (57, 429, "W"), (55, 438, "W")]
    for x, y, d in W:
        L.put("pumpjack", x - 1, y - 1, d); o = y + 1 if d == "E" else y - 1
        L.pipe((x + 2, o), (50, o)) if d == "E" else L.pipe((x - 2, o), (52, o))
    ys = sorted({y + 1 for x, y, d in W if d == "E"} | {y - 1 for x, y, d in W if d == "W"}, reverse=True)
    for a, b in zip(ys, ys[1:]):
        if a - b <= 3: L.pipe((51, a), (51, b))
        else: far(L, [(51, a - 1), (51, b + 1)])
        L.pipe((51, a), (51, a)); L.pipe((51, b), (51, b))
    far(L, [(51, ys[-1] - 1), (51, 262)]); L.put("pump", 51, 260, "N"); far(L, [(51, 259), (51, 82)]); L.pipe((51, 81), (51, 81)); far(L, [(50, 81), (-14, 81)])
    y = 84; P = [L.put(MED, x, 79) for x in (8, 17, 26, 35, 44)] + [L.put(MED, 53, 79)]
    while y < 417: P.append(L.put(MED, 53, y)); y += 9 if y != 255 else 6
    P.append(L.put(MED, 53, 415)); chain(L, P)
    top = P[-1]
    for x, y in ((49, 422), (53, 424), (53, 432), (50, 432), (49, 435), (53, 435)): L.put(MED, x, y)
    return L
if __name__ == "__main__":
    L, A, REF = site(); supply(L); W = wells(); nets(L, W)
    late = lambda n, x, y: (n in (CP, AM2) and x > X + 16) or ("inserter" in n and x >= X + 16) or ("chest" in n)
    for k, e in list(L.e.items()):
        if e[0] == "oil-refinery": L.e[k] = e[:4] + ({"recipe": "basic-oil-processing"},) + e[5:]
    B = Lay("chem_all"); 
    base = [(MED, -8, 28)]
    ks = []
    for x, y in ((-8, 28), (-8, 36), (-8, 44), (-8, 52)): ks.append(L.put(MED, x, y))
    chain(L, ks); L.w.pop(0); L.w.append(("copper", ks[0], ks[1]))
    lay = L.save(pole=MED, stand=[(MED, 8, 79)], file="chem_all", off=cells_of("boot_frame") | W.at.keys())
    keep = [k for k, e in lay.entities.items() if late(e.name, *lay.xy(e))]
    write_layout(lay.with_entities(remove=keep), os.path.join(OUT, "chem1.fkp"))
    print("late", len(keep))
    C2 = Lay("chem2")
    for k, e in L.e.items():
        if k in keep: C2.put(e[0], min(c[0] for c in e[5]), min(c[1] for c in e[5]), e[3], **e[4])
    C2.pipe((19, 67), (20, 67))                      # the refineries' own water: joined to the plants' water line
    C2.save()
    show(L, 6 - 40, 50, 55, 85)
    from collections import Counter
    st = [p for p in poles_of("chem_all")]; print(len(st))
    # the wells' own poles joined
    W.wire_poles(); dark(W); W.save(); PP = Lay("port6"); PP.put("roboport", 2, 47); PP.save()
