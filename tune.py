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
    w.at[25, -198].stage = "ncu_4"                                   # the mine's pole carries this port: it stands first
    w.autopoles("ncu_4", "coppern", [p], start=[w.at[26, -191]])
def ring4fast(w):
    """A loop carries of each thing what one lap holds: 110 copper a minute at yellow, five low density structures. Fast belts double the laps."""
    es = [e for e in w.ents.values() if e.name == "transport-belt" and w.r4.X0 <= e.x <= w.r4.x1 and -34 <= e.y <= -22 and (e.x in (w.r4.X0, w.r4.x1) or e.y in (-34, -22))]
    print(len(es), "loop belts"); w.retune_as("ring4fast", es, FAST)
def grenades(w):
    """Ten coal a grenade, and one lap of ring 1 brought forty: more coal a lap, and a second maker."""
    k = w.at[11, 22]; k.attrs["sections"] = board({**FEED1, "coal": 50, "firearm-magazine": 10, "piercing-rounds-magazine": 10, "grenade": 12, "stone-wall": 20, "chemical-science-pack": 25, Y: 15}); es = [k]
    c = w.at[10, 22]; c.attrs["sections"] = board({i: -n for i, n in {**CEIL, "coal": 100, "piercing-rounds-magazine": 40, "grenade": 40, "stone-wall": 50, "rail": 100}.items()}); es.append(c)        # or the purge takes out what the feeder puts in
    for e in w.gates("ring", "iron-plate"): e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=185); es.append(e)
    w.retune("coal60", es)
    w.r1.inner("L", 10, "grenade", 50, "grenade2", am="assembling-machine-2")
def all_tune(): w = all_relief(); tune(w); return w
if __name__ == "__main__":
    w = all_tune(); w.write(only=["ncu_4"]); print(w.bill("ncu_4")); ring4fast(w); grenades(w); w.write(only=["grenade2"]); print(w.bill("grenade2"))
