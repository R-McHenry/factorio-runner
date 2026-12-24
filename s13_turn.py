"""Stage 13: a turn at x 54, so that trains with no business in the west turn round near home"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s12_guard import *
OLD_DEPOTS = [(15, "s"), (41, "s")]
def old_depots():
    p = depots(OLD_DEPOTS); p.ents = [e for e in p.ents if not (e["name"] == "rail-signal" and 49 < e["position"]["y"] < 58) and not (e["name"] == "straight-rail" and e["position"]["y"] in (YE, YW))]
    return take_plan(p)
def turn():
    p = Plan("turn"); e = p.track(X0, YW, 12, "L2S11R10"); assert e[-1] == (14, YE, 4), e[-1]
    p.signal((62, YW, 12), chain=True); p.signal(e[5]); p.signal(e[-2]); return p
NEW_DEPOTS = [(-209, "n"), (-241, "n"), (-273, "n")]
def arms(on=True):
    """home's pods turn to guns and rounds, or back to building parts"""
    if on:
        parts_pod(39, 12, {"N": ("iron-gear-wheel", 300), "E": ("gun-turret", 80), "S": ("iron-gear-wheel", 300), "W": ("gun-turret", 80)})
        parts_pod(57, 12, {"N": ("firearm-magazine", 300), "E": ("piercing-rounds-magazine", 600), "S": ("firearm-magazine", 300), "W": ("piercing-rounds-magazine", 600)})
        keep("A", "piercing-rounds-magazine", 600); keep("D", "gun-turret", 80); keep("F", "firearm-magazine", 300)
    else:
        parts_pod(39, 12, {"N": ("medium-electric-pole", 100), "E": ("assembling-machine-2", 45), "S": ("advanced-circuit", 150), "W": ("electric-mining-drill", 45)})
        parts_pod(57, 12, {"N": ("engine-unit", 50), "E": ("piercing-rounds-magazine", 600), "S": ("iron-stick", 200), "W": ("firearm-magazine", 300)})
def fe_train2():
    p = Plan("iron train 2"); train(p, dict(c=-17, side="s", end=98), "iron-ore", "Fe mine", "Fe smelter", cond=cond_load(0), group="Iron ore"); return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
