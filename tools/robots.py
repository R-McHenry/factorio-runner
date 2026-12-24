"""The robot works, west of the wells: a second refinery (heavy oil), lubricant, acid, batteries, electric engines.
One requester feeds three machines. Light oil and gas go to a tank each: 25000 last for some 700 robots, and a refinery
that stands for want of room there would stop the lubricant, so nothing else is hung on them.
Frames and robots are then a matter of the mall (program.LAP). python robots.py prints the drawing.
"""
from cells import *
M = "medium-electric-pole"


def works(c=None):
    c = c or Cell()
    def pipes(*pts):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:] or pts):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            for i in range(max(abs(x1 - x0), abs(y1 - y0)) + 1):
                p = (x0 + dx * i, y0 + dy * i)
                if p not in c.taken:
                    c.add("p%d,%d" % p, "pipe", *p)
    c.add("ref", "oil-refinery", 1, -19, N, recipe="advanced-oil-processing")
    pipes((-7, -13), (2, -13), (2, -14))                       # water, from the reactor's pipe
    pipes((4, -14), (4, -12), (6, -12))                        # crude, from the wells
    c.add("heavy", "storage-tank", -3, -22, N), pipes((1, -20), (0, -20))
    c.add("light", "storage-tank", 3, -23, E), pipes((3, -20), (3, -20))
    c.add("gas", "storage-tank", 7, -20, N), pipes((5, -20), (6, -20))
    c.add("lube", "chemical-plant", -3, -18, N, recipe="lubricant"), pipes((-3, -19), (-1, -19))
    pipes((-1, -15), (-4, -15))
    c.add("eng", "assembling-machine-2", -7, -16, E, recipe="electric-engine-unit")
    c.add("acid", "chemical-plant", -3, -11, N, recipe="sulfuric-acid"), pipes((-3, -12), (-3, -12)), pipes((-1, -12), (-1, -12))
    pipes((-1, -8), (-3, -8), (-3, -6))
    c.add("bat", "chemical-plant", -6, -8, E, recipe="battery")
    want = {"sulfur": 10, "iron-plate": 20, "copper-plate": 10, "engine-unit": 4, "electronic-circuit": 8}
    c.add("q", "requester-chest", -5, -10, request_filters={"sections": [{"index": 1, "filters": [
        {"index": i + 1, "name": n, "quality": "normal", "comparator": "=", "count": k} for i, (n, k) in enumerate(want.items())]}]})
    c.add("qe", "long-handed-inserter", -5, -12, S)            # over the water
    c.add("qa", "inserter", -4, -10, W), c.add("qb", "inserter", -5, -9, N)
    c.add("bo", "inserter", -5, -5, N), c.add("bc", "passive-provider-chest", -5, -4, bar=2)
    c.add("eo", "long-handed-inserter", -7, -12, N), c.add("ec", "passive-provider-chest", -7, -10, bar=2)      # the robots reach no further north than -17
    for k, x, y in (("a", -4, -12), ("b", -6, -5), ("c", -5, -18), ("d", 0, -17), ("e", 3, -10)):
        c.add("pole" + k, M, x, y)
    c.copper("poleb", "polea", "polec", "poled"), c.copper("polea", "polee")
    return c


if __name__ == "__main__":
    c = works()
    for y in range(-24, -2):
        print(f"{y:4}", "".join(dict(zip(("pipe", M, "requester-chest", "passive-provider-chest", "inserter", "long-handed-inserter", "storage-tank", "chemical-plant", "oil-refinery", "assembling-machine-2"), "pEqcilTCRA"))[c.ents[c.taken[x, y]]["name"]] if (x, y) in c.taken else "." for x in range(-9, 12)))
    print(c.bill())
