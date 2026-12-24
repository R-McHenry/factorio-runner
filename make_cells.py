"""Cells served by robots alone: a chest that asks, a hand, an assembler, a hand held by a network count, a chest that offers. For after logistic-system."""
from lib import *
from make_boot import limit
import sys
def cells(L, x, y, items):
    """items: (recipe, limit, machine or None, crafts asked for at a time). Three wide each, a pole column after every second; gives the next free x"""
    L.put("medium-electric-pole", x, y + 1); L.put("medium-electric-pole", x, y + 5); x += 1
    for i, (r, n, m, k) in enumerate(items):
        m = m or "assembling-machine-2"; ing = {a['name']: a['amount'] for a in CAT.recipe(r)['ingredients']}
        L.put(m, x, y + 2, recipe=r); L.ins(x + 1, y + 1, "S", kind="fast-inserter", **limit(r, n)); L.put("passive-provider-chest", x + 1, y)
        L.ins(x + 1, y + 5, "S", kind="fast-inserter"); L.ask(x + 1, y + 6, {a: int(c * k) for a, c in ing.items()}); x += 3
        if i % 2 or i == len(items) - 1: L.put("medium-electric-pole", x, y + 1); L.put("medium-electric-pole", x, y + 5); x += 1
    return x
def labs(L, x, y, n):
    """n times four labs round one chest that asks for every pack; nine cells a time"""
    P = [a + "-science-pack" for a in ("automation", "logistic", "chemical", "space", "production", "utility")]
    for i in range(n):
        cx, cy = x + 4 + 9 * i, y + 4
        L.ask(cx, cy, {p: 6 for p in P})
        for dx, dy, frm in ((0, -1, "S"), (1, 0, "W"), (0, 1, "N"), (-1, 0, "E")):
            L.ins(cx + dx, cy + dy, frm, kind="fast-inserter"); L.put("lab", cx + 3 * dx - 1, cy + 3 * dy - 1)
        L.put("medium-electric-pole", cx - 2, cy - 2); L.put("medium-electric-pole", cx + 2, cy + 2)
    return x + 9 * n
if __name__ == "__main__":
    L = Lay("yard1")
    row1 = [("flying-robot-frame", 40, None, 3), ("logistic-robot", 40, None, 4), ("construction-robot", 20, None, 4), ("steel-chest", 30, None, 4), ("passive-provider-chest", 30, None, 6), ("requester-chest", 30, None, 6), ("electric-furnace", 20, None, 2), ("productivity-module", 30, None, 3)]
    row2 = [("rail", 200, None, 20), ("iron-stick", 200, None, 20), ("copper-cable", 1000, None, 100), ("low-density-structure", 100, None, 3), ("utility-science-pack", 300, None, 2), ("utility-science-pack", 300, None, 2), ("production-science-pack", 300, None, 2), ("production-science-pack", 300, None, 2)]
    labs(Q := Lay("labs2"), -34, 108, 4); labs(Q, -34, 117, 4); Q.wire_poles(); dark(Q); Q.save()
    e1 = cells(L, -34, 90, row1); e2 = cells(L, -34, 99, row2); L.put("roboport", 0, 94); L.put("medium-electric-pole", 0, 92)
    L.wire_poles(); dark(L); L.save(); show(L)
