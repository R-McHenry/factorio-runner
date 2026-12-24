"""tune.py: what the starved machines of 7:53 asked for. Sulfur stopped at the belt's 200 and none was left for acid; ring 4's magazine makers had no iron; the northern guns stood out of every port's reach."""
from relief import *
from north_cu import northcopper, NCU, plantcells
def tune(w):
    es = []
    # the sulfur plant answers the gas, and stops when both its hands are full; the store's hand is gated by the store
    for e in w.ents.values():
        if e.name == "chemical-plant" and "sulfur" == str(e.attrs.get("recipe")).split("@")[0]:
            e.attrs["circuit_condition"] = cond(("petroleum-gas", ">", 3000)); es.append(e)
    for r, i, n in (("ring4", "iron-plate", 90), ("ring4", "plastic-bar", 65), ("ring2", "iron-plate", 85), ("ring2", "copper-plate", 75)):
        for e in w.gates(r, i):
            if e.attrs["circuit_condition"]["comparator"] == "<": e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=n); es.append(e)
    print(len(es), "retuned", [(e.name, e.x, e.y) for e in es]); w.retune("tune", es)
    with w.stage("ncu_4"): p = w.put("roboport", 36, -196)
    w.autopoles("ncu_4", "coppern", [p], start=[w.at[26, -191]])
def all_tune(): w = all_relief(); tune(w); return w
if __name__ == "__main__":
    w = all_tune(); w.write(only=["ncu_4"]); print(w.bill("ncu_4"))
