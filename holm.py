"""holm.py: the holmium works as entities of the sieve's world: the router's pipes (holm_raw), hands, chests, poles, and gates: every machine answers to the store's count of what it makes, on the robots' network."""
from sieve import *
import holm_hands as H
GATE = {"ice-melting": ("ice", ">", 0), "holmium-solution": ("holmium-ore", ">", 0), "heavy-oil-cracking": ("superconductor", "<", 100), "holmium-plate": ("holmium-plate", "<", 300), "refined-concrete": ("refined-concrete", "<", 250),
        "electrolyte": ("electromagnetic-science-pack", "<", 400), "superconductor": ("superconductor", "<", 60), "supercapacitor": ("supercapacitor", "<", 40), "electromagnetic-science-pack": ("electromagnetic-science-pack", "<", 400)}
REC = {"wm": "ice-melting", "hs": "holmium-solution", "rc": "refined-concrete", "el": "electrolyte", "sc": "superconductor", "cap": "supercapacitor", "pk": "electromagnetic-science-pack", "pl": "holmium-plate"}
def holm(w):
    st = "holm"
    for x, y in [(e.x, e.y) for e in w.ents.values() if e.name == "lightning-rod" and -46 <= e.x <= -20 and -131 <= e.y <= -107]: del w.ents[w.at[x, y].key]; del w.at[x, y]
    w.load(st, "out/holm_raw.fkp", gates=lambda k, e: dict(logi=GATE[str(dict(e.attrs)["recipe"]).split("@")[0]]) if "recipe" in dict(e.attrs) else None)
    with w.stage(st):
        for m, (hx, hy, d, cx, cy, q) in H.IN.items():
            r = REC[m]; w.put("inserter", hx, hy, d, logi=GATE[r]); w.put("requester-chest", cx, cy, request_filters=request(**{k.replace("-", "_"): v for k, v in q.items()}))
        for m, (hx, hy, d, cx, cy) in H.OUT.items():
            r = REC[m]; w.put("inserter", hx, hy, d, logi=GATE[r]); w.put("passive-provider-chest" if m == "pk" else "storage-chest", cx, cy)
        # the bench of the first electromagnetic plants
        g = dict(logi=("electromagnetic-plant", "<", 4)); w.put("assembling-machine-2", -56, -102, recipe="electromagnetic-plant", **g)
        w.put("requester-chest", -56, -99, request_filters=request(steel_plate=50, processing_unit=50, holmium_plate=150, refined_concrete=50)); w.put("inserter", -56, -100, "S", **g)
        w.put("inserter", -54, -102, "W", **g); w.put("storage-chest", -53, -102)
        for x, y in ((-37, -130), (-23, -125), (-48, -108) if 0 else (-31, -107), (-26, -107)):
            if (x, y) not in w.at and (x, y) not in w.hard: w.put("lightning-rod", x, y)
    # what the works want of the sorter besides: ice, stone, copper, plastic, circuits
    with w.stage("keep2"):
        for x, i, n in ((-50, "ice", 100), (-48, "stone", 100), (-44, "copper-plate", 100), (-42, "plastic-bar", 100), (-36, "electronic-circuit", 200)):
            w.put("inserter", x, Y0 + 1, "N", use_filters=True, filters=[{"index": 1, "name": i, "quality": "normal", "comparator": "="}], logi=(i, "<", n)); w.put("storage-chest", x, Y0 + 2)
    w.autopoles(st, "sieve", [e for e in w.ents.values() if e.stage == st]); return w
def all_holm(): return holm(all_sieve())
if __name__ == "__main__": w = all_holm(); w.write(only=["holm", "keep2"]); print(w.bill("holm"), w.bill("keep2"))
