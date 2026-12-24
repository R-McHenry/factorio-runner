"""Fulgora's second load: refined concrete, four electromagnetic plants and what they drink. Writes out/isle3*.fkp, on top of world_isle2."""
from make_isle2 import *
W2 = read_layout(os.path.join(OUT, "world_isle2.fkp")); a = Draw("ia_"); b = Draw("ib_"); FIRST_ = {"ref"}; isle.ROCKS = frozenset(); isle.HARD = SEA | KEEP | cells(PAD.layout())
def ask(d, x, y, m): d.put("a", "requester-chest", x, y, attrs=asks_attr(m))
def hand(d, x, y, f, at=""): d.put("a", "inserter", x, y, f, at)
def out(d, x, y): d.put("a", "passive-provider-chest", x, y)
# refined concrete at (-49,-84)
ask(a, -52, -84, {"concrete": 40, "steel-plate": 10, "iron-stick": 40}); hand(a, -51, -84, "W"); hand(a, -49, -82, "N"); out(a, -49, -81)
arm(b, "w", -42, -81, "S", "electromagnetic-plant", 4, machine="assembling-machine-2"); arm(a, "w", -42, -81, "W", "iron-stick", 100, machine="assembling-machine-2"); arm(a, "w", -42, -81, "N", "accumulator", 20, machine="assembling-machine-2")
for (x, y), goods, result in (((-36, -121), {"stone": 20}, None), ((-29, -114), {"copper-plate": 20, "plastic-bar": 20, "holmium-plate": 20}, 1), ((-38, -114), {"battery": 10, "electronic-circuit": 20, "holmium-plate": 10, "superconductor": 10}, 1),
                            ((-36, -107), {"supercapacitor": 5, "accumulator": 5}, 1)):
    ask(b, x, y - 4, goods); hand(b, x, y - 3, "N")
    if result: hand(b, x, y + 2, "N"); out(b, x, y + 3)
if __name__ == "__main__":
    h = merge(a.layout(), b.layout())
    if f := list(invariant_clash(h)): print("CLASH inside", f[:5])
    if c := cells(h) & (cells(W2) | isle.HARD): print("CLASH world", sorted(c)[:9])
    pipes = routed("isle3.fk", "ie_", merge(W2, h), window=(-54, -128, -20, -78), reserve=False); new = merge(h, pipes)
    old = {k for k, e in W2.entities.items() if is_pole(e)}; c = place_poles(merge(only(W2, old), new), pole="substation", standing=sorted(old), keep_off=frozenset(cells(W2) | isle.HARD))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(only(W2, old), merge(new, flat(c.layout, "ieq_"))); mine = {k for k, e in w.entities.items() if is_pole(e)} - old
    save(only(w, mine | old), "isle3_poles"); early = set(a.layout().entities) | {k for k in w.entities if "_ref_" in k or "_w2_" in k}; save(only(w, early), "isle3a"); save(only(w, set(w.entities) - old - mine - early), "isle3b"); print(bill(only(w, set(w.entities) - old))); write_layout(merge(W2, only(w, set(w.entities) - old)), os.path.join(OUT, "world_isle3.fkp"))
