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
NEW = ("military", "production", "utility", "electromagnetic", "metallurgic")
def lab_side():
    """the 32 labs take four packs off their belts; the others come to a chest outside each outer lab, and a second hand between the labs passes them inward"""
    L = Lay("labs_side"); F = dict(use_filters=True, filters=[{"index": i + 1, "name": n + "-science-pack", "quality": "normal", "comparator": "="} for i, n in enumerate(NEW)])
    for k in range(8):
        x = -136 + 3 * k; free = x + 2
        for outer, hand, chest, frm in ((-6, -10, -11, "N"), (5, 9, 10, "S")):
            L.ins(x + 1, hand, frm, kind="fast-inserter"); L.ask(x + 1, chest, {n + "-science-pack": 6 for n in NEW}); L.ins(free, outer, frm, **F)
    L.put("roboport", -127, 12)
    off = cells_of("rg", "blue", "guard_home", "whiteway", "pad")
    print("clash", off & set(L.at)); st = [p for p in poles_of("rg") if p[1] < -112 and -12 < p[2] < 12]
    L.save(pole="medium-electric-pole", stand=st, off=off)
def yard2():
    """what the ship and the first camp on Fulgora are made of, a small store of each; the port west of both yards"""
    L = Lay("yard2"); st = "storage-chest"
    r4 = [("steel-chest", 60, None, 4), (st, 50, None, 4), ("active-provider-chest", 20, None, 3), ("requester-chest", 30, None, 3), ("passive-provider-chest", 30, None, 3), ("accumulator", 60, None, 4), ("roboport", 4, None, 1), ("concrete", 1, None, 1)][:7] + [("asteroid-collector", 4, None, 1)]
    r5 = [("boiler", 3, None, 1), ("steam-engine", 5, None, 1), ("cargo-bay", 6, None, 1), ("gun-turret", 60, None, 3), ("fast-inserter", 60, None, 4), ("medium-electric-pole", 150, None, 6), ("electric-mining-drill", 50, None, 3), ("solar-panel", 20, None, 2)]
    cells(L, -34, 117, r4); cells(L, -34, 126, r5); L.put("roboport", -39, 112); L.put("medium-electric-pole", -35, 114); L.put("roboport", 2, 120); L.put("medium-electric-pole", 0, 121); L.wire_poles(); dark(L); L.save()
def battery():
    """batteries off the acid pipe's second joint, fed and emptied by robots; and iron for the acid by a chest that asks"""
    L = Lay("battery"); L.put("pipe-to-ground", -15, 36, "S"); L.pipe((-15, 37), (-14, 37)); L.pipe((-14, 36), (-14, 36))
    L.put("chemical-plant", -14, 33, "S", recipe="battery"); L.ins(-11, 34, "E", kind="fast-inserter"); L.ask(-10, 34, {"iron-plate": 40, "copper-plate": 40})
    L.ins(-11, 33, "W", **limit("battery", 200)); L.put("passive-provider-chest", -10, 33); L.ask(-16, 59, {"iron-plate": 50}); L.ask(-9, 57, {"engine-unit": 20, "electronic-circuit": 40})
    off = cells_of("works", "bus3", "chem_all", "chem2", "bench", "port6") ; print("clash", off & set(L.at)); L.save(pole="medium-electric-pole", stand=[p for p in poles_of("chem_all") if p[1] == -8 and p[2] == 36], off=off)
if __name__ == "__main__":
    L = Lay("yard1")
    row1 = [("flying-robot-frame", 40, None, 3), ("logistic-robot", 40, None, 4), ("construction-robot", 30, None, 4), ("electric-furnace", 20, None, 2), ("productivity-module", 30, None, 3), ("rail", 200, None, 20), ("iron-stick", 200, None, 20), ("stone-wall", 100, None, 10)]
    row2 = [("piercing-rounds-magazine", 400, None, 6), ("grenade", 100, None, 6), ("military-science-pack", 200, None, 3), ("military-science-pack", 200, None, 3), ("utility-science-pack", 200, None, 2), ("utility-science-pack", 200, None, 2), ("production-science-pack", 200, None, 2), ("production-science-pack", 200, None, 2)]
    e1 = cells(L, -34, 90, row1); e2 = cells(L, -34, 99, row2); 
    row3 = [("space-platform-foundation", 500, None, 5)] * 3 + [("copper-cable", 800, None, 60)]
    cells(L, -34, 108, row3); L.put("roboport", 0, 94); L.put("medium-electric-pole", 0, 92)
    L.wire_poles(); dark(L); L.save(); show(L)
    from collections import Counter
    lab_side(); battery(); yard2()
    J = Lay("yardjoin")          # the yards' poles joined to the base's
    for p in ((8, 79), (6, 86), (0, 92), (-34, 113), (-35, 114)): J.put("medium-electric-pole", *p)
    J.wire_poles(); J.save()
