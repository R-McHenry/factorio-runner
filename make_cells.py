"""Cells served by robots alone: a chest that asks, a hand, an assembler, a hand held by a network count, a chest that offers. For after logistic-system."""
from lib import *
from make_boot import limit
import sys
def cells(L, x, y, items):
    """items: (recipe, limit, machine or None, crafts asked for at a time). Three wide each, a pole column after every second; gives the next free x"""
    L.put("medium-electric-pole", x, y + 1); L.put("medium-electric-pole", x, y + 5); x += 1
    for i, (r, n, m, k) in enumerate(items):
        m = m or "assembling-machine-2"; ing = {a.name: a.amount for a in CAT.recipe(r).ingredients} if hasattr(CAT.recipe(r), "ingredients") else {}
        L.put(m, x, y + 2, recipe=r); L.ins(x + 1, y + 1, "S", kind="fast-inserter", **limit(r, n)); L.put("passive-provider-chest", x + 1, y)
        L.ins(x + 1, y + 5, "S", kind="fast-inserter"); L.ask(x + 1, y + 6, {a: int(c * k) for a, c in ing.items()}); x += 3
        if i % 2 or i == len(items) - 1: L.put("medium-electric-pole", x, y + 1); L.put("medium-electric-pole", x, y + 5); x += 1
    return x
if __name__ == "__main__": print(CAT.recipe("advanced-circuit"))
