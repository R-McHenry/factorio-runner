"""mods.py: productivity modules for what eats plastic, each layer the standing machines once more with modules asked for: `python challenge/mods.py`, then paste out/mods1.fkp, mods2.fkp ... as modules come"""
import glob, re
from b import *
SETS = {"modo1": [("oil", "chemical-plant 9,60"), ("oil2", "oil-refinery 25,80"), ("oil2", "oil-refinery 34,80"), ("oil", "oil-refinery 27,72"), ("oil", "oil-refinery 17,72")],      # the coal field has to last
        "modo2": [("oil", f"chemical-plant {c}") for c in ("27,52", "21,52", "27,60", "21,60")],
        "modo3": [("oil3", "chemical-plant 44,102")] + [("oil3", f"oil-refinery {x},80") for x in (42, 50, 58)] + [("oil3", f"chemical-plant {x},{y}") for x in (44, 50) for y in (90, 96)],
        "mods1": [("silo", "rocket-silo 0,-55"), ("silo", "foundry -4,-47")],
        "mods2": [("qchip", "assembling-machine-2 5,83"), ("qchip", "assembling-machine-2 8,80"), ("qchip2", "assembling-machine-2 45,-21"), ("qchip2", "assembling-machine-2 42,-18")],
        "mods3": [("qchip", "assembling-machine-2 11,83"), ("qchip", "assembling-machine-2 8,86"), ("qchip2", "assembling-machine-2 48,-18"), ("qchip2", "assembling-machine-2 45,-15")] + [("advs", f"assembling-machine-2 {c}") for c in ("-13,72", "-10,75", "-13,78", "-16,75")]}
for n, L in SETS.items():
    R = []
    for l, k in L:
        r = next(r.rstrip("\n") for r in open(os.path.join(OUT, l + ".fkp")) if r.startswith("e ") and k in r and len(r.split()) > 3 and " ".join(r.split()[2:4]) == k)
        e = k.split()[0]; R.append(r + " items=" + J(CAT.module_requests(e, ["productivity-module"] * CAT.module_slots(e))))
    open(os.path.join(OUT, n + ".fkp"), "w").write(f"fkp 3 {n}\n" + "\n".join(R) + "\n"); print(n, len(R))
