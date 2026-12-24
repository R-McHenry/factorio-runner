"""The first platform, for white science: everything stands round the hub (x -4..3, y -4..3) and passes through it; the hub's own count, on a red wire, is what
starts and stops each hand. (The way of working is the toolkit's own first platform's, spine/lantern.fk; this one is drawn anew.)"""
from lib import *
MED = "medium-electric-pole"
L = Lay("station"); W = []
def hand(x, y, d, item=None, count=None, short=None):
    kw = {}
    if item: kw.update(use_filters=True, filters=[{"index": 1, "name": item, "quality": "normal", "comparator": "="}])
    if count: kw.update(circuit_enabled=True, circuit_condition={"first_signal": {"type": "item", "name": count}, "comparator": "<", "constant": short})
    k = L.ins(x, y, d, **kw)
    if count: W.append(k)
    return k
for x, chunk, recipe, out in ((-4, "carbonic-asteroid-chunk", "carbonic-asteroid-crushing", "carbon"), (-1, "metallic-asteroid-chunk", "metallic-asteroid-crushing", "iron-ore"), (2, "oxide-asteroid-chunk", "oxide-asteroid-crushing", "ice")):
    L.put("crusher", x, -8, recipe=recipe); hand(x, -5, "S", chunk, out, 100); hand(x + 1, -5, "N")
for x in (-4, -1):
    L.put("assembling-machine-2", x, 5, recipe="space-science-pack"); hand(x, 4, "N", None, "space-science-pack", 1000); hand(x + 1, 4, "S")
L.put("electric-furnace", 2, 5); hand(2, 4, "N", "iron-ore", "iron-plate", 100); hand(3, 4, "S")
for x, y, d, chunk, n in ((5, -4, "E", "oxide-asteroid-chunk", 8), (5, 1, "E", "metallic-asteroid-chunk", 3), (-8, -4, "W", "carbonic-asteroid-chunk", 6), (-8, 1, "W", "oxide-asteroid-chunk", 8)):
    L.put("asteroid-collector", x, y, d, **{"chunk-filter": [chunk]}); hand(4 if d == "E" else -5, y + 1, d, chunk, chunk, n)
for x, y in ((-11, -8), (-8, -8), (5, -8), (8, -8), (-10, 5), (-7, 5), (6, 5), (9, 5), (-4, 8), (-1, 8), (2, 8), (-10, -11), (-7, -11)): L.put("solar-panel", x, y) if y > -11 else None
post = L.put(MED, -2, -5)
for x, y in ((1, -5), (4, -6), (-5, -6), (-2, 4), (1, 4), (4, 0), (-5, -1), (5, 5), (-5, 4), (-5, 8), (5, 8)): L.put(MED, x, y)
ch = [post] + sorted(W, key=lambda k: (L.e[k][2] > 0, L.e[k][1])); order = [ch.pop(0)]
while ch:                                                          # red wire from hand to hand, nearest next
    a = L.e[order[-1]]; b = min(ch, key=lambda k: min((L.e[k][1] - L.e[o][1]) ** 2 + (L.e[k][2] - L.e[o][2]) ** 2 for o in order))
    o = min(order, key=lambda o: (L.e[b][1] - L.e[o][1]) ** 2 + (L.e[b][2] - L.e[o][2]) ** 2); L.wire(o, b); order.append(b); ch.remove(b)
L.wire_poles(); dark(L); L.save(); show(L)
# the floor: what stands, the hub, and every hole a ring would close
F = set(L.at) | {(x, y) for x in range(-4, 4) for y in range(-4, 4)}
x0, y0, x1, y1 = min(c[0] for c in F) - 1, min(c[1] for c in F) - 1, max(c[0] for c in F) + 1, max(c[1] for c in F) + 1
sea = {(x0, y0)}; st = [(x0, y0)]
while st:
    x, y = st.pop()
    for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
        if x0 <= c[0] <= x1 and y0 <= c[1] <= y1 and c not in F and c not in sea: sea.add(c); st.append(c)
F = {(x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1) if (x, y) not in sea}
print("floor", len(F))
open("lua/station_floor.lua", "w").write("-- the station's floor as foundation ghosts, before its paste: ARGS surface=platform-N (make_station.py)\nlocal s, n = game.surfaces[ARGS.kv.surface], 0\nfor _, c in ipairs{"
    + ",".join("{%d,%d}" % c for c in sorted(F)) + "} do\n  if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name = 'tile-ghost', inner_name = 'space-platform-foundation', position = {c[1] + 0.5, c[2] + 0.5}, force = 'player'} n = n + 1 end\nend\nrcon.print(n .. ' floor ghosts')\n")
