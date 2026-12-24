"""Fulgora, served by robots. Yard: pad, ports, storage, rods and accumulators on the flat west of the shore. Scrap: drills straight into a recycler, its pieces
into a chest that sends them off. Works: one compact block for the packs, with three short pipe headers (water, solution, electrolyte) and oil off the shore."""
from lib import *
from make_boot import limit
MED = "medium-electric-pole"; EM = "electromagnetic-plant"; CP = "chemical-plant"; AM2 = "assembling-machine-2"; FI = "fast-inserter"
X, Y = -154, -62                                   # the works' own 0,0
def feed(L, hx, hy, side, cx, cy, items, kind=FI): L.ins(hx, hy, side, kind=kind); L.ask(cx, cy, items)
def out(L, hx, hy, side, cx, cy, item, n): L.ins(hx, hy, side, kind=FI, **limit(item, n)); L.put("passive-provider-chest", cx, cy)
def works():
    L = Lay("f_works"); P = lambda *p: L.pipe(*[(X + a, Y + b) for a, b in p])
    def F(hx, hy, side, cx, cy, items): feed(L, X + hx, Y + hy, side, X + cx, Y + cy, items)
    def O(hx, hy, side, cx, cy, item, n): out(L, X + hx, Y + hy, side, X + cx, Y + cy, item, n)
    # solution | electrolyte | pack | capacitor | superconductor, W to E, all four high at y 0..3
    L.put(EM, X + 1, Y, "N", recipe="electrolyte"); L.put(EM, X + 6, Y, "S", recipe="electromagnetic-science-pack")
    L.put(EM, X + 11, Y, "N", recipe="supercapacitor"); L.put(EM, X + 17, Y, "N", recipe="superconductor")
    F(1, -1, "N", 1, -2, {"stone": 10})
    F(6, -1, "N", 6, -2, {"supercapacitor": 4, "accumulator": 4}); O(9, -1, "S", 9, -2, "electromagnetic-science-pack", 2000)
    F(11, -1, "N", 11, -2, {"battery": 6, "electronic-circuit": 20, "holmium-plate": 10, "superconductor": 10}); O(14, -1, "S", 14, -2, "supercapacitor", 20)
    F(17, -1, "N", 17, -2, {"copper-plate": 10, "plastic-bar": 10, "holmium-plate": 10}); O(20, -1, "S", 20, -2, "superconductor", 40)
    P((5, -6), (5, 2)); P((3, 4), (10, 4), (10, 1)); P((15, -6), (16, -6), (16, 2))          # light oil in a column of its own: a plant with one fluid lets it out at the other side too
    P((0, 2), (0, 6), (21, 6)); L.pipe_ug((X + 21, Y - 2), (X + 21, Y + 5)); P((21, -3), (21, -10), (17, -10))
    # holmium solution, plates of it, ice, light oil, refined concrete
    L.put(CP, X + 5, Y - 9, "N", recipe="holmium-solution"); F(8, -8, "E", 9, -8, {"holmium-ore": 20, "stone": 10})
    L.put(AM2, X + 1, Y - 5, "E", recipe="holmium-plate"); P((4, -4), (4, -4)); O(2, -6, "S", 2, -7, "holmium-plate", 160)
    L.put(CP, X + 5, Y - 14, "N", recipe="ice-melting"); F(6, -15, "N", 6, -16, {"ice": 40})
    P((-1, -10), (-1, -11), (15, -11), (15, -10)); P((5, -10), (5, -10))
    L.put(CP, X + 15, Y - 9, "N", recipe="heavy-oil-cracking")
    L.put(AM2, X - 2, Y - 9, "N", recipe="refined-concrete"); F(-3, -9, "W", -4, -9, {"steel-plate": 5, "iron-stick": 40, "concrete": 100}); O(-3, -7, "E", -4, -7, "refined-concrete", 100)
    L.put("offshore-pump", X + 22, Y - 6, "E")
    return L
def yard():
    """what comes first: the pad, two ports, rods and accumulators, forty chests to store what the scrap gives"""
    L = Lay("f_yard"); L.put("cargo-landing-pad", -176, -68)
    for x, y in ((-161, -78), (-160, -50), (-190, -64)): L.put("roboport", x, y)
    L.ask(-163, -76, {"construction-robot": 40}); L.ins(-162, -76, "W", kind=FI)          # builders into the first port by a hand: a spider's robots carry none of their own kind
    for i in range(8):
        for j in range(6): L.put("accumulator", -190 + 2 * i + (i + 2) // 4, -84 + 2 * j)          # a column free for poles after every four
    for i in range(10):
        for j in range(4): L.put("storage-chest", -176 + i, -59 + j)
    return L
def scrap(name, units):
    """two drills feed a recycler between them; what it makes goes into a chest that sends it off to the store"""
    L = Lay(name)
    for x, y in units:
        L.put("electric-mining-drill", x, y + 1, "E"); L.put("electric-mining-drill", x + 5, y + 1, "W"); L.put("recycler", x + 3, y, "N"); L.put("active-provider-chest", x + 3, y - 1)
        L.put(MED, x + 4, y - 1)
    return L
def makers():
    """accumulators, sticks, plants; and recyclers that open what is wanted as something else, while that is short"""
    from make_cells import cells
    L = Lay("f_makers"); x = cells(L, -190, -56, [("accumulator", 20, None, 2), ("iron-stick", 100, None, 20), ("electromagnetic-plant", 2, None, 1), ("recycler", 4, None, 1)])
    for i, (junk, want, n) in enumerate((("iron-gear-wheel", "iron-plate", 400), ("advanced-circuit", "plastic-bar", 200), ("low-density-structure", "copper-plate", 200), ("processing-unit", "electronic-circuit", 200))):
        x = -190 + 4 * i; y = -45
        L.ask(x, y, {junk: 20}); L.ins(x, y + 1, "N", kind=FI, **limit(want, n)); L.put("recycler", x, y + 2, "S"); L.put("active-provider-chest", x + 1, y + 6); L.put(MED, x + 2, y + 1)
    return L
def sites(n, box, taken, least=2500):
    """the n best places for a unit in a box: most scrap under its two drills' five by five, no two on the same ground"""
    O = {(int(a), int(b)): int(c) for a, b, c in (l.split() for l in open("ground-scrap.txt") if l.strip())}
    under = lambda x, y: sum(O.get((x + i, y + j), 0) for i in range(-1, 4) for j in range(-1, 4))
    C = sorted(((min(under(x, y + 1), under(x + 5, y + 1)) * 3 + under(x, y + 1) + under(x + 5, y + 1), x, y) for x in range(box[0], box[2]) for y in range(box[1], box[3])), reverse=True)
    out, used = [], set(taken)
    for v, x, y in C:
        cs = {(x + i, y + j) for i in range(8) for j in range(-1, 4)}
        if v >= least and len(out) < n and not cs & used: out.append((x, y)); used |= {(a + i, b + j) for a, b in cs for i in (-1, 0, 1) for j in (0,)}
    return out
def wet():
    """cells no pole can stand on: oil, cliffs"""
    return {(-216 + i, int(l[:4])) for l in open("ground-fulgora.txt") for i, c in enumerate(l[5:].rstrip("\n")) if c in "~#C"}
def steam(X, Y):
    """ice to water, and the solid fuel the scrap gives burned under two boilers: power that does not wait for a storm"""
    L = Lay("f_steam"); L.put(CP, X, Y, "N", recipe="ice-melting"); feed(L, X + 1, Y - 1, "N", X + 1, Y - 2, {"ice": 50}); L.pipe((X, Y + 3), (X, Y + 3)); L.pipe((X, Y + 7), (X, Y + 7))
    for y in (Y + 4, Y + 8):
        L.put("boiler", X, y, "E"); L.put("steam-engine", X + 2, y, "E"); L.put("steam-engine", X + 7, y, "E"); feed(L, X - 1, y + 1, "W", X - 2, y + 1, {"solid-fuel": 20})
    return L
def rods(all_, r=12):
    """rods set greedily till every piece is within r of one (they catch from 15), on dry ground free of everything"""
    G = {}
    for l in open("ground-fulgora.txt"):
        y, row = int(l[:4]), l[5:].rstrip("\n")
        for i, c in enumerate(row): G[-216 + i, y] = c
    L = Lay("f_rods"); left = set(all_); free = lambda x, y: all(G.get((x + i, y + j)) in tuple(".SR") and (x + i, y + j) not in all_ for i in (0, 1) for j in (0, 1))
    C = [c for c in G if free(*c)]
    while left:
        b = max(C, key=lambda c: sum((c[0] - x) ** 2 + (c[1] - y) ** 2 <= r * r for x, y in left)); got = {(x, y) for x, y in left if (b[0] - x) ** 2 + (b[1] - y) ** 2 <= r * r}
        if not got: print("no rod near", sorted(left)[:6]); break
        left -= got
        if not L.at.keys() & {(b[0] + i, b[1] + j) for i in (0, 1) for j in (0, 1)}: L.put("lightning-rod", *b)
    return L
if __name__ == "__main__":
    W = works(); Yd = yard(); S = scrap("f_scrap", sites(7, (-158, -56, -134, -32), W.at.keys() | Yd.at.keys())); S2 = scrap("f_scrap2", sites(10, (-212, -76, -190, -56), Yd.at.keys())); M = makers(); E = steam(-180, -36); A = [W, Yd, S, M, S2, E]
    for i, a in enumerate(A):
        for b in A[i + 1:]:
            if a.at.keys() & b.at.keys(): print("both", a.name, b.name, sorted(a.at.keys() & b.at.keys())[:5])
    all_ = set().union(*[a.at.keys() for a in A]); R = rods(all_); all_ |= R.at.keys(); print(sum(e[0] == "lightning-rod" for e in R.e.values()), "rods"); O = lambda *n: all_ | wet() | cells_of(*n)
    R.save(pole=MED, stand=[], off=O()); st = poles_of("f_rods"); Yd.save(pole=MED, stand=st, off=O("f_rods")); st = st + poles_of("f_yard")
    W.save(pole=MED, stand=st, off=O("f_rods", "f_yard")); S.save(pole=MED, stand=st + poles_of("f_works"), off=O("f_rods", "f_yard", "f_works")); S2.save(pole=MED, stand=st, off=O("f_rods", "f_yard", "f_works", "f_scrap")); M.save(pole=MED, stand=st, off=O("f_rods", "f_yard", "f_works", "f_scrap", "f_scrap2"))
    E.save(pole=MED, stand=st + poles_of("f_makers"), off=O("f_rods", "f_yard", "f_works", "f_scrap", "f_scrap2", "f_makers"))
    show(W)
