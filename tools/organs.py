"""The organs: cells that grow at their tip. Each function gives (Cell, own deployer tile, step).

The rule is one and the same: a tip copies itself when what it eats piles up at the tip and what it makes does not.
A miner eats ground: it copies itself while the next box holds ore and its own belt still moves.
"""
from cells import *

L = 7


def brain(c, spots, page, step, conds, reads=(), scan=None, pole="pole", patience=0):
    """deployer, constant, decider (2 tiles, southwards) and perhaps a scanner, wired: green is the cell's own thought,
    red runs from pole to pole along the whole organ and hands the genome down"""
    c.add("dep", "blueprint-deployer", *spots["dep"])
    c.add("say", "constant-combinator", *spots["say"], **constant(dict(X=step[0], Y=step[1], P=page, C=1, **({"D": patience} if patience else {}))))
    c.add("if", "decider-combinator", *spots["if"], spots.get("ifd", S), **decider(conds, count=patience > 0))
    c.green("dep", "say", "if", *reads)
    c.wire("if", OGREEN, "dep", GREEN)
    if scan:
        c.add("eye", "area-scanner", *spots["eye"], **scanner(*scan))
        c.green("if", "eye")
    c.red("dep", pole)


def link(c, pole, dx, dy, name="medium-electric-pole"):
    """the pole of the cell before, drawn again: laid over the standing one it only gives the wires"""
    e = c.ents[pole]
    c.add("before", name, e["x"] + dx, e["y"] + dy)
    c.red(pole, "before")
    c.copper(pole, "before")


def miner(page, ore, tip=-1, flow=None, least=4000, linked=True, belt_full=7):
    """Row of drills on both sides of a belt; belt at y=0, drills y -3..-1 and 1..3; grows to -x (tip=-1) or +x.
    x 0 is the brain's column at the tip side for tip=-1; the drills stand on 1..6."""
    c = Cell()
    s = tip
    col = 0
    d = E if s < 0 else W
    X = (lambda x: x) if s < 0 else (lambda x: -x)
    order = [X(6 - i) for i in range(7)] if s < 0 else [X(6 - i) for i in range(7)]
    for i in range(7):
        c.add(f"b{i}", "transport-belt", X(i), 0, d, **(READ if i == 3 else {}))
    for i, a in enumerate((1, 4)):
        x = a if s < 0 else -a - 2
        c.add(f"n{i}", "electric-mining-drill", x, -3, S)
        c.add(f"s{i}", "electric-mining-drill", x, 1, N)
    c.add("pole", "medium-electric-pole", 0, -1)
    box = (-L, -4, L, 8) if s < 0 else (1, -4, L, 8)
    brain(c, dict(dep=(0, -2), say=(0, -3), **{"if": (0, 1)}, eye=(0, 3)), page, (s * L, 0),
          [(ore, ">", least, "green"), ("G", "=", 0), (ore, "<", belt_full, "red")], scan=None)
    c.red("if", "b3")   # the ore on the belt comes in on the decider's red side, the ore in the ground on its green
    # the eye stands at 0,3: the box it looks at is the next cell's ground; its own ghosts are watched too
    c.add("eye", "area-scanner", 0, 3, **scanner(-L if s < 0 else 1, -6, L, 7, 6))
    c.green("if", "eye")
    if linked:
        link(c, "pole", -s * L, 0)
    return c, (0, -2), (s * L, 0)


COPPER = 6     # the probe of the first cell must not fall on the kit's solar panels (it did, and copper never grew); the second cell's does, on its accumulators
STEEL = (-7, -7)       # the same: the first cell saw a belt of the home and never grew. This tile is free until a second cell stands


def smelter(page, ore, plate, fuel="coal", tip=-1, linked=True, furnace="stone-furnace", pile=4, most=4, probe=None):
    """Feed belt y=0 running to the tip (ore one lane, fuel the other), plate belt y=1 running home.
    Furnaces at y -3..-2 and 3..4, arms between; the brain's column is the tip end of the cell."""
    c = Cell()
    s = tip
    X = (lambda x: x) if s < 0 else (lambda x: -x)
    out, home = (W, E) if s < 0 else (E, W)
    for i in range(7):
        c.add(f"f{i}", "transport-belt", X(i), 0, out, **(READ if i == 0 else {}))
        c.add(f"p{i}", "transport-belt", X(i), 1, home, **(READ if i in (1, 6) else {}))
    for i, a in enumerate((1, 3, 5)):
        x = a if s < 0 else -a - 1
        c.add(f"fn{i}", furnace, x, -3)
        c.add(f"fs{i}", furnace, x, 3)
        # an inserter's direction is where it picks up
        c.add(f"in{i}", "inserter", x, -1, S)              # feed -> north furnace
        c.add(f"on{i}", "long-handed-inserter", x + 1, -1, N)   # north furnace -> plates
        c.add(f"os{i}", "inserter", x, 2, S)               # south furnace -> plates
        c.add(f"is{i}", "long-handed-inserter", x + 1, 2, N)    # feed -> south furnace
    c.add("pole", "medium-electric-pole", 0, -1)
    brain(c, dict(dep=(0, -2), say=(0, -3), eye=(0, 4), **{"if": (0, 2)}), page, (s * L, 0),
          [("G", "=", 0), (ore, ">=", pile), (fuel, ">=", pile), (plate, "<", 4), ("A", "=", 0)], reads=("f0", "p6"),
          # a lane carries 7.5 a second, 24 stone furnaces: with `most` - 1 cells behind it a tip is the last
          scan=(0 if s < 0 else -6, -7, 7, 8, 1, probe or (-s * L * (most - 1), -4)), patience=1800)
    if linked:
        # the parent's plates: where they stand still, a new cell's own empty belt must not say "more"
        c.add("theirs", "transport-belt", X(1) - s * L, 1, home, **READ)
        c.green("if", "theirs")
        link(c, "pole", -s * L, 0)
    return c, (0, -2), (s * L, 0)


def second(organ, page, better, probe):
    """the next generation of a cell: the same drawing with better machines, and the rule *if a cell stands behind me, lay
    my page on it* (signal-U: over what stands). A wave that ends at the last cell. organ: what a cell function gives;
    probe: a tile of the cell behind, seen from the eye"""
    c, o, step = organ
    u = Cell()
    for k, e in c.ents.items():
        u.add(k, better.get(e["name"], e["name"]), e["x"], e["y"], e["d"], **e["kw"])
    u.wires = list(c.wires)
    u.ents["say"]["kw"] = constant(dict(X=step[0], Y=step[1], P=page, C=1, D=300, U=1))
    u.ents["if"]["kw"] = decider([("A", ">", 0), ("G", "=", 0)], count=True)
    f = {q["index"]: q for q in u.ents["eye"]["kw"]["control_behavior"]["sections"]["sections"][0]["filters"]}
    box = {q["name"][-1]: q["count"] for q in f.values()}
    u.ents["eye"]["kw"] = scanner(box["X"], box["Y"], box["W"], box["H"], box.get("M", 0), probe)
    return u, o, step


def flower2(page, linked=True):
    return second(flower(page, linked), page, {"assembling-machine-1": "assembling-machine-2"}, (12, -4))


def filt(*items):
    return {"use_filters": True, "filters": [{"index": i + 1, "name": n, "quality": "normal", "comparator": "="} for i, n in enumerate(items)]}


def flower(page, linked=True, am="assembling-machine-1", length=15):
    """Red and green packs from one belt of iron | copper, seven machines handing on by arms. Grows to +x.
    Feed y=0 (east), green packs go home on y=-10, red on y=6. Six red, five green a minute with assembler 1."""
    c = Cell()
    P = "iron-plate"
    for i in range(length):
        if i == 9:
            c.add("u9", "underground-belt", 9, 0, E, type="input")
        elif i == 13:
            c.add("u13", "underground-belt", 13, 0, E, type="output")
        elif not 9 < i < 13:
            c.add(f"f{i}", "transport-belt", i, 0, E, **(READ if i == length - 1 else {}))
        c.add(f"go{i}", "transport-belt", i, -10, W, **(READ if i == 10 else {}))
        c.add(f"ro{i}", "transport-belt", i, 6, W, **(READ if i == 5 else {}))
    for k, r, x, y in (("W", "copper-cable", 0, -4), ("C", "electronic-circuit", 4, -4), ("I", "inserter", 8, -4),
                       ("B", "transport-belt", 12, -4), ("S", "logistic-science-pack", 10, -8),
                       ("G", "iron-gear-wheel", 10, 2), ("R", "automation-science-pack", 5, 2)):
        c.add(k, am, x, y, recipe=r)
    for k, x, y, d in (("w1", 1, -1, S), ("w2", 3, -3, W), ("c1", 5, -1, S), ("c2", 7, -3, W), ("i1", 8, -1, S),
                       ("b1", 14, -1, S), ("s1", 10, -5, S), ("s2", 12, -5, S), ("s3", 11, -9, S),
                       ("r1", 6, 1, N), ("r3", 6, 5, N), ("g2", 9, 3, W)):
        c.add(k, "inserter", x, y, d)
    c.add("g1", "inserter", 8, 1, N, **filt(P))
    c.add("t0", "transport-belt", 8, 2, S)
    c.add("t1", "transport-belt", 8, 3, S)
    for k, x, y, d in (("gi", 10, 0, S), ("gb", 12, 0, S), ("gr", 8, 4, E)):
        c.add(k, "long-handed-inserter", x, y, d)
    M = "medium-electric-pole"
    c.add("p1", M, 4, -1), c.add("pole", M, 11, -1), c.add("p3", M, 9, -6), c.add("p4", M, 9, 5)
    c.copper("p1", "pole", "p3"), c.copper("pole", "p4")
    A = [("iron-plate", ">=", 4), ("copper-plate", ">=", 4)]
    brain(c, dict(dep=(14, 1), say=(14, 2), eye=(14, 3), **{"if": (13, 1)}), page, (length, 0),
          A + [("G", "=", 0), ("logistic-science-pack", "<", 4), ("A", "=", 0)] + [("or",) + A[0], A[1], ("G", "=", 0), ("automation-science-pack", "<", 4), ("A", "=", 0)],
          reads=(f"f{length-1}",), scan=(-14, -13, 15, 17, 0, (-5 * length, -3)), patience=1800)   # six cells: the reach of the eastern port
    c.green("if", "pole", "p3", "go10")
    c.green("pole", "p4", "ro5")
    if linked:
        e = c.ents["pole"]
        c.add("before", M, e["x"] - length, e["y"])
        c.red("pole", "p1", "before")   # fifteen tiles are too far for one wire
        c.copper("p1", "before")
    return c, (14, 1), (length, 0)


def labs(page, linked=True, fast=False):
    """Four labs a cell on a belt of red | green (y=0, west), growing to -x while packs pile up at the tip."""
    c = Cell()
    for i in range(7):
        c.add(f"f{i}", "transport-belt", i, 0, W, **(READ if i == 0 else {}))
    for i, x in enumerate((1, 4)):
        c.add(f"ln{i}", "lab", x, -4)
        c.add(f"ls{i}", "lab", x, 2)
        c.add(f"in{i}", "inserter", x + 1, -1, S)
        c.add(f"is{i}", "inserter", x + 1, 1, N)
    c.add("pole", "medium-electric-pole", 0, -1)
    brain(c, dict(dep=(0, -2), say=(0, -3), eye=(0, 3), **{"if": (0, 1)}), page, (-L, 0),
          [("G", "=", 0), ("automation-science-pack", ">=", 4), ("logistic-science-pack", ">=", 4)], reads=("f0",), scan=(0, -7, 7, 9, 0), patience=1800)
    if linked:
        link(c, "pole", L, 0)
    return c, (0, -2), (-L, 0)


def stock_below(item, n):
    """a hand that works only while the robots' stock holds less than n: no wire needed"""
    return {"control_behavior": {"connect_to_logistic_network": True, "logistic_condition": {
        "first_signal": {"name": item}, "comparator": "<", "constant": n}}}


def bench(want, need, recipe=None, am="assembling-machine-1", hand=False, bar=12, limit=None):
    """A mall bench, 5 by 3, vanilla: the assembler takes its recipe off the wires: `want` (green, its own constant)
    less what the network holds (red, from pole to pole). It holds on to a recipe until that is met."""
    c = Cell()
    c.add("rq", "requester-chest", 0, 0, request_filters={"sections": [{"index": 1, "filters": [
        {"index": i + 1, "name": n, "quality": "normal", "comparator": "=", "count": k} for i, (n, k) in enumerate(need.items())]}]})
    c.add("in", "fast-inserter", 1, 0, W)
    if hand:   # before there are combinators: the recipe is set by hand
        c.add("am", am, 2, 0, recipe=recipe)
    else:
        c.add("am", am, 2, 0, control_behavior={"set_recipe": True})
    c.add("out", "inserter", 1, 2, E, **(stock_below(*limit) if limit else {}))
    c.add("pr", "passive-provider-chest", 0, 2, bar=bar)
    c.add("pole", "medium-electric-pole", 1, 1)
    if not hand:
        c.add("want", "constant-combinator", 0, 1, **constant(want))
        c.green("want", "am")
        c.red("pole", "am")
    return c


def wafer(am="assembling-machine-1"):
    """Circuits from a belt of iron | copper (y=0, east), out on y=1 (west): two pairs of cable and circuit machines,
    three arms between them. About 1.6 a second. 8 long; stands at the head of a line, does not grow."""
    c = Cell()
    for i in range(8):
        c.add(f"f{i}", "transport-belt", i, 0, E), c.add(f"p{i}", "transport-belt", i, 1, W)
    for k, y in (("n", -4), ("s", 3)):
        c.add(k + "w", am, 0, y, recipe="copper-cable"), c.add(k + "c", am, 4, y, recipe="electronic-circuit")
        for j in range(3):
            c.add(f"{k}h{j}", "inserter", 3, y + j, W)
    for k, x in (("a", 0), ("b", 1), ("i", 4)):
        c.add("n" + k, "inserter", x, -1, S)
    c.add("no", "long-handed-inserter", 5, -1, N)
    for k, x in (("a", 0), ("b", 1), ("i", 4)):
        c.add("s" + k, "long-handed-inserter", x, 2, N)
    c.add("so", "inserter", 5, 2, S)
    c.add("pa", "medium-electric-pole", 3, -1), c.add("pole", "medium-electric-pole", 3, 2)
    c.copper("pa", "pole")
    return c


def genome(program=()):
    """the book: every cell carries all of it, its constant says which page it lays. Pages 1 to 8 are cells;
    `program` adds the pages of the meristem (program.py), each laid once."""
    pages = [miner(1, "iron-ore"), smelter(2, "iron-ore", "iron-plate"), miner(3, "copper-ore"),
             smelter(4, "copper-ore", "copper-plate", most=COPPER), miner(5, "coal", tip=1), flower(6), labs(7), smelter(8, "iron-plate", "steel-plate", tip=1, probe=STEEL)]
    names = ["iron row", "iron smelter", "copper row", "copper smelter", "coal row", "packs", "labs", "steel"]
    import territory
    return book([c.page(n, o) for n, (c, o, _) in zip(names, pages)] + [territory.cell().page("territory")] + list(program))
