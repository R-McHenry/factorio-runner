"""The meatball's hull: belts, hands, furnace, bays, power; compiled by the toolkit's platform compiler (spine/make_lantern.py), written here."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "spine")]
import make_lantern as M
from base import rect
M.HERE, M.OUT, M.HERE_E = HERE, os.path.join(HERE, "out"), os.path.join(HERE, "ents")
L = []
def when(item, op, n): return f" circuit_enabled=true circuit_condition='{{\"first_signal\":{{\"type\":\"item\",\"name\":\"{item}\"}},\"comparator\":\"{op}\",\"constant\":{n}}}'"
def hand(key, x, y, d, item, limit="", kind="inserter"):
    L.append(f"{key}: {kind} {x},{y} {d} use_filters=true filters='[{{\"index\":1,\"name\":\"{item}\",\"quality\":\"normal\",\"comparator\":\"=\"}}]'{limit}")
L += [f"long-handed-inserter {x},-12 N" for x in (1, 4, 7)]
L += [f"transport-belt {x},-10 W" for x in range(7, -8, -1)] + [f"transport-belt -8,{y} S" for y in range(-10, -6)] + ["inserter -9,-7 E"]
for key, x, c, p, n in (("cm", -3, "metallic", "iron-ore", 400), ("cc", 0, "carbonic", "carbon", 100), ("co", 3, "oxide", "ice", 200)): hand(key, x, -9, "N", c + "-asteroid-chunk", when(p, "<", n))
L += [f"fast-inserter {x},-12 S" for x in (-8, -6, -4, -2, 10)] + [f"long-handed-inserter {x},-9 N" for x in (-6, 6, 8)]
hand("gun1", 4, -1, "W", "firearm-magazine", kind="fast-inserter")
hand("gun2", 0, 4, "N", "firearm-magazine", kind="fast-inserter")
L += ["transport-belt 5,-1 E", "underground-belt 6,-1 E ug=in", "underground-belt 8,-1 E ug=out", "transport-belt 9,-1 E"]
L += [f"transport-belt 10,{y} N" for y in range(-1, -11, -1)] + [f"transport-belt {x},-11 W" for x in range(10, -10, -1)] + [f"transport-belt -10,{y} S" for y in range(-11, -8)]
L += ["fast-inserter 11,-5 W", "fast-inserter -11,-9 E"]
L += ["mag: assembling-machine-2 -3,6 recipe=firearm-magazine", "kiln: electric-furnace 3,6", "made: fast-inserter -3,4 S" + when("firearm-magazine", "<", 1000)]
hand("plates", -4, 4, "N", "iron-plate", when("iron-plate", ">", 60), "fast-inserter")
hand("ore", 3, 4, "N", "iron-ore", when("iron-ore", ">", 60))
L += ["plate: inserter 2,4 S" + when("iron-plate", "<", 300), "cargo-bay -6,4", "cargo-bay -6,8"]
L += [f"solar-panel {x},{y}" for y in (13, 16, 19) for x in (-8, -5, 4, 7)] + ["solar-panel 0,10", "solar-panel 4,10", "solar-panel 8,6", "solar-panel 8,9"]
L += ["substation 0,14", "post: medium-electric-pole -2,-5", "medium-electric-pole 1,-5"]
L += [f"medium-electric-pole {x},{y}" for x, y in ((4, 1), (-5, 1), (1, 4), (1, 8), (-7, -12), (0, -12), (6, -12), (-5, -9), (1, -9), (5, -9), (9, -4), (-9, -4), (11, -7), (-9, -8))]
if __name__ == "__main__":
    M.ent("ship", L); M.ship("ship", box=(-14, -16, 15, 22), keep=rect(12, -16, 15, 22) | rect(-14, -16, -10, 22))
