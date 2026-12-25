"""The second tiny island: 48 by 60 tiles of Fulgora with a vault in the middle and 47 million scrap in crumbs. Three big drills drop into three recyclers, they drop onto a belt ring, hands take out
what is wanted and four recyclers eat whatever goes round. Solid fuel and ice out of the scrap make the steam. Writes out/scrap*.fkp."""
from make_vita import *
ROWS = [(int(l.split()[0]), l[6:] if len(l.split()[0]) < 6 else l) for l in open(os.path.join(HERE, "map", "fulgora_isle.txt")) if l.strip()[:1] == "-" and l.split()[0].lstrip("-").isdigit()]
MAP = {}
for y, l in ROWS:
    body = l.rstrip("\n"); body = body[len(body) - 65:]
    for k, c in enumerate(body): MAP[(-84 + k, y)] = c
SEA = frozenset(p for p, c in MAP.items() if c in "~-c"); KEEP = frozenset(p for p, c in MAP.items() if c == "?"); SCRAP = {p for p, c in MAP.items() if c == "S"}
def free(x0, y0, x1, y1): return all(MAP.get((x, y), "~") not in "~-c?" for x in range(x0, x1 + 1) for y in range(y0, y1 + 1))
if __name__ == "__main__" and len(sys.argv) > 1:
    best = []
    for y0 in range(-126, -74):
        for x0 in range(-72, -36):
            if free(x0 - 1, y0 - 10, x0 + 18, y0 + 7):
                n = [sum((x, y) in SCRAP for x in range(x0 + 3 + 5 * k - 6, x0 + 3 + 5 * k + 7) for y in range(y0 - 7 - 6, y0 - 7 + 7)) for k in range(3)]; best.append((min(n), sum(n), x0, y0, n))
    print(sorted(best)[-12:]); sys.exit()
X0, Y0, L = -66, -110, 18
only_ = lambda i: "use_filters=true filters=" + js([{"index": 1, "name": i, "quality": "normal", "comparator": "="}])
ring = Draw("g_"); core = Draw("h_"); works = Draw("j_")
for k in range(3):
    x = X0 + 3 + 5 * k; ring.put("r", "big-mining-drill", x, Y0 - 7, "S", "resource=scrap"); ring.put("r", "recycler", x - 1, Y0 - 3, "S", "recipe=scrap-recycling")
for x in range(X0, X0 + L - 1): ring.put("r", "transport-belt", x, Y0, "E"); ring.put("r", "transport-belt", x + 1, Y0 + 1, "W")
ring.put("r", "transport-belt", X0 + L - 1, Y0, "S"); ring.put("r", "transport-belt", X0, Y0 + 1, "N")
# An eater gives back through a chest and a hand, which lays on the far, inner lane. New scrap falls on the outer lane only. (First drawn with a belt stub onto the outer lane: that lane filled, no eater could
# empty itself, and all stood still with 160 pieces on the ring.)
B = (X0 + 3, X0 + 7, X0 + 11, X0 + 15)
for x in B: ring.put("r", "recycler", x, Y0 + 6, "N"); ring.put("r", "passive-provider-chest", x - 1, Y0 + 3); ring.put("r", "inserter", x - 1, Y0 + 2, "S"); ring.put("r", "long-handed-inserter", x, Y0 + 3, "N")
top = [x for x in range(X0 + 1, X0 + L - 1) if all(x not in (X0 + 2 + 5 * k, X0 + 3 + 5 * k) for k in range(3))]; low = [x for x in range(X0 + 1, X0 + L - 1) if all(x not in (b - 1, b) for b in B)]
want_top = ["holmium-ore", "ice", "solid-fuel", "holmium-ore", "ice", "solid-fuel", "holmium-ore", "stone", "battery"]; want_low = ["holmium-ore", "ice", "concrete", "processing-unit", "electronic-circuit", "steel-plate", "iron-plate", "solid-fuel"]
for x, i in zip(top, want_top): ring.put("r", "inserter", x, Y0 - 1, "S", only_(i)); ring.put("r", "passive-provider-chest", x, Y0 - 2)
for x, i in zip(low, want_low): ring.put("r", "inserter", x, Y0 + 2, "N", only_(i)); ring.put("r", "passive-provider-chest", x, Y0 + 3)
ask = lambda x, y, **k: core.put("c", "requester-chest", x, y, attrs=asks_attr({n.replace("_", "-"): c for n, c in k.items()})); H = lambda x, y, f, a="": core.put("c", "inserter", x, y, f, a)
ask(-44, -90, ice=50); H(-43, -90, "W"); ask(-34, -88, solid_fuel=40, rocket_fuel=10); H(-34, -89, "S")
works.put("w", "requester-chest", -44, -97, attrs=asks_attr({"holmium-ore": 40, "stone": 20})); works.put("w", "inserter", -43, -97, "W"); works.put("w", "inserter", -39, -102, "W"); works.put("w", "passive-provider-chest", -38, -102)
for x in (-31, -29, -26, -24):
    for y in range(-102, -91, 2): core.put("c", "accumulator", x, y)
for x, y in ((-69, -112), (-48, -119), (-69, -100), (-32, -105), (-29, -86), (-50, -106)): core.put("c", "lightning-rod", x, y)
core.put("c", "roboport", -51, -98); core.put("c", "roboport", -53, -90); core.put("c", "inserter", -56, -90, "W", "use_filters=true filters=" + js([{"index": 1, "name": "logistic-robot", "quality": "normal", "comparator": "="}, {"index": 2, "name": "construction-robot", "quality": "normal", "comparator": "="}])); core.put("c", "storage-chest", -48, -90); core.put("c", "storage-chest", -48, -89)
PAD = Draw("gp_"); PAD.put("p", "cargo-landing-pad", -60, -88, attrs=asks_attr({"roboport": 1, "logistic-robot": 15, "construction-robot": 10, "concrete": 60, "steel-plate": 60, "iron-gear-wheel": 150, "processing-unit": 36, "substation": 7, "inserter": 36,
    "passive-provider-chest": 22, "big-mining-drill": 3, "requester-chest": 6, "storage-chest": 2, "transport-belt": 42, "chemical-plant": 2, "assembling-machine-2": 5, "boiler": 1, "steam-engine": 2, "pipe": 25, "pipe-to-ground": 8, "solar-panel": 4, "rocket-fuel": 10,
    "lightning-rod": 6, "accumulator": 24, "ice": 80}))
hub(works, "w", -42, -81, {"steel-plate": 40, "iron-gear-wheel": 80, "processing-unit": 12, "concrete": 40}); arm(works, "w", -42, -81, "E", "recycler", 6, machine="assembling-machine-2")
for x in range(-66, -52, 4): core.put("s", "solar-panel", x, -83 + 0)
if __name__ == "__main__":
    V.on_vulcanus(); isle.ROCKS = frozenset(); isle.HARD = SEA | KEEP
    hand = {"ring": ring.layout(), "core": core.layout(), "works": works.layout()}; allh = merge(merge(hand["ring"], hand["core"]), hand["works"])
    if f := list(invariant_clash(allh)): print("CLASH inside", f[:5])
    if c := cells(allh) & isle.HARD: print("IN THE SEA", sorted(c)[:9])
    pipes = routed("isle2.fk", "gz_", allh, window=(-48, -106, -28, -85), reserve=False)
    if c := cells(allh) & cells(pipes): print("CLASH pipes", sorted(c)[:9])
    save(PAD.layout(), "isle2_pad"); padbox = cells(PAD.layout())
    if c := padbox & (cells(allh) | cells(pipes) | isle.HARD): print("CLASH pad", sorted(c)[:9])
    w = merge(allh, pipes); c = place_poles(w, pole="substation", standing=[], keep_off=frozenset(isle.HARD | padbox))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(w, flat(c.layout, "gq_")); poles = {k for k, e in w.entities.items() if is_pole(e)}
    save(only(w, poles), "isle2_poles"); parts = {n: set(h.entities) for n, h in hand.items()}; pk = set(pipes.entities)
    first = {k for k in parts["core"] if (w.entities[k].name, tuple(w.xy(w.entities[k]))) in (("roboport", (-53, -90)), ("inserter", (-56, -90)))}; print("first", first); save(only(w, first), "isle2_first"); save(only(w, (parts["core"] | pk) - first), "isle2_core"); save(only(w, parts["ring"]), "isle2_ring"); save(only(w, parts["works"]), "isle2_works"); write_layout(w, os.path.join(OUT, "world_isle2.fkp")); print(bill(w))
