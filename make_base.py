"""Stage 2: hubs 2 and 3 (parts), then base.fk: mines, smelters, red and green science, labs."""
from isle import *
W = world("open"); dr = Draw("a_")
hub(dr, "h2", *HUBS[2], {"iron-plate": 100, "iron-gear-wheel": 60, "electronic-circuit": 40, "stone": 50})
arm(dr, "h2e", *HUBS[2], "E", "transport-belt", 300); arm(dr, "h2s", *HUBS[2], "S", "inserter", 100)
arm(dr, "h2w", *HUBS[2], "W", "electric-mining-drill", 10); arm(dr, "h2n", *HUBS[2], "N", "stone-furnace", 20)
hub(dr, "h3", *HUBS[3], {"iron-plate": 100, "iron-gear-wheel": 60, "electronic-circuit": 40, "transport-belt": 40, "inserter": 20})
arm(dr, "h3e", *HUBS[3], "E", "underground-belt", 40); arm(dr, "h3s", *HUBS[3], "S", "splitter", 10)
arm(dr, "h3w", *HUBS[3], "W", "long-handed-inserter", 30); arm(dr, "h3n", *HUBS[3], "N", "lab", 4)
for c in ((2, 2), (-2, -2)):
    for h in (2, 3): dr.put("polesx", "medium-electric-pole", HUBS[h][0] + c[0], HUBS[h][1] + c[1])
dr.put("ports2", "roboport", 35, -24)
base = routed("base.fk", "b_", W, window=(-58, -56, 54, 46))
pre = lambda *ns: (lambda k: any(k.startswith("b_" + n) for n in ns))
hubs = {h: (lambda k, h=h: k.startswith("a_" + h)) for h in ("h2e", "h2s", "h2w", "h2n", "h3e", "h3s", "h3w", "h3n", "h2", "h3")}
finish("base", W, merge(base, dr.layout()), {**hubs, "ports2": lambda k: k.startswith("a_ports2"), "fe": pre("femine", "fe_", "comine", "_feo", "_coal", "fetap", "_fep"),
    "cu": pre("cumine", "cu_", "_cuo", "cutap", "_cup"), "labs": pre("labs", "_rp", "_gp", "_bl", "_wh"), "rg": lambda k: k.startswith("b_")}, keep=hubs_ground() | FRONTS | stands_on("iron2.fk") | stands_on("oil.fk") | stands_on("blue.fk"))
