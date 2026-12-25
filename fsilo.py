"""fsilo.py: a rocket silo for Fulgora out of what its sorter keeps. West shore: heavy oil -> lubricant -> two electric-engine benches, with a port of their own; inside the sorter's ring four benches (engines x2, pipes, the silo itself);
a recycler that breaks spare processing units into green circuits. Every machine and hand answers to the store's count of what it makes. Then the silo at (-45,-84), where the landing pad stood."""
import json
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
Q = lambda k: "request_filters=" + J({"sections": [{"index": 1, "filters": [{"index": i + 1, "name": n, "count": c, "comparator": "=", "quality": "normal"} for i, (n, c) in enumerate(k.items())]}]})
G = lambda i, n, op="<": "connect_to_logistic_network=true logistic_condition=" + J({"first_signal": {"type": "item", "name": i}, "comparator": op, "constant": n})
class S:
    def __init__(s, name): s.name, s.L, s.n = name, [f"fkp 3 {name}"], 0
    def e(s, name, x, y, rest=""): s.L.append(f"e w/{s.name}{s.n} {name} {x},{y} {rest}".rstrip()); s.n += 1; return f"w/{s.name}{s.n - 1}"
    def w(s, a, b): s.L.append(f"w {len(s.L)} copper {a} {b}")
    def write(s): open(f"out/{s.name}.fkp", "w").write("\n".join(s.L) + "\n"); print(s.name, s.n)
a = S("flube")
p0 = a.e("medium-electric-pole", -66, -102); p1 = a.e("medium-electric-pole", -70, -100); p2 = a.e("medium-electric-pole", -67, -92); a.w(p0, p1); a.w(p1, p2)
a.e("roboport", -63, -108)
a.e("offshore-pump", -74, -98, "W")
for y in (-99, -98, -97): a.e("pipe", -73, y)
a.e("chemical-plant", -71, -98, "W recipe=lubricant " + G("electric-engine-unit", 200))
for y in (-99, -98, -97, -96): a.e("pipe", -69, y)
for x in range(-68, -64): a.e("pipe", x, -96)
for x, hi, ho in ((-69, -69, -68), (-65, -66, -64)):
    g = G("electric-engine-unit", 200)
    a.e("assembling-machine-2", x, -94, "N recipe=electric-engine-unit " + g)
    a.e("fast-inserter", hi, -92, "S " + g); a.e("requester-chest", hi, -91, Q({"engine-unit": 20, "electronic-circuit": 40}))
    a.e("inserter", ho, -92, "N " + g); a.e("storage-chest", ho, -91)
a.write()
b = S("fshop")
for x, r, n, q in ((-49, "engine-unit", 60, {"steel-plate": 30, "iron-gear-wheel": 30, "pipe": 60}), (-43, "engine-unit", 60, {"steel-plate": 30, "iron-gear-wheel": 30, "pipe": 60}), (-37, "pipe", 200, {"iron-plate": 100}),
                   (-31, "rocket-silo", 1, {"steel-plate": 1000, "processing-unit": 200, "electric-engine-unit": 200, "pipe": 100, "concrete": 1000})):
    g = G(r, n)
    b.e("requester-chest", x, -103, Q(q)); b.e("fast-inserter", x, -102, "N " + g); b.e("assembling-machine-2", x, -100, f"recipe={r} " + g); b.e("fast-inserter", x, -98, "N " + g); b.e("storage-chest", x, -97)
b.write()
c = S("fcirc")          # processing units broken into green circuits
g = G("electronic-circuit", 600)
c.e("requester-chest", -53, -99, Q({"processing-unit": 20})); c.e("fast-inserter", -53, -100, "S " + g)
c.write()
d = S("frfuel")         # light oil under the ring to the third bench, which turns from pipes to rocket fuel (lua/frf.lua does the turning)
d.e("pipe-to-ground", -40, -111, "N"); d.e("pipe-to-ground", -40, -102, "S"); d.e("pipe", -40, -101); d.e("pipe", -39, -101); d.e("pipe", -39, -100)
d.write()
z = S("fsilo"); z.e("rocket-silo", -45, -84); z.write()
h = S("fsilo_feed")     # two chests and hands east of the silo; the hands work while more than 200 blue chips lie in the store (they first read the EM packs, and stopped when the last had flown)
for y in (-87, -82):
    h.e("fast-inserter", -40, y, "E " + G("processing-unit", 200, ">")); h.e("requester-chest", -39, y, Q({"processing-unit": 50, "low-density-structure": 50, "rocket-fuel": 50} if y == -87 else {"rocket-fuel": 40, "low-density-structure": 20, "processing-unit": 20}))
h.write()
q = S("fsolid")         # a second sorting hand, so that batteries (packs) and solid fuel (rockets) no longer share one
q.e("inserter", -56, -93, "N use_filters=true filters=" + J([{"index": 1, "name": "solid-fuel", "quality": "normal", "comparator": "="}]) + " " + G("solid-fuel", 1500)); q.e("passive-provider-chest", -56, -92); q.write()
