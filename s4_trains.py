"""Stage 4: the last research for trains, the parts, and the first line: east iron by train into 48 furnaces."""
from s3_research import *
import town1
from town1 import N
from railkit import train
def prep(r):
    """While signals, circuits and big poles are still being studied, the parts already known."""
    B = benches(r); Q = Quads(r, QUAD); w = Workshop(r, B)
    r.lua("game.forces.player.research_queue={} rcon.print('queue emptied')")
    r.agenda = "automated-rail-transportation electric-energy-distribution-1 radar circuit-network automation-2 research-speed-1 stone-wall advanced-material-processing military military-2 fluid-handling oil-gathering military-science-pack".split(); r.study()
    w.want = {"iron-gear-wheel": 200, "electronic-circuit": 200, "copper-cable": 200, "transport-belt": 700, "inserter": 200, "rail": 620, "fast-inserter": 40, "stone-furnace": 50, "electric-mining-drill": 26, "steel-chest": 36, "engine-unit": 40, "fast-underground-belt": 2, "pipe": 150}
    w.until(lambda: r.known("circuit-network") and r.known("electric-energy-distribution-1") and r.known("radar"), "the last studies for trains", limit=180 * MIN)
    r.save("s4a"); r.say({k: v for k, v in r.stock().items() if v > 1}); return w
if __name__ == "__main__":
    r = Run(); r.load("s3b"); prep(r)
