"""Stage 7: what the raft carries to Vulcanus, the spider's ride, the landing, the rocks. Writes voyage.plan and camp.plan."""
from make_raft import *
from make_rocket import A6
bench = "bench" in sys.argv
def hands6(name, item, n, side):
    d_ = Draw(f"{name}_"); arm(d_, name, *HUBS[6], side, item, n, machine=None); save(d_.layout(), name); return f"  paste out/{name}.fkp @0,0 ghosts force"
CARGO = {"pumpjack": 1, "pipe-to-ground": 36, "pipe": 70, "assembling-machine-2": 3, "chemical-plant": 1, "electric-mining-drill": 2, "inserter": 11, "medium-electric-pole": 26, "offshore-pump": 1, "solar-panel": 6, "steam-turbine": 3,
         "steel-chest": 5, "storage-chest": 2, "transport-belt": 20, "steel-plate": 150, "electronic-circuit": 70, "refined-concrete": 40, "lubricant-barrel": 2, "roboport": 1, "construction-robot": 10}
kv = lambda d_: " ".join(f"{k}={v}" for k, v in d_.items()); SI = "x=-70 y=-34"
A6b = {**A6, "concrete": 80, "iron-stick": 40, "steel-plate": 10, "barrel": 2}
have = " and ".join(f"have {k} >= {v}" for k, v in CARGO.items() if k != "construction-robot")
LAND = (144, 62); LX = f"x={LAND[0]} y={LAND[1]}"
goods = {**{k: v for k, v in CARGO.items() if k != "construction-robot"}, "carbon": 150}
plan = ["# Stage 7 (written by make_voyage.py): loading the raft, the spider's ride, the landing on Vulcanus and its rocks.", "from sails_up",
 "on study repeat 1m when alert no-research do research electric-energy-accumulators worker-robots-storage-1 low-density-structure-productivity laser",
 "[ request @%d,%d requester-chest %s" % (*HUBS[6], asked(A6b)), hands6("h6rc", "refined-concrete", 40, "W"), "  recipe @-37,-21 assembling-machine-2 refined-concrete", "  when made refined-concrete >= 40",
 "  recipe @-34,-24 assembling-machine-2 lubricant-barrel", hands6("h6lb", "lubricant-barrel", 2, "N"), "  when made lubricant-barrel >= 2", "  recipe @-34,-24 assembling-machine-2 electric-engine-unit", hands6("h6ee", "electric-engine-unit", 260, "N"), "]",
 "["] + works.job("barrel", 2, {}) + works.job("roboport", 1, {"iron-gear-wheel": 45, "advanced-circuit": 45}) + works.job("cargo-landing-pad", 1, {"processing-unit": 10, "concrete": 200}) + ["]",
 "[ game --file spider.lua requests clear", "  game --file spider.lua go -20,0 -40,-24 -63,-26", "  at +3m", "  game --file spider.lua trash unrequested=yes", "  at +5m", "  game --file spider.lua trash unrequested=no",
 "  when " + have, "  asked: game --file lua/ask.lua hub=raft least=1 " + kv(CARGO), "  at +20m", "  game --file lua/route.lua name=raft nauvis:spidertron>0,firearm-magazine>1700 vulcanus:quiet>36000", "]",
 "on boards repeat 1m when done asked and stands spidertron >= 1 do game --file lua/spider.lua board %s ship=raft aboard=%s" % (SI, ",".join(f"{k}:{v}" for k, v in CARGO.items())),
 "on rides repeat 1m when done asked and stands spidertron < 1 do game --file lua/spider.lua launch %s platform=raft with=spidertron" % SI,
 "on drops repeat 1m when done asked and stands spidertron < 1 do game --file lua/spider.lua drop platform=raft over=vulcanus %s construction-robot=10" % LX,
 "on lands repeat 1m when done asked and stands spidertron < 1 do game --file spider.lua deploy surface=vulcanus %s radius=8 label=kit-spider" % LX,
 "[ when done asked and stands spidertron < 1", "  when arrived kit-spider", "  save landed", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "voyage.plan"), "w").write("\n".join(plan))
