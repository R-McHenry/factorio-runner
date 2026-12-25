"""mods.py: productivity modules for what eats plastic, each layer the standing machines once more with modules asked for: `python challenge/mods.py`, then paste out/mods1.fkp, mods2.fkp ... as modules come"""
import glob, re
from b import *
SETS = {"modo1": [("oil", "chemical-plant 9,60"), ("oil2", "oil-refinery 25,80"), ("oil2", "oil-refinery 34,80"), ("oil", "oil-refinery 27,72"), ("oil", "oil-refinery 17,72")],      # the coal field has to last
        "modo2": [("oil", f"chemical-plant {c}") for c in ("27,52", "21,52", "27,60", "21,60")],
        "modo3": [("oil3", "chemical-plant 44,102")] + [("oil3", f"chemical-plant {x},{y}") for x in (44, 50) for y in (90, 96)],
        "mods1": [("silo", "rocket-silo 0,-55"), ("silo", "foundry -4,-47")],
        "mods2": [("qchip", "assembling-machine-2 5,83"), ("qchip", "assembling-machine-2 8,80"), ("qchip2", "assembling-machine-2 45,-21"), ("qchip2", "assembling-machine-2 42,-18")],
        "mods3": [("qchip", "assembling-machine-2 11,83"), ("qchip", "assembling-machine-2 8,86"), ("qchip2", "assembling-machine-2 48,-18"), ("qchip2", "assembling-machine-2 45,-15")] + [("advs", f"assembling-machine-2 {c}") for c in ("-13,72", "-10,75", "-13,78", "-16,75")]}
def every(layer, ent): return [(layer, " ".join(r.split()[2:4])) for r in open(os.path.join(OUT, layer + ".fkp")) if r.startswith("e ") and r.split()[2] == ent]
SETS["mods4"] = [x for q in ("labq1", "labq2", "labq3", "labq4") for x in every(q, "lab")]      # a lab with two gives 8% more science for the same packs
SETS["mods5"] = every("labrows", "lab")
SETS["mods6"] = [x for q in ("blu2", "blu3") for x in every(q, "assembling-machine-2") if "chemical" in next(r for r in open(os.path.join(OUT, x[0] + ".fkp")) if f" {x[1]} " in r)] + [x for q in ("advs3", "advs4") for x in every(q, "assembling-machine-2")]
SETS["fast1"] = [("circ2", "foundry -55,-72"), ("fnd1", "foundry -16,-46")]      # speed modules: the cable of the west and the copper of the east ran flat out
SETS["fast2"] = [("circ", "foundry 20,-56"), ("fnd1", "foundry -24,-46")]
SETS["fast3"] = [(q, k) for q in ("circ", "circ2") for l, k in every(q, "assembling-machine-2")]
SETS["fast4"] = [("metal2", "foundry -36,-46")]
SETS["fast5"] = [("oil3", f"oil-refinery {x},80") for x in (42, 50, 58)] + [("oil3", f"chemical-plant {x},96") for x in (44, 50)]      # over the productivity modules: gas is short, coal lasts
SETS["fast6"] = [x for q in ("advs3", "advs4") for x in every(q, "assembling-machine-2")]
SETS["fast7"] = every("prod2", "assembling-machine-2") + every("fr2", "assembling-machine-2")
SETS["fast8"] = every("blu4", "assembling-machine-2") + every("grn2", "assembling-machine-2")
SETS["fast9"] = every("circ2", "foundry") + every("circ", "foundry")      # the iron and the cable of both circuit works
SETS["fast10"] = every("sun", "assembling-machine-2")
SETS["fast11"] = [("wet", "assembling-machine-2 11,33"), ("mall3x", "x")][:1] + every("rail4", "assembling-machine-2") + every("stick2", "assembling-machine-2")
SETS["fast12"] = every("blu2", "assembling-machine-2") + every("blu3", "assembling-machine-2")
SETS["fast13"] = every("red2", "assembling-machine-2") + every("eng2", "assembling-machine-2")
SETS["fast14"] = [("oil", "chemical-plant 9,60"), ("qchip", "assembling-machine-2 8,80")]      # the west plastic plant and the carbide
SETS["fast15"] = [("metal2", "foundry -36,-40")]
SETS["fast16"] = [("metal2", "foundry -58,-46"), ("metal2", "foundry -58,-40")]
SETS["fast17"] = every("advs", "assembling-machine-2")
SETS["fast18"] = [("tung", "foundry 40,-54")]
SETS["fast19"] = [("silo", "foundry -4,-47")]
SETS["fast20"] = [("qchip2", "assembling-machine-2 42,-18"), ("qchip2", "assembling-machine-2 45,-21")]
SETS["fast21"] = every("circ3", "assembling-machine-2")
SETS["fast22"] = [("metal2", "foundry -48,-40"), ("fnd1", "foundry -24,-40")]
SETS["fast23"] = every("pipe2", "assembling-machine-2") + every("eng3", "assembling-machine-2") + every("eng4", "assembling-machine-2")
SETS["fast24"] = [("carb", "chemical-plant 61,-55")]
SETS["fast25"] = every("oil4", "oil-refinery")
SETS["fast26"] = [("acid5", "pumpjack 114,-45"), ("acid4", "pumpjack 100,-34"), ("acid4", "pumpjack 117,-50"), ("acid4", "pumpjack 118,-54"), ("acid4", "pumpjack 104,-35")]
SETS["fast27"] = [("carb2", "foundry 26,98")] + every("advs5", "assembling-machine-2")
SETS["fast28"] = every("util", "assembling-machine-2")
SETS["fast29"] = [("eng", "chemical-plant 71,-63"), ("oil", "chemical-plant 35,63")]
SETS["fast30"] = [("metal2", "foundry -42,-40"), ("fnd3", "foundry -30,-40")]
SETS["fast31"] = every("qchip3", "assembling-machine-2")
SETS["fast32"] = every("iron3", "foundry")
SETS["fast33"] = [("acid", "chemical-plant 61,-49"), ("oil4", "chemical-plant 32,121")]
SETS["fast34"] = every("eng5th", "chemical-plant")
SETS["fast35"] = [("oil4", f"chemical-plant {k}") for k in ("8,133", "14,133", "8,127", "14,127")] + [("oil", f"chemical-plant {k}") for k in ("21,52", "27,52")]
SETS["fast36"] = every("advs6", "assembling-machine-2") + every("advs7", "assembling-machine-2")
SETS["mods7"] = every("plast2", "chemical-plant") + every("oil4", "oil-refinery")      # coal is what two belts carry: more out of each
SETS["fast37"] = [('fuel2', 'assembling-machine-2 -6,65'), ('fuel2', 'assembling-machine-2 -6,69'), ('qfuel', 'assembling-machine-2 -5,49')]
SETS["fast38"] = every("circ4", "assembling-machine-2")
for n, L in SETS.items():
    R = []
    for l, k in L:
        r = next(r.rstrip("\n") for r in open(os.path.join(OUT, l + ".fkp")) if r.startswith("e ") and k in r and len(r.split()) > 3 and " ".join(r.split()[2:4]) == k)
        e = k.split()[0]; R.append(r + " items=" + J(CAT.module_requests(e, ["speed-module" if n.startswith("fast") else "productivity-module"] * CAT.module_slots(e))))
    if n == "fast16": R = [r.replace("recipe=casting-copper ", "recipe=casting-copper-cable ") for r in R]
    open(os.path.join(OUT, n + ".fkp"), "w").write(f"fkp 3 {n}\n" + "\n".join(R) + "\n"); print(n, len(R))
