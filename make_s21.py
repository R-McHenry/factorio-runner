"""s21: a row of three workshops on the east strip, fed by robots alone: each file out/_m_NAME.fkp sets one of them to a recipe (its asks follow from the recipe), pasted over what stands."""
import json
from lib import *
UNITS = {2: (-22, -116), 3: (-22, -111), 4: (-22, -106)}
R = {l.split(": ")[0]: l for l in open(os.path.join(HERE, "recipes.txt")).read().splitlines() if ": " in l}
def need(item):
    body = R[item].split(": ", 1)[1].split(" -> ")[0]
    return {p.rsplit(" ", 1)[0]: int(p.rsplit(" ", 1)[1]) for p in body.split(", ")}
def trash(at):
    """a request chest that gives back what it no longer asks for"""
    j = json.loads(at["request_filters"]); j["trash_not_requested"] = True; return dict(request_filters=json.dumps(j, separators=(",", ":")))
def shop(name, unit, item, stock, times=2, bar=20):
    cx, cy = UNITS[unit]; s = Lay("_m_" + name)
    s.add(A2, cx, cy, recipe=item)
    s.ins(cx - 1, cy - 2, "N"); s.add(REQ, cx - 1, cy - 3, **trash(reqs(**{k.replace("-", "_"): v * times for k, v in need(item).items()})))
    s.ins(cx + 1, cy - 2, "S", **limit(item, stock)); s.add(PASS, cx + 1, cy - 3, bar=bar); s.write()
if __name__ == "__main__":
    a = Lay("s21_poles"); a.pole(*[(cx, cy - 2) for cx, cy in UNITS.values()]); a.write()
    shop("floor2", 2, "space-platform-foundation", 700, bar=20)
    shop("solar", 3, "solar-panel", 16); shop("turret", 4, "gun-turret", 18); shop("collector", 4, "asteroid-collector", 4); shop("crusher", 4, "crusher", 4); shop("repair", 4, "repair-pack", 200, times=10)
    shop("am2", 4, "assembling-machine-2", 20, times=4); shop("pole", 3, "medium-electric-pole", 60, times=5); shop("pack", 2, "space-platform-starter-pack", 1, times=1); shop("pack3", 3, "space-platform-starter-pack", 1, times=1)
    shop("boiler", 3, "boiler", 6)
    # for the outpost on Nauvis
    shop("pole2", 3, "medium-electric-pole", 100, times=5); shop("big", 3, "big-electric-pole", 9, times=2); shop("port", 3, "roboport", 6, times=1); shop("drill", 3, "electric-mining-drill", 22)
    shop("schest", 2, "steel-chest", 80); shop("turret2", 4, "gun-turret", 14); shop("engine", 3, "steam-engine", 6); shop("rchest", 4, "requester-chest", 26); shop("pchest", 4, "passive-provider-chest", 34); shop("stchest", 4, "storage-chest", 6)
    shop("ins", 2, "inserter", 80, times=4); shop("solar2", 3, "solar-panel", 10)
    shop("pierce", 4, "piercing-rounds-magazine", 1000, times=10, bar=10); shop("pad", 2, "cargo-landing-pad", 1, times=1); shop("crobot", 4, "construction-robot", 40); shop("belt", 4, "transport-belt", 100)
    shop("frame", 2, "flying-robot-frame", 40)
    shop("pipe", 4, "pipe", 120, times=20)
    # for Vulcanus
    shop("barrel", 2, "barrel", 6); shop("solar3", 3, "solar-panel", 26); shop("port2", 2, "roboport", 4, times=1); shop("big2", 4, "big-electric-pole", 6, times=2); shop("rchest2", 4, "requester-chest", 14); shop("schest2", 4, "steel-chest", 60)
    shop("accu", 2, "accumulator", 70, times=4)
    shop("turret3", 4, "gun-turret", 27); shop("schest3", 2, "steel-chest", 80)
    shop("thrust", 3, "thruster", 3, times=1); shop("sbar", 2, "barrel", 4)
    shop("am1", 3, "assembling-machine-1", 12, times=4)
    shop("bay", 3, "cargo-bay", 3, times=1)
    shop("eff", 3, "efficiency-module", 28, times=2)
    shop("lrobot", 2, "logistic-robot", 60); shop("pipe3", 3, "pipe", 120, times=20)
    shop("frame4", 4, "flying-robot-frame", 40)
    # for Gleba
    shop("landfill", 2, "landfill", 8, times=4); shop("opump", 3, "offshore-pump", 1, times=2); shop("am2b", 4, "assembling-machine-2", 8, times=2)
