"""Stage 10: home lives off the railway too. A train brings plates and steel to the east side of the Oil works platform, where
storage chests stand inside the robots' reach; plastic and sulfur are handed over at Oil goods."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s9_coal import *
def old_steel():
    return decon(61.2, 36, 82.5, 47)
def oil_taps():
    p = Plan("plastic tap"); p.ins(137, 12, W, **K("plastic-bar", 300)); p.chest(136, 12, "storage-chest"); poles(p, [(137, 14)]); return p
HOME = {8: ("copper-plate", 3000), 15: ("copper-plate", 3000), 9: ("steel-plate", 2000), 16: ("steel-plate", 2000), 10: ("iron-plate", 4000), 17: ("iron-plate", 4000), 12: ("iron-plate", 4000), 13: ("iron-plate", 4000), 19: ("iron-plate", 4000), 20: ("iron-plate", 4000)}
def home_in(slots=HOME):
    p = Plan("home goods"); q = Plat(OIL_IN, False)
    for t, (it, n) in slots.items():
        p.ins(*q.at(1, t), q.out, "fast-inserter", **{**fl(it), **K(it, n)}); p.chest(*q.at(2, t), "storage-chest")
    p.add("medium-electric-pole", *q.at(2, 11)); p.add("medium-electric-pole", *q.at(2, 18)); return p
def home_train():
    """one wagon of iron, one half copper and half steel: calls at Iron, Copper and Steel, then hands over at Oil works"""
    p = Plan("home train"); train(p, dict(c=15, side="s", end=98), "iron-plate", "Iron", "Oil works", group="Home goods")
    w = [e for e in p.ents if e["name"] == "cargo-wagon"]
    for e in w: e["inventory"] = {"filters": [{"index": i+1, "name": "iron-plate" if i < 20 else "copper-plate" if i < 30 else "steel-plate", "quality": "normal", "comparator": "="} for i in range(40)]}
    p.sched[-1]["schedule"]["records"] = [{"station": a, "wait_conditions": [CNT(it, n), TIME(60)]} for a, it, n in (("Iron", "iron-plate", 2000), ("Copper", "copper-plate", 1000), ("Steel", "steel-plate", 800))] + [{"station": "Oil works", "wait_conditions": EMPTY}]
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
