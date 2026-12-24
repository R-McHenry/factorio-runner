"""Fulgora's second load: refined concrete, four electromagnetic plants and what they drink. Writes out/isle3*.fkp, on top of world_isle2."""
from make_isle2 import *
W2 = read_layout(os.path.join(OUT, "world_isle2.fkp")); a = Draw("ia_"); b = Draw("ib_"); isle.ROCKS = frozenset(); isle.HARD = SEA | KEEP | cells(PAD.layout())
def ask(d, x, y, m): d.put("a", "requester-chest", x, y, attrs=asks_attr(m))
def hand(d, x, y, f, at=""): d.put("a", "inserter", x, y, f, at)
def out(d, x, y): d.put("a", "passive-provider-chest", x, y)
# refined concrete at (-49,-84)
ask(a, -52, -84, {"concrete": 40, "steel-plate": 10, "iron-stick": 40}); hand(a, -51, -84, "W"); hand(a, -49, -82, "N"); out(a, -49, -81)
arm(a, "w", -42, -81, "S", "electromagnetic-plant", 4, machine="assembling-machine-2"); arm(a, "w", -42, -81, "W", "iron-stick", 100, machine="assembling-machine-2"); arm(a, "w", -42, -81, "N", "accumulator", 20, machine="assembling-machine-2")
ask(b, -36, -125, {"stone": 20}); hand(b, -36, -124, "N")
ask(b, -26, -114, {"copper-plate": 20, "plastic-bar": 20, "holmium-plate": 20}); hand(b, -27, -114, "E"); hand(b, -29, -112, "N"); out(b, -29, -111)
ask(b, -38, -118, {"battery": 10, "electronic-circuit": 20, "holmium-plate": 10, "superconductor": 10}); hand(b, -38, -117, "N"); hand(b, -38, -112, "N"); out(b, -38, -111)
ask(b, -36, -103, {"supercapacitor": 5, "accumulator": 5}); hand(b, -36, -104 - 1 + 0, "S") if False else None
hand(b, -37, -105, "S"); out(b, -37, -104) if False else None
if __name__ == "__main__":
    pass
