"""floors.py: three makers of foundation instead of one, and the steel a lap has to bring them."""
from coalpower import *
def floors(w):
    es = []
    for k in (7, 8): w.r2.inner("L", k, "space-platform-foundation", 200, "floors", inp="fast-inserter", am="assembling-machine-2", chest="passive-provider-chest")
    for e in w.gates("ring2", "steel-plate"):
        if e.attrs["circuit_condition"]["comparator"] == "<": e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=90); es.append(e)
    w.retune("steel90", es); print(len(es))
def all_floors(): w = all_coalpower(); floors(w); return w
if __name__ == "__main__":
    w = all_floors(); w.write(only=["floors"]); print(w.bill("floors"))
