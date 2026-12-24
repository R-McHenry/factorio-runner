"""relief.py: ring 2 jammed at 8:00: 174 packs on their way through, rails, plates: its outer lane was full to the last place, and the steel for all of it could not get on. Less of everything that only passes, and a purge."""
from steelb import *
def relief(w):
    es = []
    for i, n in (("copper-plate", 90), ("iron-plate", 100), ("chemical-science-pack", 15), (P, 15), ("engine-unit", 20), ("steel-plate", 60)):
        for e in w.gates("ring2", i):
            if e.attrs["circuit_condition"]["comparator"] == "<": e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=n); es.append(e)
    k = w.at[42, 37]; k.attrs["sections"] = board({"steel-plate": 50, PACKS[0]: 10, PACKS[1]: 10, "stone-brick": 12, M: 10, Y: 10, "rail": 40}); es.append(k)
    w.retune("relief", es)
    st = "purge2"; C = {**CEIL, "copper-plate": 130, "iron-plate": 140, "rail": 60, "productivity-module": 12, "electric-furnace": 10, "steel-plate": 90, "electronic-circuit": 130, "stone-brick": 25, **{p: 25 for p in PACKS + [M, Y, P]}}
    for i in ("coal", "stone", "firearm-magazine", "iron-stick", "transport-belt", "inserter", "assembling-machine-1"): C.pop(i, None)
    with w.stage(st):
        h = w.put("inserter", 43, 28, "E", circuit_set_filters=True, use_filters=True, on=("signal-anything", ">", 0), wire="red:ring2"); w.put("passive-provider-chest", 42, 28)
        k = w.put("constant-combinator", 43, 27, sections=board({i: -n for i, n in C.items()})); w.link(k, h, "green")
def all_relief(): w = all_steelb(); relief(w); return w
if __name__ == "__main__":
    w = all_relief(); w.write(only=["purge2"]); print(w.bill("purge2"))
