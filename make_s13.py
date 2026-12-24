"""s13: the ring as a workshop: slot files for what a space platform needs; the landing pad where the west roboport was, the roboport north-east of it."""
from lib import *
from make_s1 import slot
def shop(name, x, recipe, stock, am=A2, bar=2, **rq):
    s = Lay("_shop_" + name); slot(s, x, recipe=recipe, stock=stock, bar=bar, out=PASS, am=am, req=bool(rq), **rq); s.write()
shop("floor", -56, "space-platform-foundation", 500, bar=11, steel_plate=200); shop("solar", -56, "solar-panel", 14); shop("mag", -52, "firearm-magazine", 1600, bar=18)
shop("pad", -56, "cargo-landing-pad", 1); shop("turret", -36, "gun-turret", 24)
p = Lay("_shop_pack"); slot(p, -36, recipe="space-platform-starter-pack", stock=1, bar=2, out=PASS, am=A2, req=False)      # its sixty floors are carried into a chest: request chests are short
p.ins(-35, -101, "N"); p.add(PASS, -35, -102); p.write()
shop("collector", -40, "asteroid-collector", 4, electric_engine_unit=40, low_density_structure=60)
shop("crusher", -40, "crusher", 2, electric_engine_unit=20, low_density_structure=40)
shop("pierce", -40, "piercing-rounds-magazine", 400, bar=3, firearm_magazine=100)
a = Lay("s13a_port"); a.add("roboport", -58, -104); a.pole((-62, -106)); a.add("lightning-rod", -64, -106); a.write()
POLES.pop("P_-63_-101", None)
# the game sets a landing pad on even places only: at -65 it lay a tile further east and took the slot at x -60 down
b = Lay("s13b_pad"); b.add("cargo-landing-pad", -64, -100, **reqs(space_science_pack=600)); b.write()
