"""Stage 4: taps for the robots, the wet hub (6), the works hub (7), the silo. Writes rocket.plan."""
from isle import *
W = world("iron3"); dr = Draw("r_"); S = "storage-chest"
def tap(part, x, y, face, item, n, chest=S):
    """A hand that lifts one item off a belt that carries two, up to a stock."""
    a, b = {"W": (1, 0), "E": (-1, 0), "S": (0, -1), "N": (0, 1)}[face]
    dr.put(part, "inserter", x, y, face, "use_filters=true filters=" + js([{"index": 1, "name": item, "quality": "normal", "comparator": "="}]) + " " + limit_attr(item, n)); dr.put(part, chest, x + a, y + b)
tap("taps", 58, -42, "E", "advanced-circuit", 300, chest="passive-provider-chest"); tap("taps", 58, -40, "E", "engine-unit", 100, chest="passive-provider-chest")
tap("taps", 13, -13, "N", "plastic-bar", 400)
tap("ectap", 41, 35, "W", "electronic-circuit", 1200)      # the green-science circuits, idle whenever the labs have enough
# the processing units' works: circuits off the belts' ends, acid from sulfur and a chest of iron, the unit alone goes by robot
one = lambda item: "use_filters=true filters=" + js([{"index": 1, "name": item, "quality": "normal", "comparator": "="}])
for y in (-47, -46, -45): dr.put("pus", "transport-belt", 78, y, "S")
dr.put("pus", "fast-inserter", 79, -45, "W", one("electronic-circuit")); dr.put("pus", "inserter", 79, -43, "W", one("advanced-circuit"))
dr.put("pus", "inserter", 80, -42, "N", limit_attr("processing-unit", 260)); dr.put("pus", S, 80, -41)
dr.put("pus", "inserter", 80, -40, "W", one("sulfur")); dr.put("pus", "inserter", 84, -39, "E"); dr.put("pus", "steel-chest", 85, -39)
A6 = {"electronic-circuit": 100, "advanced-circuit": 10, "engine-unit": 10, "stone-brick": 40, "iron-ore": 10, "solid-fuel": 40}
A7 = {"copper-plate": 120, "steel-plate": 100, "plastic-bar": 30, "copper-cable": 80}
hub(dr, "h6", *HUBS[6], A6, chest=S); hub(dr, "h7", *HUBS[7], A7, chest=S)
arm(dr, "h6a", *HUBS[6], "E", "processing-unit", 260, machine=None, hand="fast-inserter"); arm(dr, "h6a", *HUBS[6], "S", "rocket-fuel", 100, machine=None)
arm(dr, "h6a", *HUBS[6], "W", "concrete", 1400, machine=None); arm(dr, "h6a", *HUBS[6], "N", "electric-engine-unit", 260, machine=None)
arm(dr, "h7e", *HUBS[7], "E", "low-density-structure", 150, machine="assembling-machine-2", hand="fast-inserter"); arm(dr, "h7s", *HUBS[7], "S", "space-platform-foundation", 200, machine="assembling-machine-2", hand="fast-inserter")
arm(dr, "h1w", *HUBS[1], "W", "electronic-circuit", 1200, hand="fast-inserter"); arm(dr, "h1s", *HUBS[1], "S", "copper-cable", 600)
for h in (6, 7):
    for c in hub_poles(*HUBS[h]): dr.put("hpoles", "medium-electric-pole", *c)
dr.put("port5", "roboport", -58, -22)
SX, SY = -70, -34
dr.put("silo", "rocket-silo", SX, SY, attrs="recipe=rocket-part use_transitional_requests=true")
dr.put("silofeed", "requester-chest", SX + 6, SY, attrs=asks_attr({"low-density-structure": 20, "processing-unit": 20, "rocket-fuel": 20})); dr.put("silofeed", "fast-inserter", SX + 5, SY, "E")
W = drop(W, cells(dr.layout("h1w", "h1s")))
wet = routed("rocket.fk", "w_", W, window=(-48, -40, -20, -10), hands=("inserter",), keep=rect(-38, -25, -30, -17) | cells(dr.layout()), reserve=False)
puw = routed("pu.fk", "v_", merge(W, wet), window=(79, -47, 90, -34), hands=("inserter",), keep=cells(dr.layout()), reserve=False)
f = {p: (lambda k, p=p: k.startswith("r_" + p + "_")) for p in dr.parts if p != "hpoles"}
finish("rocket", W, merge(merge(wet, puw), dr.layout()), {**f, "puw": lambda k: k.startswith("v_"), "wet": lambda k: True}, keep=hubs_ground())
b = open(os.path.join(OUT, "brick.fkp")).read().replace('"constant":300', '"constant":900'); open(os.path.join(OUT, "brick2.fkp"), "w").write(b)
P = lambda *fs: [f"  paste out/{f}.fkp @0,0 ghosts" for f in fs]
works = Jobs(7, "W", A7)
five = Jobs(5, "S", {"iron-plate": 60, "steel-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 40, "pipe": 40, "stone-brick": 20}, machine="assembling-machine-1"); six = Jobs(5, "E", five.base, machine="assembling-machine-1")
plan = ["# Stage 4 (written by make_rocket.py). The wet hub, the works hub, the silo and its first rockets.", "from silo_known",
  "on study repeat 1m when alert no-research do research inserter-capacity-bonus-2 research-speed-1 research-speed-2 solar-energy worker-robots-speed-2 mining-productivity-1 landfill worker-robots-storage-1 mining-productivity-2",
  "[ paste out/rocket_poles.fkp @0,0 ghosts"] + P("taps", "port5", "ectap") + ["  when made advanced-circuit >= 1", "  at +1m"] + P("h1w", "h1s", "brick2") + ["  upgrade @-10,7 assembling-machine-1 assembling-machine-2", "  upgrade @-7,10 assembling-machine-1 assembling-machine-2",
  "  at +5m", *[f"  upgrade @{x},{y} assembling-machine-1 assembling-machine-2" for x, y in ((39, 35), (28, 37), (59, -47), (54, -48), (52, -45))],
  "]",
  "[ at +1m      # logistic chests can be made now: steel chests at hub 5's east arm, storage chests at its south"] + six.job("steel-chest", 12, {}, fresh=True) + five.job("storage-chest", 12, {"steel-chest": 5, "advanced-circuit": 5}, fresh=True, wait=False) + ["]",
  "[ at +2m"] + P("h6") + ["  w: paste out/wet.fkp @0,0 ghosts"] + P("h6a", "h7", "h7e") + ["  when built w and made concrete >= 1300", "  decon %d,%d,%d,%d      # its requester goes to the silo" % (1, 24, 11, 25), "]",
  "[ when made steel-chest >= 12"] + ["  pus: paste out/pus.fkp @0,0 ghosts"] + P("puw") + ["  when built pus", "  carry iron-plate 200 in @85,-39 --name steel-chest", "]",
  "[ when made electric-engine-unit >= 200 and made processing-unit >= 200 and made concrete >= 1000"] + works.job("rocket-silo", 1, {"steel-plate": 1000, "concrete": 1000, "pipe": 100, "processing-unit": 200, "electric-engine-unit": 200}) + ["  s: paste out/silo.fkp @0,0 ghosts", "  when built s"] + P("silofeed", "h7s") + ["  save silo_stands"] + \
  works.job("cargo-landing-pad", 1, {"processing-unit": 10, "concrete": 200}) + works.job("space-platform-starter-pack", 1, {"processing-unit": 20, "space-platform-foundation": 60}) + ["  save pack_made", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "rocket.plan"), "w").write("\n".join(plan))
