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
p2 = Draw("d_"); p2.put("pad2", "cargo-landing-pad", 40, -38, attrs="request_filters=" + js({"sections": [{"index": 1, "filters": [{"index": 1, "name": "space-science-pack", "quality": "normal", "comparator": "=", "count": 4000}]}]})); save(p2.layout(), "pad2")
# the raft smelted 37 plates a minute: nine rounds, and Vulcanus's sky takes about twice that (it came down to six guns there). Two furnaces take the white makers' places and hands
wl = Draw("f_")
for x in (-3, 0): wl.put("fur", "electric-furnace", x, 6); wl.put("less", "inserter", x - 1, 4, None, only_("iron-ore") + " " + when("iron-plate", "<", 400))
wl.put("less", "inserter", 4, 3, "W", only_("iron-plate") + " " + when("firearm-magazine", "<", 3000))
for x, chunk, product, n in ((-3, "metallic-asteroid-chunk", "iron-ore", 150), (0, "carbonic-asteroid-chunk", "carbon", 200), (3, "oxide-asteroid-chunk", "ice", 120)): wl.put("less", "inserter", x, -9, None, only_(chunk) + " " + when(product, "<", n))
save(wl.layout("less"), "raft_hands"); save(wl.layout("fur"), "raft_furnaces")
plan = ["# Stage 7 (written by make_voyage.py): loading the raft, the spider's ride, the landing on Vulcanus and its rocks.", "from sails_up",
 "[ decon -52,32,-35,38", "  decon -52,39,-32,41", "  decon -51,-35,-49,-32", "  at +90s", "  paste out/iron4.fkp @0,0 ghosts", "  paste out/iron4_poles.fkp @0,0 ghosts", "]",
 "[ when have steel-plate >= 900      # enough: the last ore goes to plates, and rests in the ground when their chest is full", "  paste out/ore_turn.fkp @0,0 ghosts force", "]",
 "paste out/pad2.fkp @0,0 ghosts force      # the white packs come down: they held eight of the hub's slots, no iron came in, and the press stopped at 644 rounds", "paste out/raft_hands.fkp @0,0 ghosts force on platform-1", "[ decon -4,5,1,7 on platform-1", "  at +40s", "  paste out/raft_furnaces.fkp @0,0 ghosts on platform-1", "]",
 "request @26,13 requester-chest iron-plate=60 steel-plate=60 iron-gear-wheel=40 electronic-circuit=40 pipe=40 stone-brick=20 steel-chest=5 advanced-circuit=5 assembling-machine-1=4",
 "[ request @%d,%d requester-chest %s" % (*HUBS[6], asked(A6b)), hands6("h6rc", "refined-concrete", 40, "W"), "  recipe @-37,-21 assembling-machine-2 refined-concrete", "  when made refined-concrete >= 40",
 "  recipe @-34,-24 assembling-machine-2 lubricant-barrel", hands6("h6lb", "lubricant-barrel", 2, "N"), "  when made lubricant-barrel >= 2", "  recipe @-34,-24 assembling-machine-2 electric-engine-unit", hands6("h6ee", "electric-engine-unit", 260, "N"), "]",
 "["] + works.job("barrel", 2, {}) + works.job("electric-furnace", 1, {"advanced-circuit": 10, "stone-brick": 20}) + works.job("roboport", 1, {"iron-gear-wheel": 45, "advanced-circuit": 45}) + ["  game --file lua/state.lua", "]",
 "[ game --file spider.lua requests clear", "  game --file spider.lua go -20,0 -40,-24 -63,-26", "  at +3m", "  game --file spider.lua trash unrequested=yes", "  at +5m", "  game --file spider.lua trash unrequested=no",
 "  when " + have, "  asked: game --file lua/ask.lua hub=raft least=1 " + kv(CARGO), "  at +20m", "  game --file lua/route.lua name=raft nauvis:spidertron>0,firearm-magazine>2000 vulcanus:quiet>36000", "]",
 "on boards repeat 1m when done asked and stands spidertron >= 1 do game --file lua/spider.lua board %s ship=raft aboard=%s" % (SI, ",".join(f"{k}:{v}" for k, v in CARGO.items())),
 "on rides repeat 1m when done asked and stands spidertron < 1 do game --file lua/spider.lua launch %s platform=raft with=spidertron" % SI,
 "on drops repeat 1m when done asked and stands spidertron < 1 do game --file lua/spider.lua drop platform=raft over=vulcanus %s construction-robot=10" % LX,
 "on lands repeat 1m when done asked and stands spidertron < 1 do game --file spider.lua deploy surface=vulcanus %s radius=8 label=kit-spider" % LX,
 "[ when done asked and stands spidertron < 1", "  when arrived kit-spider", "  save landed", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "voyage.plan"), "w").write("\n".join(plan))
# ---- camp.plan
half = lambda i: kv(dict(list(goods.items())[i::3]))
go = lambda x, y, m, then=(): [f"  game --file spider.lua go {x},{y}", "  at +5s", "  when arrived kit-spider", *then, f"  at +{m}s"]
rocks = ["  game --file lua/rocks.lua r=20"]
plan = ["# Stage 8 (written by make_voyage.py): the camp on Vulcanus. The spider unloads the raft's pods, clears rocks for their tungsten, builds the camp and its long acid pipe, and feeds the carbide plant.", "from landed", "[ decon -53,41,-53,49      # laid over it, the turned belt became a crossing and the old column dived under", "  at +40s", "  paste out/ore_turn.fkp @0,0 ghosts force      # the last ore goes to plates", "]",
 "[ game --file spider.lua drop platform=raft %s spiders=0 %s" % (LX, half(0)), "  at +35s", "  game --file spider.lua empty %s radius=10" % LX, "  at +10s", "  game --file spider.lua drop platform=raft %s spiders=0 %s" % (LX, half(1)), "  at +35s", "  game --file spider.lua empty %s radius=10" % LX, "  at +10s",
 "  game --file spider.lua drop platform=raft %s spiders=0 %s" % (LX, half(2)), "  at +10s", "  game --file lua/ask.lua hub=raft", "  game --file lua/route.lua name=raft nauvis:quiet>36000      # at once: over Vulcanus she fires 38 rounds a minute and makes 19", "  at +25s", "  game --file spider.lua empty %s radius=10" % LX, "  at +1m"]
for p in ((144, 62), (130, 72), (120, 55), (124, 36), (150, 34), (163, 38), (172, 50), (150, 76)): plan += go(*p, 90, rocks)
plan += ["  game --file lua/rocks.lua r=1", "  save rocks_cleared", "  c: paste out/camp.fkp @0,0 ghosts on vulcanus", "  paste out/camp_well.fkp @0,0 ghosts on vulcanus"]
for p in ((165, 60), (158, 48), (143, 42), (148, 34), (126, 32), (106, 30), (106, 10), (106, -10), (106, -30), (106, -12), (106, 10), (106, 30), (126, 32), (143, 42), (165, 60), (150, 48)): plan += go(*p, 60)
plan += ["  save camp_laid", *['  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 1 on vulcanus', '  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 2 on vulcanus', '  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 3 on vulcanus', '  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 4 on vulcanus', '  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 5 on vulcanus', '  carry tungsten-ore 50 in @153,45 --name steel-chest --slot 6 on vulcanus', '  carry carbon 50 in @153,45 --name steel-chest --slot 11 on vulcanus', '  carry carbon 50 in @153,45 --name steel-chest --slot 12 on vulcanus', '  carry carbon 50 in @153,45 --name steel-chest --slot 13 on vulcanus', '  carry steel-plate 100 in @147,45 --name steel-chest --slot 5 on vulcanus', '  carry electronic-circuit 60 in @147,45 --name steel-chest --slot 6 on vulcanus', '  carry refined-concrete 40 in @147,45 --name steel-chest --slot 7 on vulcanus', '  carry lubricant-barrel 2 in @135,45 --name steel-chest on vulcanus'], # a slot each: items carried into one chest otherwise claim the same slots and are not brought
 "  at +19m      # a condition reads the home surface only: the two foundries take 16 minutes", "  carry foundry 2 out @141,45 --name storage-chest on vulcanus      # the spider's own robots set them", "  at +40s", "  game --file spider.lua go 165,58", "  when built c", "  at +20m", "  game --file lua/camp_state.lua", "  save metal", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "camp.plan"), "w").write("\n".join(plan))
