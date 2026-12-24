"""Pieces used again and again: the hub (one requester, four machines round it), the burner pit, the coal pair."""
from fac import *
SIDES = {"E": ((1, 0), (3, 0), (3, 2), "S", (3, 3)), "S": ((0, 1), (0, 3), (-2, 3), "W", (-3, 3)), "W": ((-1, 0), (-3, 0), (-2, -2), "N", (-2, -3)), "N": ((0, -1), (0, -3), (2, -2), "E", (3, -2))}
def hub_core(l, cx, cy, **asks): l.add("requester-chest", cx, cy, request_filters=req(**asks)); l.pole(cx + 1, cy + 1)
def hub_side(l, cx, cy, side, recipe, limit=None, kind="assembling-machine-1", fast=False, chest="passive-provider-chest", eats=None):
    i, m, o, od, c = SIDES[side]
    l.ins(cx + i[0], cy + i[1], side, "fast-inserter" if fast else "inserter", **(filt(*eats) if eats else {}))
    l.add(kind, cx + m[0], cy + m[1], recipe=recipe)
    l.ins(cx + o[0], cy + o[1], od, "fast-inserter" if fast else "inserter", **(upto(recipe, limit) if limit else {})); l.add(chest, cx + c[0], cy + c[1])
def pit(l, cx, cy, ore):
    """Two burner drills over two furnaces, coal from the requester at cx,cy+1. Cells cx-3..cx+3, cy..cy+5."""
    F = load("coal", 6, 1)
    l.add("requester-chest", cx, cy + 1, request_filters=req(coal=12))
    for sx, a, b in ((-1, "W", "E"), (1, "E", "W")):
        dx = -2 if sx < 0 else 3
        l.add("burner-mining-drill", cx + dx, cy + 1, "S", **F); l.add("stone-furnace", cx + dx, cy + 3, **F)
        l.ins(cx + sx, cy + 1, a); l.ins(cx + sx, cy + 3, a); l.ins(cx + 2 * sx, cy + 4, "S"); l.add("storage-chest" if sx > 0 else "passive-provider-chest", cx + 2 * sx, cy + 5)
    l.ins(cx, cy + 2, "S"); l.add("transport-belt", cx, cy + 3, "S")
def coalpair(l, x, y):
    F = load("coal", 5, 1)
    l.add("burner-mining-drill", x + 1, y + 1, "S", **F); l.add("storage-chest", x + 1, y + 2); l.ins(x + 2, y + 2, "E")
    l.add("burner-mining-drill", x + 4, y + 3, "N", **F); l.add("storage-chest", x + 3, y + 1); l.ins(x + 2, y + 1, "W")
def pinwheel(l, cx, cy, coal=40, chest="storage-chest"):
    """Four burner drills round one chest."""
    F = load("coal", coal, 1); l.add(chest, cx, cy)
    l.add("burner-mining-drill", cx, cy - 1, "S", **F); l.add("burner-mining-drill", cx + 1, cy + 2, "N", **F)
    l.add("burner-mining-drill", cx - 1, cy + 1, "E", **F); l.add("burner-mining-drill", cx + 2, cy, "W", **F)
