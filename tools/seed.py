"""The seed on the standard map: every root, the belts between them, the mall. Absolute tiles.
parts() -> {name: Cell}; they never share a tile (asserted), and wires stay inside a part or name a pole laid twice."""
from organs import *
from oil import oil
import territory

M = "medium-electric-pole"


class Part(Cell):
    everything = {}

    def __init__(self, name):
        super().__init__()
        self.part = name
        self.shared = set()   # what belongs to another part, drawn again for its wires

    def add(self, key, name, x, y, d=0, again=False, **kw):
        before = set(self.taken)
        if again:
            self.shared.add(key)
        k = super().add(key, name, x, y, d, **kw)
        for c in set(self.taken) - before:
            o = Part.everything.get(c)
            assert again or o is None, f"{self.part}/{key} on {c}: {o}"
            Part.everything.setdefault(c, f"{self.part}/{key}")
        return k

    def run(self, key, pts, name="transport-belt", last=None):
        """belts through corner points; each tile faces the next; `last` is the way the end faces"""
        tiles = []
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            assert dx == 0 or dy == 0
            x, y = x0, y0
            while (x, y) != (x1, y1):
                tiles.append((x, y, {(1, 0): E, (-1, 0): W, (0, 1): S, (0, -1): N}[dx, dy]))
                x, y = x + dx, y + dy
        x, y = pts[-1]
        tiles.append((x, y, tiles[-1][2] if last is None else last))
        for i, (x, y, d) in enumerate(tiles):
            self.add(f"{key}{i}", name, x, y, d)

    def under(self, key, x0, y0, x1, y1, d):
        self.add(key + "a", "underground-belt", x0, y0, d, type="input")
        self.add(key + "b", "underground-belt", x1, y1, d, type="output")

    def poles(self, *pts, start=None):
        """a chain of poles; the first may be one that stands already (`start`)"""
        last = None
        for i, (x, y) in enumerate(([start] if start else []) + list(pts)):
            k = self.taken.get((x, y)) or f"pole{x},{y}"
            if k not in self.ents:
                self.add(k, M, x, y, again=(start == (x, y)))
            if last:
                a, b = self.ents[last], self.ents[k]
                assert (a["x"] - b["x"]) ** 2 + (a["y"] - b["y"]) ** 2 <= 81, (last, k)
                self.copper(last, k)
            last = k
        return last


RAW = dict(iron="iron-plate", gear="iron-gear-wheel", circ="electronic-circuit", cable="copper-cable")
BENCHES = [  # want, need, first recipe, slots of the chest. All recipes of one bench eat the same things:
    # a hand that holds a plate when the recipe turns to something without plates never lets go of it.
    ({}, {"iron-plate": 50}, "iron-gear-wheel", 1),                                                         # 0 until the gear works stand
    ({}, {"copper-plate": 50}, "copper-cable", 1),                                                          # 1 until the cable works stands
    ({}, {"iron-plate": 30, "copper-cable": 90}, "electronic-circuit", 1),                                  # 2
    ({"assembling-machine-1": 9, "electric-mining-drill": 8, "inserter": 30, "blueprint-deployer": 3},
     {"iron-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 30}, "assembling-machine-1", 24),      # 3
    ({}, {"iron-plate": 30, "iron-gear-wheel": 30}, "transport-belt", 2),                                   # 4
    ({}, {"copper-plate": 20, "iron-gear-wheel": 20}, "automation-science-pack", 1),                        # 5 until the packs organ runs
    ({"constant-combinator": 4, "decider-combinator": 4, "area-scanner": 4, "arithmetic-combinator": 1},
     {"electronic-circuit": 20, "copper-cable": 30}, "arithmetic-combinator", 24),                          # 6
    ({}, {"iron-plate": 10, "iron-gear-wheel": 10, "inserter": 10}, "long-handed-inserter", 1),             # 7
    ({}, {"stone": 50}, "stone-furnace", 1),                                                                # 8 until the kiln at the quarry stands
    ({}, {"iron-gear-wheel": 20, "electronic-circuit": 20, "transport-belt": 8}, "lab", 1),                 # 9
    ({}, {"iron-plate": 20, "transport-belt": 10}, "underground-belt", 1),                                  # 10
    ({}, {"steel-plate": 6, "iron-stick": 12, "copper-cable": 10}, "medium-electric-pole", 1),              # 11
]
LIMIT = {0: 30, 1: 60, 2: 90, 3: 2, 4: 60, 5: 20, 7: 25, 9: 4, 10: 8, 11: 12}   # out-hands stop at this stock
AUTO = (3, 6)   # benches whose recipe the wires choose


def bench_at(i):
    return -1 - 5 * (i % 4), 22 + 3 * (i // 4)


def chest(p, key, x, y, item, bar, kind="storage-chest"):
    kw = {"bar": bar}
    if kind == "storage-chest":
        kw["request_filters"] = {"sections": [{"index": 1, "filters": [{"index": 1, "name": item, "quality": "normal", "comparator": "=", "count": 0}]}]}
    p.add(key, kind, x, y, **kw)


def bench_part(i, rec, limit):
    """bench i as a player leaves it after choosing a recipe and a stock limit by hand"""
    want, need, _, bar = BENCHES[i]
    b = bench(want, need, rec, hand=True, bar=bar, limit=(rec, limit))
    del b.ents["pole"]
    return Cell().merge(b, *bench_at(i))


def parts():
    Part.everything = {}
    P = {}

    def part(n):
        P[n] = Part(n)
        return P[n]
    k = part("kit")   # what stands already, so that nothing is drawn on it
    for i, x in enumerate((7, 11, 15)):
        k.add(f"s{i}", "solar-panel", x, 14), k.add(f"t{i}", "solar-panel", x, 18)
    k.add("port", "roboport", 6, 6)
    for i, (x, y) in enumerate([(8, 11), (10, 14), (14, 14), (10, 18), (14, 18), (21, 13), (21, 17)]):
        k.add(f"p{i}", M, x, y)
    for x in (2, 3, 4):
        k.add(f"c{x}", "steel-chest", x, 8), k.add(f"d{x}", "steel-chest", x, 9)
    k.add("ac", "accumulator", 20, 14), k.add("ad", "accumulator", 20, 18)
    # -- the mall
    grid = {}
    m = part("grid")
    m.poles((6, 20), start=(10, 18))
    for i in range(len(BENCHES)):
        x, y = bench_at(i)
        k = m.add(f"b{i}", M, x + 1, y + 1)
        grid[(x, y)] = k
        for dx, dy in ((5, 0), (0, -3)):
            o = grid.get((x + dx, y + dy))
            if o:
                m.copper(k, o), m.red(k, o)
        if i == 0:
            m.copper("pole6,20", k)
    for i, (want, need, rec, bar) in enumerate(BENCHES):
        x, y = bench_at(i)
        c = part(f"bench{i}")
        b = bench(want, need, rec, hand=True, bar=bar, limit=(rec, LIMIT[i]) if i in LIMIT else None)
        del b.ents["pole"]
        c.merge(b, x, y)
    P["auto"] = Cell()   # the same benches with their wires and constants, laid over them once combinators are known
    for i, (want, need, rec, bar) in enumerate(BENCHES):
        x, y = bench_at(i)
        c = bench(want, need, rec, bar=bar)
        if i in AUTO:
            P[f"auto{i}"] = Cell().merge(c, x, y)
    st = part("stock")   # what the network holds, times -1, on the mall's red wire
    st.add("port", "roboport", 6, 6, again=True, control_behavior={"read_items_mode": 1})
    st.add("neg", "arithmetic-combinator", 6, 12, E, control_behavior={"arithmetic_conditions": {
        "first_signal": {"type": "virtual", "name": "signal-each"}, "second_constant": -1, "operation": "*",
        "output_signal": {"type": "virtual", "name": "signal-each"}}})
    st.poles((6, 20), start=(6, 13)) if 0 else None
    st.add("a", M, 8, 11, again=True), st.add("b", M, 10, 14, again=True), st.add("c", M, 10, 18, again=True)
    st.add("d", M, 6, 20, again=True), st.add("e", M, 0, 23, again=True)
    st.red("port", "neg")
    st.wire("neg", ORED, "b", RED)
    st.red("b", "c", "d", "e")
    # -- trunk poles and the port by the science line
    t = part("trunk")
    t.poles((11, 25), (11, 33), (11, 41), (11, 47), (13, 48), start=(10, 18))
    t.poles((9, 35), start=(11, 33))
    t.poles((4, 51), (0, 51), start=(11, 47))
    t.add("r1", "roboport", 16, 44)
    # -- iron
    i = part("iron")
    c, o, _ = smelter(2, "iron-ore", "iron-plate", linked=False)
    i.merge(c, -7, 52, "s_")
    i.add("zero", M, 0, 51, again=True), i.copper("s_pole", "zero")
    i.run("head", [(1, 52), (0, 52)])
    i.under("u", 0, 53, 2, 53, E)
    i.run("out", [(3, 53), (12, 53)], last=N)
    i.under("v", 12, 52, 12, 48, N)
    i.run("up", [(12, 47), (12, 37)])
    i.run("ore", [(-1, 70), (1, 70), (1, 53)])
    i.add("ci0", "fast-inserter", 13, 43, W, **stock_below("iron-plate", 700)), chest(i, "cc0", 14, 43, "iron-plate", 6)
    i.poles((4, 58), (4, 66), (-1, 69), start=(0, 51))
    c, o, _ = miner(1, "iron-ore", linked=False)
    i.merge(c, -8, 70, "m_")
    i.copper("pole-1,69", "m_pole")
    w = part("west")   # the port that reaches both patches
    w.add("sp", M, -7, 51, again=True)
    w.poles((-12, 57), (-16, 60), start=(-7, 51)) if 0 else None
    w.poles((-12, 57), (-16, 60))
    w.copper("sp", "pole-12,57")
    w.add("r2", "roboport", -20, 58)
    # -- coal
    c5 = part("coal")
    c, o, _ = miner(5, "coal", tip=1, linked=False)
    c5.merge(c, 40, 50, "m_")
    c5.poles((20, 48), (26, 48), (33, 49), start=(13, 48))
    c5.copper("pole33,49", "m_pole")
    c5.run("a", [(33, 50), (12, 50)])
    ct = part("coaltap")   # a little coal for the robots' stock while the burners stand
    ct.add("ci", "inserter", 21, 51, N)
    chest(ct, "cc", 21, 52, "coal", 4)
    c5.add("split", "splitter", 11, 49, W)
    c5.run("b", [(10, 50), (1, 50), (1, 51)])
    n5 = part("coalnorth")
    n5.run("c", [(10, 49), (10, 25)])
    n5.under("u", 10, 24, 10, 22, N)
    n5.run("d", [(10, 21), (5, 21), (5, 12), (1, 12), (1, 13)])
    z = part("steel")   # one furnace where the iron comes up beside the coal: poles for the cells to come
    z.add("f", "stone-furnace", 14, 47)
    z.add("ii", "inserter", 13, 47, W), z.add("ic", "inserter", 14, 49, S), z.add("io", "inserter", 15, 46, S)
    chest(z, "c", 15, 45, "steel-plate", 10)
    # -- copper
    q = part("copper")
    c, o, _ = smelter(4, "copper-ore", "copper-plate", linked=False, most=COPPER)
    q.merge(c, -7, 14, "s_")
    q.poles((0, 13), start=(8, 11))
    q.copper("pole0,13", "s_pole")
    q.run("head", [(1, 14), (0, 14)])
    q.under("u", 0, 15, 2, 15, E)
    q.run("out", [(3, 15), (4, 15), (4, 23), (12, 23), (12, 35)])
    q.add("ci", "fast-inserter", 3, 18, E, **stock_below("copper-plate", 500))
    chest(q, "cc", 2, 18, "copper-plate", 4)
    # -- makers that eat from the belts, no requester: gears and sticks south of the iron plates, cable under the copper
    mk = part("makers")
    mk.poles((8, 56), start=(4, 51))
    for n, (x, rec) in enumerate(((5, "iron-gear-wheel"), (9, "iron-stick"))):
        mk.add(f"m{n}", "assembling-machine-1", x, 55, recipe=rec)
        mk.add(f"i{n}", "fast-inserter", x + 1, 54, N), mk.add(f"o{n}", "inserter", x + 1, 58, N, **stock_below(rec, 200))
        chest(mk, f"c{n}", x + 1, 59, rec, 2)
    cw = part("cablemaker")
    cw.add("b0", M, 0, 23, again=True), cw.add("p", M, 4, 26), cw.copper("b0", "p")
    cw.add("m", "assembling-machine-1", 5, 25, recipe="copper-cable")
    cw.add("i", "fast-inserter", 6, 24, N), cw.add("o", "fast-inserter", 6, 28, N, **stock_below("copper-cable", 500)), chest(cw, "c", 6, 29, "copper-cable", 2)
    r = part("copperore")
    c, o, _ = miner(3, "copper-ore", linked=False)
    r.merge(c, -40, 31, "m_")
    r.poles((-23, 21), (-31, 22), (-32, 30), start=(-15, 23))
    r.copper("pole-32,30", "m_pole")
    r.run("ore", [(-33, 31), (-33, 20), (1, 20), (1, 15)])
    # -- stone
    s = part("stone")
    s.poles((29, 11), (37, 8), (44, 4), (50, -2), (54, -6), (58, -9), start=(21, 13))
    s.add("r3", "roboport", 46, 0)
    s.add("d1", "electric-mining-drill", 61, -12, W), s.add("d2", "electric-mining-drill", 57, -12, E)
    chest(s, "c", 60, -11, "stone", 20)
    kl = part("kiln")   # furnaces made at the quarry's own chest
    kl.add("m", "assembling-machine-1", 59, -15, recipe="stone-furnace") if 0 else None
    kl.add("i", "inserter", 60, -10, N)
    kl.add("m", "assembling-machine-1", 59, -9, recipe="stone-furnace")
    kl.add("o", "inserter", 60, -6, N), kl.add("c", "passive-provider-chest", 60, -5, bar=1)
    # -- science
    wf = part("wafer")   # circuits first, then the packs line goes on from its end
    wf.merge(wafer(), 14, 36, "w_")
    wf.add("tp", M, 11, 33, again=True), wf.copper("tp", "w_pa")
    wf.run("head", [(12, 36), (13, 36)])
    wf.run("out", [(13, 37), (13, 38)])
    wf.add("ci", "fast-inserter", 13, 39, N, **stock_below("electronic-circuit", 500)), chest(wf, "cc", 13, 40, "electronic-circuit", 4)
    f = part("packs")
    c, o, _ = flower(6, linked=False)
    f.merge(c, 22, 36, "f_")
    f.add("tp", M, 17, 35, again=True), f.copper("tp", "f_p1")
    f.run("gl", [(21, 26), (14, 26)]), f.run("rl", [(21, 42), (14, 42)])
    f.under("g", 13, 26, 9, 26, W)
    f.run("gb", [(8, 26), (8, 35)])
    b = part("labs")
    c, o, _ = labs(7, linked=False)
    b.merge(c, 1, 36, "l_")
    b.add("tp", M, 9, 35, again=True), b.copper("tp", "l_pole")
    b.run("head", [(8, 36)] * 1 + [(8, 36)], last=W)
    b.under("r", 13, 42, 9, 42, W), b.run("rb", [(8, 42), (8, 37)])
    b = part("labfeed")   # red packs by robot until the packs organ sends its own
    b.add("rq", "requester-chest", 9, 44, request_filters={"sections": [{"index": 1, "filters": [
        {"index": 1, "name": "automation-science-pack", "quality": "normal", "comparator": "=", "count": 20}]}]})
    b.add("ri", "inserter", 9, 43, S)
    h = part("hearth")   # smelts the kit's ore, robots bring ore and coal
    h.poles((25, 21), (33, 21), start=(21, 17))
    for n, (x, yy) in enumerate(((22, 22), (30, 22), (22, 19), (30, 19))):
        h.add(f"a{n}", "stone-furnace", x, yy), h.add(f"b{n}", "stone-furnace", x + 5, yy)
        h.add(f"i{n}", "inserter", x + 2, yy, W), h.add(f"j{n}", "inserter", x + 4, yy, E)
        h.add(f"c{n}", "storage-chest", x + 3, yy)
    e = part("east")   # the fifth port, for the packs to come
    e.poles((33, 44), (41, 44), (50, 44), (58, 44), start=(33, 49))
    e.add("r5", "roboport", 60, 43)
    # -- bricks where the furnace works stood, oil, and the labs' blue lane
    br = part("bricks")
    for c in [c for c, o in Part.everything.items() if o.startswith(("kiln/", "bench8", "bench9", "bench10", "bench11"))]:
        del Part.everything[c]
    br.add("i", "inserter", 60, -10, N)
    br.add("f", "stone-furnace", 60, -9, items=[{"id": {"name": "coal"}, "items": {"in_inventory": [{"inventory": 1, "stack": 0, "count": 5}]}}])
    br.add("o", "inserter", 60, -7, N), br.add("c", "passive-provider-chest", 60, -6, bar=1)
    oil(part("wells"), "wells"), oil(part("oil"), "works")
    bl = part("blue")   # from the bench's own chest along the north labs
    bl.add("take", "inserter", -6, 28, N, **filt("chemical-science-pack"))
    bl.run("lane", [(-6, 29), (-6, 30), (-29, 30)])
    bl.add("take2", "inserter", -16, 28, N, **filt("chemical-science-pack"))   # the bench's leftovers stay in its chest
    bl.add("side", "transport-belt", -16, 29, S)
    for x in (-8, -11, -15, -18, -22, -25, -29):
        bl.add(f"in{x}", "inserter", x, 31, N)
    bl.poles((-20, 29), (-27, 29), start=(-15, 29))
    te = part("territory")   # the first cell of the roboport lattice, east of the quarry
    te.poles((63, -3), (71, 1), start=(58, -9))
    te.merge(territory.cell(first=True), 95, 1, "t_")
    te.poles((71, 1), start=None)
    way = [(11, 10), (14, 14), (21, 13), (29, 11), (37, 8), (44, 4), (50, -2), (54, -6), (58, -9)]
    for a in way[:-1]:
        te.add("w%d,%d" % a, M, *a, again=True)
    te.red(*["w%d,%d" % a for a in way[:-1]], "pole58,-9", "pole63,-3")
    # the territory has its own red wire, for the stock lies on it: two deployers hand the genome over the gap
    te.add("ra", "blueprint-deployer", 66, -3), te.add("rc", "constant-combinator", 67, -3, **constant(dict(C=1))), te.add("rb", "blueprint-deployer", 68, -3)
    te.red("pole63,-3", "ra"), te.green("ra", "rc", "rb"), te.red("rb", "pole71,1")
    # -- the yolk: burner drills that drop into furnaces, taken away again
    y = part("yolk")
    y.poles((-15, 67), (-15, 75), (-7, 75), start=(-16, 60))
    for n, x in enumerate((-17, -14, -11, -8, -5)):
        chest(y, f"c{n}", x, 76, "iron-plate", 10)
        y.add(f"i{n}", "inserter", x, 77, S), y.add(f"f{n}", "stone-furnace", x, 78), y.add(f"d{n}", "burner-mining-drill", x, 80, N)
    for c in [c for c, o in Part.everything.items() if o.startswith(("yolk/", "coaltap/"))]:   # gone before the rest comes
        del Part.everything[c]
    t2 = part("coaltap2")   # coal for the plastic; the kit's one active chest, for the storage chests are all used
    t2.add("ci", "inserter", 21, 51, N, **stock_below("coal", 200)), t2.add("cc", "active-provider-chest", 21, 52, bar=4)
    # -- the second line: iron B south of the first row, a coal row for it, steel at the end
    w2 = part("westport")   # the western port's second place, clear of the lines to come
    w2.poles((-1, 47), (-8, 47), (-16, 47), start=(0, 51))
    w2.add("r2", "roboport", -20, 43)
    pm = part("pipes")
    pm.add("m", "assembling-machine-1", 2, 55, recipe="pipe")
    pm.add("i", "inserter", 3, 54, N), pm.add("o", "inserter", 3, 58, N), chest(pm, "c", 3, 59, "pipe", 2)
    bc = part("bcoal")
    c, o, _ = miner(5, "coal", tip=1, linked=False)
    bc.merge(c, 37, 57, "m_")
    bc.add("tp", M, 40, 49, again=True), bc.copper("tp", "m_pole"), bc.red("tp", "m_pole")
    bc.run("a", [(30, 57), (12, 57)], last=S)
    bc.add("split", "splitter", 11, 58, S)
    bc.run("s", [(12, 59), (12, 61)])
    bc.run("w", [(11, 59), (11, 60), (3, 60)])
    bc.under("u", 2, 60, 0, 60, W)
    bc.run("e", [(-1, 60)] * 2, last=S)
    bi = part("biron")
    c, o, _ = miner(1, "iron-ore", linked=False)
    bi.merge(c, -8, 77, "m_")
    bi.add("tp", M, -8, 69, again=True), bi.copper("tp", "m_pole"), bi.red("tp", "m_pole")
    bi.run("ore", [(-1, 77), (0, 77), (0, 72)])
    bi.under("x", 0, 71, 0, 69, N)
    bi.run("ore2", [(0, 68), (0, 63), (-1, 63), (-1, 62)])
    c, o, _ = smelter(2, "iron-ore", "iron-plate", linked=False)
    bi.merge(c, -9, 61, "s_")
    bi.poles((-6, 57), (-9, 60), start=(-7, 51)), bi.red("pole-7,51", "pole-6,57", "s_pole")
    bi.run("head", [(-1, 61), (-2, 61)])
    bi.under("p", -2, 62, 2, 62, E)
    bi.run("out", [(3, 62), (8, 62), (8, 66), (12, 66), (12, 63)])
    ci = part("ciron")   # a third row on the southern edge of the patch, onto the first row's line: it grows when that one is dug out
    c, o, _ = miner(1, "iron-ore", linked=False)
    ci.merge(c, -8, 84, "m_")
    ci.add("tp", M, -8, 76, again=True), ci.copper("tp", "m_pole"), ci.red("tp", "m_pole")
    ci.run("ore", [(-1, 84), (1, 84), (1, 71)])
    bs = part("bsteel")
    c, o, _ = smelter(8, "iron-plate", "steel-plate", tip=1, linked=False, probe=STEEL)
    bs.merge(c, 20, 62, "s_")
    bs.run("head", [(12, 62), (13, 62)])
    bs.under("p", 13, 63, 11, 63, W)
    bs.run("out", [(10, 63)] * 2, last=W)
    bs.add("ci", "inserter", 10, 64, N), chest(bs, "c", 10, 65, "steel-plate", 10)
    bs.poles((8, 61), (15, 58), (20, 61), start=(4, 58)), bs.red("pole4,58", "pole8,61", "pole15,58", "s_pole")
    bs.poles((9, 64), start=(8, 61))
    return P


ROOTS = dict(iron=[(-7, 50), (-8, 68)], coal=[(40, 48)], copper=[(-7, 12)], copperore=[(-40, 29)], packs=[(28, 37)], labs=[(1, 34)])

if __name__ == "__main__":
    tot = {}
    for n, c in parts().items():
        if n == "kit" or n.startswith("auto"):
            continue
        for a, b in c.bill().items():
            tot[a] = tot.get(a, 0) + b
    print(tot)
    print("genome", len(encode(genome())), "characters")
