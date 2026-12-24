"""Stage 3: iron2.fk (second iron line, steel, the lines to and from the north), oil.fk, blue.fk. The burner pits go first."""
from isle import *
W = drop(world("base"), rect(-50, 47, -44, 52) | rect(-42, 47, -36, 52) | rect(-17, -52, -11, -47) | rect(0, 3, 4, 5) | rect(-26, 17, -20, 19)); dr = Draw("n_")
dr.put("port4", "roboport", 61, -29)
hub(dr, "h4", *HUBS[4], {"iron-plate": 100, "steel-plate": 40, "copper-cable": 40, "iron-stick": 40, "pipe": 60}, chest="storage-chest")
arm(dr, "h4e", *HUBS[4], "E", "pipe", 200); arm(dr, "h4s", *HUBS[4], "S", "pipe-to-ground", 60); arm(dr, "h4w", *HUBS[4], "W", "iron-stick", 100); arm(dr, "h4n", *HUBS[4], "N", "medium-electric-pole", 60)
hub(dr, "h5", *HUBS[5], {"steel-plate": 40, "iron-gear-wheel": 40, "electronic-circuit": 40, "pipe": 40, "stone-brick": 20, "assembling-machine-1": 4}, chest="storage-chest")
arm(dr, "h5e", *HUBS[5], "E", "chemical-plant", 4); arm(dr, "h5s", *HUBS[5], "S", "oil-refinery", 2); arm(dr, "h5w", *HUBS[5], "W", "pumpjack", 3); arm(dr, "h5n", *HUBS[5], "N", "assembling-machine-2", 8)
for h in (4, 5):
    for c in hub_poles(*HUBS[h]): dr.put("hpoles", "medium-electric-pole", *c)
dr.put("rock", "storage-chest", -26, 17); dr.put("rock", "electric-mining-drill", -26, 15, "S", "resource=stone"); dr.put("rock", "electric-mining-drill", -26, 19, "N", "resource=stone")
# bricks: one requester, a furnace on each side
dr.put("brick", "requester-chest", 6, 25, attrs=asks_attr({"stone": 60, "coal": 10}))
for s, f, g in ((1, "W", "E"), (-1, "E", "W")):
    dr.put("brick", "inserter", 6 + s, 25, f); dr.put("brick", "stone-furnace", 6 + (3 if s > 0 else -2), 25)
    dr.put("brick", "inserter", 6 + 4 * s, 25, f, limit_attr("stone-brick", 300)); dr.put("brick", "storage-chest", 6 + 5 * s, 25)
blue = routed("blue.fk", "u_", W, window=(40, -60, 86, -25)); w = merge(W, blue)
oil = routed("oil.fk", "o_", w, window=(-19, -44, 28, -8), hands=("inserter",)); w = merge(w, oil)
iron = routed("iron2.fk", "i_", merge(w, dr.layout()), window=(-60, -34, 60, 66))
P = lambda *ps: {p: (lambda k, p=p: k.startswith("n_" + p)) for p in ps}
first = Draw("n_"); second = Draw("n_"); second.parts["port4"] = dr.parts.pop("port4")
keep = hubs_ground()
w1 = finish("iron2", W, merge(iron, dr.layout()), {"iron2": lambda k: k.startswith("i_"), **P("h4e", "h4s", "h4w", "h4n", "h5e", "h5s", "h5w", "h5n", "h4", "h5", "brick", "rock")}, keep=keep | cells(blue) | cells(oil) | rect(59, -31, 62, -28))
finish("north", w1, merge(merge(blue, oil), second.layout()), {"blue": lambda k: k.startswith("u_"), "oil": lambda k: k.startswith("o_"), "port4": lambda k: True}, keep=keep)
# the first weeks run on basic oil: the same refineries, gas only
t = open(os.path.join(OUT, "oil.fkp")).read(); open(os.path.join(OUT, "oil_basic.fkp"), "w").write(t.replace("recipe=advanced-oil-processing", "recipe=basic-oil-processing"))
alt = Draw("n2_")
arm(alt, "h5w_tank", *HUBS[5], "W", "storage-tank", 3); arm(alt, "h5s_steelfurnace", *HUBS[5], "S", "steel-furnace", 12)
for p in alt.parts: save(alt.layout(p), p)
