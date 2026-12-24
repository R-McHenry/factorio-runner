"""Stage 10: the blue works on the line: 22 blue packs a minute."""
from s9_blue import *
from guard import Guard
import works
SHELF = {"transport-belt": 700, "underground-belt": 40, "inserter": 60, "fast-inserter": 50, "long-handed-inserter": 24, "medium-electric-pole": 50, "assembling-machine-2": 18, "splitter": 6, "steel-chest": 14, "passive-provider-chest": 3, "arithmetic-combinator": 6, "constant-combinator": 1, "radar": 1, "gun-turret": 60, "piercing-rounds-magazine": 900, "electronic-circuit": 200, "iron-gear-wheel": 150, "copper-cable": 200, "chemical-science-pack": 40, "advanced-circuit": 40, "engine-unit": 40}
def main(r):
    w = Workshop(r, benches(r), SHELF); w.benches.remove(6); w.speed = .75; r.agenda = ["advanced-oil-processing", "construction-robotics", "low-density-structure", "laser", "laser-turret"]
    sp = Spider(r); g = Guard(r, w, sp); hook = g.look
    P = {k: v for k, v in SHELF.items() if v and k not in ("chemical-science-pack", "advanced-circuit", "engine-unit", "electronic-circuit", "iron-gear-wheel", "copper-cable")}
    w.until(lambda: not {k for k in P if r.stock(k) < P[k]}, "parts for the works", limit=120 * MIN, hook=hook)
    sp.unload()
    for i in (2, 3, 5): x, y = w.B.plots[i]; r.decon(x, y, x + 6, y + 2); w.benches.remove(i); w.B.job.pop(i, None)
    r.decon(110, 14, 112, 16, ["train-stop"]); r.wait(lambda: r.stock("requester-chest") >= 0 and r.stock("train-stop") >= 1, "a depot lifted", limit=5 * MIN)
    g.sheets = {**SHEETS, "town 1": works.town_now}; g.__dict__.pop("_d", None)
    r.go(40 * SEC); r.paste("out/blue.fkp"); r.lay(works.hook(), "the works on the line"); r.splice(works.PLATES)
    w.want = {k: SHELF[k] for k in ("electronic-circuit", "iron-gear-wheel", "copper-cable")}
    w.until(lambda: r.ghosts()["_"] == 0, "the works", limit=60 * MIN, hook=hook); r.say(r.ghosts())
    g.look(True); return w, g
def run_blue(r, w, g):
    """The works runs, packs come, robots learned."""
    r.agenda = ["advanced-oil-processing", "construction-robotics", "low-density-structure", "fluid-handling", "lubricant", "electric-engine", "robotics", "processing-unit", "rocket-fuel", "advanced-material-processing-2", "logistic-robotics", "concrete", "rocket-silo"]
    r.lua("game.forces.player.cancel_current_research() rcon.print(1)"); r.study(); w.want = {"gun-turret": 50, "piercing-rounds-magazine": 700, "electronic-circuit": 200, "iron-gear-wheel": 150, "copper-cable": 200, "roboport": 2}
    t = r.tick; n = r.made("chemical-science-pack"); w.until(lambda: r.tick - t > 40 * MIN, "forty minutes of blue", hook=g.look); r.say("blue packs", r.made("chemical-science-pack") - n, "left to learn", r.agenda)
if __name__ == "__main__":
    r = Run(); r.load("s9a"); w, g = main(r); r.save("s10a"); run_blue(r, w, g); r.save("s10b")
