"""The opening: benches round two requester chests for the kit's three assemblers, a pit of furnaces, labs, the plant's poles, the second roboport, the
burner drills at coal and iron, and the first long line: iron ore, 428 cells."""
from base import *
KITPOLES = [(MED, 8, 11), (MED, 10, 14), (MED, 14, 14), (MED, 10, 18), (MED, 14, 18), (MED, 21, 13), (MED, 21, 17)]
V = {"W": (-1, 0), "E": (1, 0), "N": (0, -1), "S": (0, 1)}
def pit2(L):
    L.ask(*H5, {"copper-ore": 20, "coal": 10})
    for s in "WEN":
        arm(L, *H5, s, "copper-plate", 100000, kind="stone-furnace", w=2)
    for x, y in ((H5[0] - 5, H5[1]), (H5[0] + 5, H5[1])): L.drop((x, y)); L.put("passive-provider-chest", x, y)
def limit(item, n): return dict(connect_to_logistic_network=True, logistic_condition={"first_signal": {"type": "item", "name": item}, "comparator": "<", "constant": n})
def arm(L, hx, hy, side, recipe, n, kind="assembling-machine-1", w=3, hand="inserter"):
    """hand, machine, hand, chest, going out from the hub chest at hx,hy"""
    dx, dy = V[side]; at = lambda k: (hx + dx * k, hy + dy * k)
    L.ins(*at(1), BACK[side], kind=hand)
    cx, cy = at(2 + w // 2) if w == 3 else (at(2) if side in "ES" else at(3)); o = 1 if w == 3 else 0
    L.put(kind, cx - o, cy - o, **({} if kind == "lab" else dict(recipe=recipe)))
    if kind == "lab": return
    L.ins(*at(2 + w), BACK[side], **limit(recipe, n)); L.put("storage-chest" if kind == "stone-furnace" or recipe == "automation-science-pack" else "passive-provider-chest", *at(3 + w))
H1, H2, H3, H4, H5 = (-6, 12), (-6, 26), (14, 28), (4, 28), (-4, -4)
ARMS = {"gear": (H1, "W", "iron-gear-wheel", 60), "cable": (H1, "E", "copper-cable", 90), "circuit": (H1, "N", "electronic-circuit", 60), "kiln": (H1, "S", "stone-furnace", 30),
        "kiln2": (H2, "N", "stone-furnace", 60), "belts": (H1, "S", "transport-belt", 700),
        "lab": (H2, "W", "lab", 2), "red": (H2, "E", "automation-science-pack", 30), "maker": (H2, "N", "assembling-machine-1", 14), "hands": (H2, "E", "inserter", 110), "poles": (H2, "W", "small-electric-pole", 120), "drill": (H2, "S", "electric-mining-drill", 24)}
box = {}
def build():
    allarms = Lay("arms")
    for nm, (h, s, r, n) in ARMS.items():
        L = Lay("a_" + nm); arm(L, *h, s, r, n, hand="fast-inserter" if nm in ("circuit", "red") else "inserter"); L.save()
        xs = [c[0] for c in L.at]; ys = [c[1] for c in L.at]; box[nm] = (min(xs), min(ys), max(xs), max(ys))
        if nm not in ("belts", "poles", "hands", "kiln2"):
            for (e, ax, ay, d, kw, cs) in L.e.values(): allarms.put(e, cs[0][0], cs[0][1], d)
    F = Lay("hubs")
    F.ask(*H1, {"iron-plate": 60, "copper-plate": 40, "copper-cable": 60, "stone": 20, "iron-gear-wheel": 20})
    F.ask(*H2, {"iron-plate": 40, "iron-gear-wheel": 40, "electronic-circuit": 30, "copper-plate": 10, "transport-belt": 4, "wood": 10, "copper-cable": 10, "stone": 20})
    F.ask(*H3, {"iron-ore": 60, "coal": 10})
    for s in "WENS": arm(F, *H3, s, "iron-plate", 100000, kind="stone-furnace", w=2)
    F.ask(*H4, {"automation-science-pack": 10})
    for s in "WE": arm(F, *H4, s, None, 0, kind="lab")
    pit2(F)
    # poles for all of it, seen together with the arms
    A = Lay("boot_frame")
    for LL in (allarms, F):
        for (e, ax, ay, d, kw, cs) in LL.e.values(): A.put(e, cs[0][0], cs[0][1], d)
    for x, y in ((25, 12), (25, 18), (30, 20), (30, 25)): A.put(MED, x, y)
    # north from the plant to the second roboport at 8,-42, the line's end and the smelter
    A.put("roboport", 6, -44)
    P = [(25, 12), (25, 3), (25, -6), (24, -15), (18, -21), (12, -26), (10, -34), (5, -40)]
    for p in P[1:]: A.put(MED, *p)
    plant = read_layout(os.path.join(OUT, "plant.fkp")); taken = {tuple(c) for e in plant.entities.values() for c in plant.cells(CAT, e)} | {(x, y) for x in range(2, 5) for y in range(8, 10)} | {(x, y) for x in range(7, 23) for y in range(14, 21)}
    lay = A.save(pole=MED, stand=KITPOLES, off=taken)
    drop = [k for k, e in lay.entities.items() if e.name not in REACH and e.name != "roboport"]
    port = [k for k, e in lay.entities.items() if e.name == "roboport"]
    fr = lay.with_entities(remove=drop + port); write_layout(fr, os.path.join(OUT, "boot_frame.fkp"))
    print("frame poles", len(fr.entities)); 
    R = Lay("port2"); R.put("roboport", 6, -44); R.save()
    F.save()
    PF = Lay("pit2"); pit2(PF); PF.save()
    B = Lay("burn_coal"); I = Lay("burn_iron")
    def pair(L, x, y):
        L.put("burner-mining-drill", x, y, "E"); L.put("storage-chest", x + 2, y); L.put("burner-mining-drill", x + 3, y - 1, "W")
    pair(B, 30, -400); pair(B, 30, -396)
    for k in range(3): pair(I, 404, -2 + 4 * k)
    B.save(); I.save()
def mine_w(L, x0, y, cols, first=True):
    """electric drills on both sides of a belt that runs W along y; three cells a drill, a pole in every seventh column"""
    x = x0; ks = []
    for i in range(cols):
        if i % 2 == 0: ks.append((x, y - 1)); L.put(MED, x, y - 1); x += 1
        L.put("electric-mining-drill", x, y - 3, "S"); L.put("electric-mining-drill", x, y + 1, "N"); x += 3
    L.put(MED, x, y - 1)
    return x - 1, ks
def line():
    L = Lay("line_iron")
    end, ks = mine_w(L, 403, LINE_Y, 4)
    L.belt((end, LINE_Y), (XO, LINE_Y), (XO, CI[0] + 4))
    x = 394; line = []
    while x > 14: L.put(MED, x, LINE_Y - 1); line.append(x); x -= 9
    A = [k for k, e in L.e.items() if e[0] == MED]; pos = {k: (L.e[k][1], L.e[k][2]) for k in A}
    A.sort(key=lambda k: pos[k][0]); chain(L, A); print("line starts", pos[A[0]], "n", len(A))
    L.put(MED, 12, -26); L.w.append(("copper", f"m/e{L.n}", A[0])); L.save()
if __name__ == "__main__":
    build(); line(); print(box)
    M, f, b = smelter("smelt_i0", CI[0]); c = CI[0]
    M.belt((-36, c), (-43, c), (-43, -16))
    M.belt((XO, c + 3), last="N") if False else None
    M.save()
