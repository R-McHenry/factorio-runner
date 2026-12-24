"""packtap.py: packs for another planet: three filtered hands take red, green and blue off ring 3 into the store, each until the store holds a thousand; the silo sends them up on the Kite's request. White comes from the landing pad itself."""
import json
J = lambda v: "'" + json.dumps(v, separators=(",", ":")) + "'"
L = ["fkp 3 packtap", "e p/pole medium-electric-pole 49,53"]
for y, n in ((54, "automation"), (55, "logistic"), (56, "chemical")):
    i = n + "-science-pack"
    L.append(f"e p/h{y} fast-inserter 51,{y} E use_filters=true filters={J([{'index': 1, 'name': i, 'quality': 'normal', 'comparator': '='}])} connect_to_logistic_network=true logistic_condition={J({'first_signal': {'type': 'item', 'name': i}, 'comparator': '<', 'constant': 1000})}")
    L.append(f"e p/c{y} storage-chest 50,{y}")
open("out/packtap.fkp", "w").write("\n".join(L) + "\n")
