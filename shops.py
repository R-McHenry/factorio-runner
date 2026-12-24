"""shops.py: work done to order. A shop is a machine whose chest asks the robots for its parts, open while the store lacks what it makes; the taps give the store what the parts are."""
from plastic4 import *
def shop(w, st, x, y, recipe, n, parts, pole=True):
    """x: the column; y..y+6 from the asking chest to the giving one."""
    g = dict(logi=(recipe, "<", n))
    with w.stage(st):
        w.put("requester-chest", x, y, request_filters=request(**{k.replace("-", "_"): v for k, v in parts.items()})); w.put("fast-inserter", x, y + 1, "N", **g)
        w.put("assembling-machine-2", x, y + 3, recipe=recipe, **g); w.put("inserter", x, y + 5, "N", **g); w.put("passive-provider-chest", x, y + 6)
SHOPS = [("recycler", 14, {"processing-unit": 12, "steel-plate": 40, "iron-gear-wheel": 80, "concrete": 40}), ("lightning-rod", 14, {"steel-plate": 16, "copper-cable": 24, "stone-brick": 8}),
         ("substation", 4, {"steel-plate": 20, "advanced-circuit": 10, "copper-cable": 12}), ("fast-splitter", 4, {"splitter": 2, "iron-gear-wheel": 20, "electronic-circuit": 20})]
def shops(w):
    st = "shops"
    for i, (r, n, p) in enumerate(SHOPS): shop(w, st, 112 + 4 * i, 50, r, n, p)
    w.autopoles(st, "shops", [e for e in w.ents.values() if e.stage == st], start=[p for v in w.nets.values() for p in v if 108 <= p.x <= 132 and 40 <= p.y <= 60 and p.name.startswith("medium")])
    r2, r4 = w.r2, w.r4
    for k, i, n in ((9, "steel-plate", 300), (12, "iron-gear-wheel", 300), (13, "copper-cable", 200)): r2.tap(k, i, n, "taps")
    for k, i, n in ((1, "processing-unit", 100), (3, "advanced-circuit", 100), (5, "low-density-structure", 20), (7, "electronic-circuit", 200)): r4.tap(k, i, n, "taps")
    # accumulators for a planet with no sun
    es = [e for e in w.ents.values() if (e.attrs.get("logistic_condition") or {}).get("first_signal", {}).get("name") == "accumulator"]
    for e in es: e.attrs["logistic_condition"] = cond(("accumulator", "<", 120))
    w.retune("accus", es); print(len(es), "accu"); return w
if __name__ == "__main__":
    w = shops(plastic4(stand())); w.write(only=["shops", "taps"]); print(w.bill("shops"), w.bill("taps"))
