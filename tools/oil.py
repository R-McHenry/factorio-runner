"""The oil organ over the three wells north of the kit: crude into one refinery, gas to plastic and sulfur."""
from cells import *
M = "medium-electric-pole"


def oil(c, what="all"):
    """what: the wells with their pipe, the works, or both; the wells come first, for crude in a pipe unlocks the works"""
    def pipes(pts):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            for i in range(max(abs(x1 - x0), abs(y1 - y0)) + 1):
                p = (x0 + dx * i, y0 + dy * i)
                if p not in c.taken:
                    c.add("pipe%d,%d" % p, "pipe", *p)
    def poles(pts):
        last = None
        for i, (x, y) in enumerate(pts):
            k = f"pole{x},{y}"
            if k not in c.ents:
                c.add(k, M, x, y, **({"again": True} if i == 0 and hasattr(c, "shared") else {}))
            if last:
                c.copper(last, k)
            last = k
    if what in ("all", "wells"):
        for i, x in enumerate((5, 10, 15)):
            c.add(f"jack{i}", "pumpjack", x, -11, N)
        pipes([(7, -12), (17, -12)])
        poles([(11, 10), (11, 2), (11, -6), (13, -10), (13, -14)]), poles([(11, -6), (8, -10)])
    if what == "wells":
        return c
    c.add("refinery", "oil-refinery", 14, -17, N, recipe="basic-oil-processing")
    pipes([(18, -18), (29, -18)])
    c.add("plastic", "chemical-plant", 24, -21, S, recipe="plastic-bar")
    c.add("sulfur", "chemical-plant", 29, -21, S, recipe="sulfur")
    pipes([(-7, -25), (32, -25), (32, -18), (31, -18)])
    c.add("coal", "requester-chest", 24, -23, request_filters={"sections": [{"index": 1, "filters": [
        {"index": 1, "name": "coal", "quality": "normal", "comparator": "=", "count": 20}]}]})
    c.add("coali", "inserter", 24, -22, N)
    for k, x, item in (("pl", 26, "plastic-bar"), ("su", 29, "sulfur")):
        c.add(k + "i", "inserter", x, -22, S)
        # the kit has ten storage chests and no way to more before blue packs: sulfur leaves through a passive one
        c.add(k + "c", "storage-chest" if k == "pl" else "passive-provider-chest", x, -23, bar=4, **({"request_filters": {"sections": [{"index": 1, "filters": [
            {"index": 1, "name": item, "quality": "normal", "comparator": "=", "count": 0}]}]}} if k == "pl" else {}))
    poles([(13, -14), (21, -15), (27, -20)])
    return c
