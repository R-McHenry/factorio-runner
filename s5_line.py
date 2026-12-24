"""Stage 5: the first line for real. Home robots build to x = 155; the spider lays the rest; two trains."""
from s4_trains import *
from spider import *
AGENDA2 = "fluid-handling oil-gathering electric-energy-accumulators military military-2 stone-wall military-science-pack physical-projectile-damage-1 weapon-shooting-speed-1 solar-energy fluid-wagon concrete research-speed-2 landfill physical-projectile-damage-2 weapon-shooting-speed-2 gate heavy-armor".split()
FAR = (155, -120, 330, 70)
def main(r):
    B = benches(r); Q = Quads(r, QUAD); w = Workshop(r, B, {"iron-gear-wheel": 150, "electronic-circuit": 150, "copper-cable": 100, "inserter": 30, "transport-belt": 60}); sp = Spider(r)
    r.agenda = list(AGENDA2); r.study()
    # nothing can be drawn on ground nobody has seen: the spider walks the route first
    sp.walk((120, 23), (231, 23), (231, -95), (300, -50), (300, 30), (200, 40), (100, 45), (14, 4)); r.say("route seen")
    S = town1.whole(); r.lay(S, "town 1")
    w.until(lambda: not {k for k in w.needs() if k in w.g}, "parts for the line", limit=150 * MIN)
    r.save("s5a"); return w, sp
def spiderwork(r, w, sp):
    b = bill_of_ghosts(r, *FAR); r.say("far bill", b); sp.load(b)
    line = [(x, 23) for x in range(165, 236, 16)] + [(231, y) for y in range(6, -100, -16)] + [(243, -88), (247, -48), (262, -46), (280, -50), (298, -50)]
    sp.build(line); sp.build([(x, y) for y in (34, 50) for x in range(160, 214, 16)] + [(x, y) for y in (12,) for x in range(200, 160, -16)])
    r.say("left", r.ghosts()); r.save("s5b")
if __name__ == "__main__":
    r = Run(); r.load("s4a"); w, sp = main(r); spiderwork(r, w, sp)
