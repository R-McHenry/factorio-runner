"""Stage 13: works.fk set on the flat ground between the coal and the town: coal drills, the belt, the oil works, their poles and roboport."""
import make_vulcan as V, isle
from make_vulcan import *
V.on_vulcanus(); isle.ROCKS = frozenset(); isle.HARD = frozenset()
WP = read_layout(os.path.join(OUT, "world_packs.fkp")); d = Draw("k_")
X0, X1, Y = -22, 94, 82
for x in range(X0, X1): d.put("k", "transport-belt", x, Y, "E")
for x in (-20, -16, -12, -8):
    d.put("k", "electric-mining-drill", x, Y - 2, "S", "resource=coal"); d.put("k", "electric-mining-drill", x, Y + 2, "N", "resource=coal")
ask = lambda x, y, **k: d.put("k", "requester-chest", x, y, attrs=asks_attr({n.replace("_", "-"): c for n, c in k.items()}))
H = lambda x, y, f, a="": d.put("k", "inserter", x, y, f, a)
H(76, 81, "S"); H(92, 81, "S")                                          # coal
ask(76, 74, calcite=20); H(76, 75, "N")                                 # calcite for the refinery
ask(98, 59, calcite=20); H(98, 60, "N")                                 # and for the steam
H(94, 79, "W"); d.put("k", "passive-provider-chest", 95, 79)            # plastic
H(100, 72, "W", limit_attr("sulfur", 400)); d.put("k", "passive-provider-chest", 101, 72)          # sulfur
for x, y in ((104, 66), (54, 77), (8, 77)): d.put("k", "roboport", x, y)      # the belt runs past the reach of the town's
# acid from the corner of the main at (103,33), under everything
for a in (34, 45, 56): pass
d.put("k", "pipe-to-ground", 103, 34, "N"); y = 34
while y + 10 < 57: d.put("k", "pipe-to-ground", 103, y + 10, "S"); d.put("k", "pipe-to-ground", 103, y + 11, "N"); y += 11
d.put("k", "pipe-to-ground", 103, 57, "S")
if __name__ == "__main__":
    hand = d.layout()
    if f := list(invariant_clash(hand)): print("CLASH inside", f[:5])
    if c := cells(hand) & cells(WP): print("CLASH with the town", sorted(c)[:9])
    pipes = routed("works.fk", "kp_", merge(WP, hand), window=(70, 56, 106, 84), reserve=False)
    if c := cells(pipes) & cells(hand): print("CLASH pipes", sorted(c)[:9])
    new = merge(hand, pipes); near = {k for k, e in WP.entities.items() if is_pole(e)}
    c = place_poles(merge(only(WP, near), new), pole="medium-electric-pole", standing=sorted(near), keep_off=frozenset(cells(WP)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(only(WP, near), merge(new, flat(c.layout, "kq_"))); at_ = lambda k: min(tuple(q) for q in w.cells(CAT, w.entities[k])); mine = {k for k, e in w.entities.items() if is_pole(e)} - near
    door = {k for k in near if any((at_(k)[0] - at_(m)[0]) ** 2 + (at_(k)[1] - at_(m)[1]) ** 2 <= 81 for m in mine)}; print("joined at", sorted(map(at_, door)))      # a wire to a pole outside the paste is cut by it
    save(only(w, mine | door), "works_poles"); w = only(w, set(w.entities) - near); pl_ = mine; save(only(w, set(w.entities) - pl_), "works")
    write_layout(merge(WP, w), os.path.join(OUT, "world_works.fkp")); print(bill(w))
