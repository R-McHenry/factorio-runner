"""s21: a row of three workshops on the east strip, fed by robots alone: each file out/_m_NAME.fkp sets one of them to a recipe (its asks follow from the recipe), pasted over what stands."""
import math
from lib import *
UNITS = {2: (-22, -116), 3: (-22, -111), 4: (-22, -106)}
R = {l.split(": ")[0]: l for l in open(os.path.join(HERE, "recipes.txt")).read().splitlines() if ": " in l}
def need(item):
    body = R[item].split(": ", 1)[1].split(" -> ")[0]
    return {p.rsplit(" ", 1)[0]: int(p.rsplit(" ", 1)[1]) for p in body.split(", ")}
def shop(name, unit, item, stock, times=2, bar=4):
    cx, cy = UNITS[unit]; s = Lay("_m_" + name)
    s.add(A2, cx, cy, recipe=item)
    s.ins(cx - 1, cy - 2, "N"); s.add(REQ, cx - 1, cy - 3, **reqs(**{k.replace("-", "_"): v * times for k, v in need(item).items()}))
    s.ins(cx + 1, cy - 2, "S", **limit(item, stock)); s.add(PASS, cx + 1, cy - 3, bar=bar); s.write()
if __name__ == "__main__":
    a = Lay("s21_poles"); a.pole(*[(cx, cy - 2) for cx, cy in UNITS.values()]); a.write()
    shop("floor2", 2, "space-platform-foundation", 420, bar=12)
    shop("solar", 3, "solar-panel", 16); shop("turret", 4, "gun-turret", 14); shop("collector", 4, "asteroid-collector", 4); shop("crusher", 4, "crusher", 4); shop("repair", 4, "repair-pack", 200, times=10)
    shop("am2", 4, "assembling-machine-2", 20, times=4); shop("pole", 4, "medium-electric-pole", 60, times=5); shop("pack", 2, "space-platform-starter-pack", 1, times=1); shop("pack3", 3, "space-platform-starter-pack", 1, times=1)
    shop("boiler", 3, "boiler", 4)
