"""Stage 5: the first line for real. Home robots build to x = 155; the spider lays the rest; two trains."""
from s4_trains import *
from spider import *
FAR = (155, -120, 330, 70)
def main(r):
    B = benches(r); Q = Quads(r, QUAD); w = Workshop(r, B, {"iron-gear-wheel": 150, "electronic-circuit": 150, "copper-cable": 100, "inserter": 30, "transport-belt": 60}); sp = Spider(r)
    S = town1.whole(); r.lay(S, "town 1")
    r.lua("game.forces.player.chart('nauvis',{{100,-120},{340,80}}) rcon.print(1)") if False else None
    w.until(lambda: not {k for k in w.needs() if k in w.g}, "parts for the line", limit=150 * MIN)
    r.save("s5a"); return w, sp
def spiderwork(r, w, sp):
    b = bill_of_ghosts(r, *FAR); r.say("far bill", b); sp.load(b)
    line = [(x, 23) for x in range(165, 236, 16)] + [(231, y) for y in range(6, -100, -16)] + [(243, -88), (247, -48), (262, -46), (280, -50), (298, -50)]
    sp.build(line); sp.build([(x, y) for y in (34, 50) for x in range(160, 214, 16)] + [(x, y) for y in (12,) for x in range(200, 160, -16)])
    r.say("left", r.ghosts()); r.save("s5b")
if __name__ == "__main__":
    r = Run(); r.load("s4a"); main(r)
