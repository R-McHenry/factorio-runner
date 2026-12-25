"""Production science on Vulcanus: one more hub at (100,37), west of the silo. Rails, electric furnaces, productivity modules, packs; the sticks come from the workshop's north arm. Writes out/prod.fkp."""
from make_isle2 import *
from isle import hub_poles
d = Draw("pp_"); X, Y = 100, 37
hub(d, "p", X, Y, {"stone": 100, "steel-plate": 100, "iron-stick": 100, "advanced-circuit": 50, "stone-brick": 50, "electronic-circuit": 50, "rail": 200, "electric-furnace": 5, "productivity-module": 5})
for s, r, n in (("E", "production-science-pack", 1000), ("N", "rail", 600), ("W", "electric-furnace", 30), ("S", "productivity-module", 30)): arm(d, "p", X, Y, s, r, n, machine="assembling-machine-2")
for x, y in hub_poles(X, Y): d.put("p", "medium-electric-pole", x, y)
if __name__ == "__main__":
    l = d.layout(); print(list(invariant_clash(l))[:3]); save(l, "prod")
