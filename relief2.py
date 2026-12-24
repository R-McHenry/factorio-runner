"""relief2.py: ring 2's outer lane stood full again at 18:40 (459 things on 456 places) and sulfur could not get on: no acid, no blue packs. Iron goes to the inner lane, by a dive under the loop and back,
and the setpoints of each lane come to 370 and 425. And iron plate for the store, by a hand of its own on the trunk."""
from requesters import *
def setpoint(w, net, item, n):
    es = [e for e in w.gates(net, item) if e.attrs["circuit_condition"]["comparator"] == "<"]
    for e in es: e.attrs["circuit_condition"] = dict(e.attrs["circuit_condition"], constant=n)
    return es
def relief2(w):
    es = [e for i, n in (("steel-plate", 60), ("copper-plate", 100), ("pipe", 30), ("copper-cable", 100)) for e in setpoint(w, "ring2", i, n)]
    k = w.at[42, 37]; k.attrs["sections"] = board({"steel-plate": 40, PACKS[0]: 10, PACKS[1]: 10, "stone-brick": 12, M: 10, Y: 10, "rail": 32}); es.append(k)
    w.retune("relief2", es)
    with w.stage("iron_in"):
        w.l_iron = w.clear(43, 32, 43, 32); w.ug(43, 32, "E", 2); w.belt([(46, 32), (46, 31)]); w.at[46, 31].d = "W"
    w.r2.gate(45, 31, "W", "iron-plate", 80, "iron_in")
    with w.stage("iron_in"): w.put("fast-inserter", -20, 45, "W", logi=("iron-plate", "<", 800)); w.put("passive-provider-chest", -19, 45)
    return w
def all_relief2(): return relief2(all_requesters())
if __name__ == "__main__":
    w = all_relief2(); w.write(only=["iron_in"]); print(w.l_iron, w.bill("iron_in"))
