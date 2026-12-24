"""requesters.py: with the logistic system known, the maker of passive chests (twenty lie in store) makes requesters."""
from faroil import *
def requesters(w):
    es = [e for e in w.ents.values() if (e.attrs.get("logistic_condition") or {}).get("first_signal", {}).get("name") == "passive-provider-chest" and e.stage == "chests2"]
    for e in es:
        e.attrs["logistic_condition"] = cond(("requester-chest", "<", 30))
        if "recipe" in e.attrs: e.attrs["recipe"] = "requester-chest"
    more = [e for i, n in (("copper-plate", 120), ("iron-plate", 75)) for e in w.gates("ring2", i) if e.attrs["circuit_condition"]["comparator"] == "<" and not e.attrs["circuit_condition"].update(constant=n)]
    w.retune("copper120", more); print(len(more), "gates")
    w.retune("requesters", es); print(len(es), [(e.name, e.x, e.y) for e in es]); return w
def all_requesters(): w = all_faroil(); return requesters(w)
if __name__ == "__main__": all_requesters()
