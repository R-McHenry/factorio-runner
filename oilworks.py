"""oilworks.py: the oil works in the world: the router's pipes, and what the tanks say to whom."""
from east import *

def oil(w):
    def gates(k, e):
        gas = dict(on=("petroleum-gas", "<", 20000), wire="red:oil")
        if e.name in ("pumpjack",): return gas
        if e.name == "oil-refinery": return dict(gas, recipe="basic-oil-processing")
        if e.name == "storage-tank": return dict(wire="red:oil")
        r = str(dict(e.attrs).get("recipe", ""))
        if "heavy-oil-cracking" in r: return dict(on=("heavy-oil", ">", 4000), wire="red:oil")
        if "light-oil-cracking" in r: return dict(on=("light-oil", ">", 9000), wire="red:oil")
        if "plastic" in r: return dict(on=("petroleum-gas", ">", 500), logi=("plastic-bar", "<", 300), wire="red:oil")
        if "sulfur" in r: return dict(on=("petroleum-gas", ">", 500), logi=("sulfur", "<", 200), wire="red:oil")
    es = w.load("oil", "out/oil_raw.fkp", gates)
    for e in es:                                                     # what the first techs allow stands first: wells, then the refineries, then the crackers
        if e.name == "pumpjack": e.stage = "wells"
        if "cracking" in str(e.attrs.get("recipe")): e.stage = "crack"
    w.stages.insert(w.stages.index("oil"), "wells")
    w.stages.append("crack")
    with w.stage("wells"): w.put("roboport", 35, -26)
    with w.stage("oil"):
        w.put("requester-chest", 18, -37, request_filters=request(coal=100)); w.put("inserter", 19, -37, "W")
        w.put("inserter", 23, -37, "W", logi=("plastic-bar", "<", 300)); w.put("passive-provider-chest", 24, -37); w.put("inserter", 25, -37, "E", logi=("sulfur", "<", 200))
    st = [p for v in w.nets.values() for p in v if p.x > 20 and p.y < 14 or p.y < 5]
    w.autopoles("wells", "oil", [e for e in w.ents.values() if e.stage == "wells"], start=[p for p in w.nets["main"] if (p.x, p.y) == (4, 3)])
    w.autopoles("oil", "oil", [e for e in w.ents.values() if e.stage in ("oil", "crack")])

def all_oil():
    w = east(); oil(w); return w

if __name__ == "__main__":
    w = all_oil(); w.write(); recap(w); fasthands(w)
    adv = [e for e in w.ents.values() if e.name == "oil-refinery"]
    for e in adv: e.attrs["recipe"] = "advanced-oil-processing"
    w.retune("advanced", adv)
    for s in ("wells", "oil", "crack", "mall_e", "mall_f"): print(s, w.bill(s))
