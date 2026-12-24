"""Stage 13: the lights. The reactor had stopped on its own spent cells; they leave by a hand now, and coal steam carries the load."""
from s12_district import *
import power
def relight(r, sp):
    """With the grid dead only the spider has power: it lifts a spare hand and a chest and sets them at the reactor."""
    sp.walk((-12, 2)); r.decon(-19, 11, -17, 13, ["fast-inserter"]); r.decon(-17, 18, -16, 19, ["passive-provider-chest"])
    r.wait(lambda: sp.trunk().get("passive-provider-chest", 0) and sp.trunk().get("fast-inserter", 0), "a hand and a chest", every=3 * SEC, limit=2 * MIN); sp.walk((-20, -10)); r.lay(power.spent(), "a hand for the spent cells"); sp.build([(-18, -6)]); r.go(3 * MIN); r.say(power.state(r))
def coal(r, sp, w, g):
    r.lay(power.south_row(r), "six boilers"); r.decon(5, 36, 31, 41, ["stone-furnace", "inserter", "fast-inserter", "transport-belt", "medium-electric-pole", "long-handed-inserter", "splitter", "burner-inserter"])
    w.want = {"steam-engine": 15, "boiler": 8}; w.until(lambda: r.ghosts().get("steam-turbine", 0) + r.ghosts().get("boiler", 0) == 0, "six boilers", limit=40 * MIN, hook=g.look); r.say(power.state(r))
    w.until(lambda: r.stock("steam-engine") >= 12 and r.stock("boiler") >= 8, "engines", limit=90 * MIN, hook=g.look); w.want = {}; r.lay(power.north_row(), "eight boilers more")
    w.until(lambda: r.ghosts().get("steam-engine", 0) + r.ghosts().get("boiler", 0) == 0, "eight boilers", limit=60 * MIN, hook=g.look); r.go(2 * MIN); r.say(power.state(r), wires_ok(r)); r.save("s13p")
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "s12p"; r, sp, w, g = begin(a, {})
    r.agenda = list(LEARN); coal(r, sp, w, g)
