"""The seed on the standard map: every root, the belts between them, the mall. Absolute tiles.
parts() -> {name: Cell}; they never share a tile (asserted), and wires stay inside a part or name a pole laid twice."""
from organs import *

M = "medium-electric-pole"


class Part(Cell):
    everything = {}

    def __init__(self, name):
        super().__init__()
        self.part = name

    def add(self, key, name, x, y, d=0, again=False, **kw):
        before = set(self.taken)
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
BENCHES = [  # want, need, first recipe
    ({"iron-gear-wheel": 150, "stone-furnace": 14, "iron-stick": 10}, {"iron-plate": 60, "stone": 20}, "iron-gear-wheel"),
    ({"copper-cable": 200}, {"copper-plate": 50}, "copper-cable"),
    ({"electronic-circuit": 120}, {"iron-plate": 30, "copper-cable": 90}, "electronic-circuit"),
    ({"assembling-machine-1": 7, "electric-mining-drill": 6, "lab": 4}, {"iron-plate": 40, "iron-gear-wheel": 40, "electronic-circuit": 40, "transport-belt": 8, "stone": 20}, "assembling-machine-1"),
    ({"transport-belt": 100, "inserter": 30}, {"iron-plate": 40, "iron-gear-wheel": 40, "electronic-circuit": 20}, "inserter"),
    ({"automation-science-pack": 30}, {"copper-plate": 20, "iron-gear-wheel": 20}, "automation-science-pack"),
    ({"blueprint-deployer": 3, "constant-combinator": 3, "decider-combinator": 3, "area-scanner": 2, "arithmetic-combinator": 1},
     {"iron-plate": 16, "iron-gear-wheel": 6, "electronic-circuit": 30, "copper-cable": 40}, "blueprint-deployer"),
    ({"long-handed-inserter": 16, "underground-belt": 6, "splitter": 2, "electric-mining-drill": 6},
     {"iron-plate": 40, "iron-gear-wheel": 30, "inserter": 10, "transport-belt": 20, "electronic-circuit": 20}, "long-handed-inserter"),
    ({"electronic-circuit": 120}, {"iron-plate": 30, "copper-cable": 90}, "electronic-circuit"),
]


BARS = {0: 4, 1: 1, 2: 1, 5: 1, 8: 1}


def bench_at(i):
    return -1 - 5 * (i % 4), 22 + 3 * (i // 4)


def chest(p, key, x, y, item, bar, kind="storage-chest"):
    kw = {"bar": bar}
    if kind == "storage-chest":
        kw["request_filters"] = {"sections": [{"index": 1, "filters": [{"index": 1, "name": item, "quality": "normal", "comparator": "=", "count": 0}]}]}
    p.add(key, kind, x, y, **kw)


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
    for i, (want, need, rec) in enumerate(BENCHES):
        x, y = bench_at(i)
        c = part(f"bench{i}")
        b = bench(want, need, rec, hand=True, bar=BARS.get(i, 12))
        del b.ents["pole"]
        c.merge(b, x, y)
    P["auto"] = Cell()   # the same benches with their wires and constants, laid over them once combinators are known
    for i, (want, need, rec) in enumerate(BENCHES):
        x, y = bench_at(i)
        c = bench(want, need, rec, bar=BARS.get(i, 12))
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
    for n, y in enumerate((43, 45)):
        i.add(f"ci{n}", "fast-inserter", 13, y, W)
        chest(i, f"cc{n}", 14, y, "iron-plate", 6)
    i.poles((2, 58), (2, 66), (-1, 69), start=(0, 51))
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
    c, o, _ = smelter(4, "copper-ore", "copper-plate", linked=False)
    q.merge(c, -7, 14, "s_")
    q.poles((0, 13), start=(8, 11))
    q.copper("pole0,13", "s_pole")
    q.run("head", [(1, 14), (0, 14)])
    q.under("u", 0, 15, 2, 15, E)
    q.run("out", [(3, 15), (4, 15), (4, 23), (12, 23), (12, 35)])
    q.add("mp", M, 0, 26, again=True), q.poles((6, 26)), q.copper("mp", "pole6,26")
    q.add("ci", "fast-inserter", 5, 24, N)
    chest(q, "cc", 5, 25, "copper-plate", 8)
    r = part("copperore")
    c, o, _ = miner(3, "copper-ore", linked=False)
    r.merge(c, -40, 31, "m_")
    r.poles((-23, 21), (-31, 22), (-32, 30), start=(-15, 23))
    r.copper("pole-32,30", "m_pole")
    r.run("ore", [(-33, 31), (-33, 20), (1, 20), (1, 15)])
    # -- stone
    s = part("stone")
    s.poles((29, 11), (37, 8), (44, 4), (50, -2), (56, -8), (60, -9), start=(21, 13))
    s.add("r3", "roboport", 46, 0)
    s.add("d1", "electric-mining-drill", 61, -12, W), s.add("d2", "electric-mining-drill", 57, -12, E)
    chest(s, "c", 60, -11, "stone", 20)
    # -- science
    f = part("packs")
    c, o, _ = flower(6, linked=False)
    f.merge(c, 14, 36, "f_")
    f.add("tp", M, 11, 33, again=True), f.copper("tp", "f_p1")
    f.run("head", [(12, 36), (13, 36)])
    f.under("g", 13, 26, 9, 26, W)
    f.run("gb", [(8, 26), (8, 35)])
    b = part("labs")
    c, o, _ = labs(7, linked=False)
    b.merge(c, 1, 36, "l_")
    b.add("tp", M, 9, 35, again=True), b.copper("tp", "l_pole")
    b.run("head", [(8, 36)] * 1 + [(8, 36)], last=W)
    b.under("r", 13, 42, 9, 42, W), b.run("rb", [(8, 42), (8, 37)])
    b.add("rq", "requester-chest", 9, 44, request_filters={"sections": [{"index": 1, "filters": [
        {"index": 1, "name": "automation-science-pack", "quality": "normal", "comparator": "=", "count": 20}]}]})
    b.add("ri", "inserter", 9, 43, S)
    h = part("hearth")   # smelts the kit's ore, robots bring ore and coal
    h.poles((25, 21), (33, 21), start=(21, 17))
    for n, (x, yy) in enumerate(((22, 22), (30, 22), (22, 19), (30, 19))):
        h.add(f"a{n}", "stone-furnace", x, yy), h.add(f"b{n}", "stone-furnace", x + 5, yy)
        h.add(f"i{n}", "inserter", x + 2, yy, W), h.add(f"j{n}", "inserter", x + 4, yy, E)
        h.add(f"c{n}", "storage-chest", x + 3, yy)
    # -- the yolk: burner drills that drop into furnaces, taken away again
    y = part("yolk")
    y.poles((-15, 67), (-15, 75), (-7, 75), start=(-16, 60))
    for n, x in enumerate((-17, -14, -11, -8, -5)):
        y.add(f"c{n}", "passive-provider-chest", x, 76)
        y.add(f"i{n}", "inserter", x, 77, S), y.add(f"f{n}", "stone-furnace", x, 78), y.add(f"d{n}", "burner-mining-drill", x, 80, N)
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
