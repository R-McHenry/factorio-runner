"""Stage 3: iron2.fk (second iron line, steel, the lines to and from the north), oil.fk, blue.fk. The burner pits go first."""
from isle import *
W = drop(world("base"), rect(-52, 46, -33, 55) | rect(-18, -54, -8, -45)); dr = Draw("n_")
dr.put("port4", "roboport", 61, -29)
blue = routed("blue.fk", "u_", W, window=(40, -60, 86, -25)); w = merge(W, blue)
oil = routed("oil.fk", "o_", w, window=(-19, -44, 28, -8), hands=("inserter",)); w = merge(w, oil)
iron = routed("iron2.fk", "i_", merge(w, dr.layout()), window=(-60, -34, 60, 66))
adv = lambda k: k.startswith(("o_hc", "o_lc", "o_lu", "o_heavy", "o_light", "o__h_", "o__l_", "o__lo", "o__hw", "o__lw", "o_=hw", "o_=lw"))
finish("north", W, merge(merge(merge(blue, oil), iron), dr.layout()), {"port4": lambda k: k.startswith("n_"), "iron2": lambda k: k.startswith("i_") and "comine2" not in k or "comine2" in k,
    "blue": lambda k: k.startswith("u_"), "oil": lambda k: k.startswith("o_")}, keep=hubs_ground())
# the first weeks run on basic oil: the same refineries, gas only
t = open(os.path.join(OUT, "oil.fkp")).read(); open(os.path.join(OUT, "oil_basic.fkp"), "w").write(t.replace("recipe=advanced-oil-processing", "recipe=basic-oil-processing"))
