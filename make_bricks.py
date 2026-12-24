"""Bricks beside the stone column (x -1, with the coal column at x -2): a hand for stone, a long one for coal, eight furnaces."""
from lib import *
from make_boot import limit
L = Lay("bricks")
for y in (-66, -64, -62, -59, -57, -55, -52, -50):
    L.ins(0, y, "W"); L.ins(0, y + 1, "W", kind="long-handed-inserter", use_filters=True, filters=[{"index": 1, "name": "coal", "quality": "normal", "comparator": "="}])
    L.put("stone-furnace", 1, y); L.ins(3, y, "W", **limit("stone-brick", 800)); L.put("passive-provider-chest", 4, y)
off = cells_of("line_north", "guard_home", "guard4", "line_iron", "smelt_i0", "taps", "taps_coal", "smelt_i1"); print("clash", off & set(L.at))
L.save(pole="medium-electric-pole", stand=[p for p in poles_of("smelt_i0", "taps", "line_north") if -1 < p[1] < 8 and -70 < p[2] < -40], off=off); show(L)
M = Lay("mark"); M.put("burner-mining-drill", 24, -16); M.save()
