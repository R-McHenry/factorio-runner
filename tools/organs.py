"""The organs: cells that grow at their tip. Each function gives (Cell, own deployer tile, step).

The rule is one and the same: a tip copies itself when what it eats piles up at the tip and what it makes does not.
A miner eats ground: it copies itself while the next box holds ore and its own belt still moves.
"""
from cells import *

L = 7


def brain(c, spots, page, step, conds, reads=(), scan=None, pole="pole"):
    """deployer, constant, decider (2 tiles, southwards) and perhaps a scanner, wired: green is the cell's own thought,
    red runs from pole to pole along the whole organ and hands the genome down"""
    c.add("dep", "blueprint-deployer", *spots["dep"])
    c.add("say", "constant-combinator", *spots["say"], **constant(dict(X=step[0], Y=step[1], P=page, C=1)))
    c.add("if", "decider-combinator", *spots["if"], spots.get("ifd", S), **decider(conds))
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
        c.add(f"b{i}", "transport-belt", X(i), 0, d, **(READ if i == 0 else {}))
    for i, a in enumerate((1, 4)):
        x = a if s < 0 else -a - 2
        c.add(f"n{i}", "electric-mining-drill", x, -3, S)
        c.add(f"s{i}", "electric-mining-drill", x, 1, N)
    c.add("pole", "medium-electric-pole", 0, -1)
    box = (-L, -4, L, 8) if s < 0 else (1, -4, L, 8)
    brain(c, dict(dep=(0, -2), say=(0, -3), **{"if": (0, 1)}, eye=(0, 3)), page, (s * L, 0),
          [(ore, ">", least), ("G", "=", 0)], scan=None)
    # the eye stands at 0,3: the box it looks at is the next cell's ground; its own ghosts are watched too
    c.add("eye", "area-scanner", 0, 3, **scanner(-L if s < 0 else 1, -6, L, 7))
    c.green("if", "eye")
    if linked:
        link(c, "pole", -s * L, 0)
    return c, (0, -2), (s * L, 0)


def smelter(page, ore, plate, fuel="coal", tip=-1, linked=True, furnace="stone-furnace", pile=4):
    """Feed belt y=0 running to the tip (ore one lane, fuel the other), plate belt y=1 running home.
    Furnaces at y -3..-2 and 3..4, arms between; the brain's column is the tip end of the cell."""
    c = Cell()
    s = tip
    X = (lambda x: x) if s < 0 else (lambda x: -x)
    out, home = (W, E) if s < 0 else (E, W)
    for i in range(7):
        c.add(f"f{i}", "transport-belt", X(i), 0, out, **(READ if i == 0 else {}))
        c.add(f"p{i}", "transport-belt", X(i), 1, home, **(READ if i == 1 else {}))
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
    brain(c, dict(dep=(0, -2), say=(0, -3), **{"if": (0, 2)}), page, (s * L, 0),
          [(ore, ">=", pile), (fuel, ">=", pile), (plate, "<", 7)], reads=("f0", "p1"))
    if linked:
        link(c, "pole", -s * L, 0)
    return c, (0, -2), (s * L, 0)
