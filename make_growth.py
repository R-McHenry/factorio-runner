"""Stage 9's orders: town.plan (from metal), the raft's second trip and the town it builds. Reads out/town_bill.json (make_town.py)."""
import json, make_voyage as Y
from make_voyage import *
from make_town import LIFT, CAMP, CAT as _c
BILL = json.load(open(os.path.join(OUT, "town_bill.json")))
B2 = {k: v for k, v in BILL.items() if k not in ("foundry", "rocket-silo")}
EXTRA = {"refined-concrete": 120, "lubricant-barrel": 3, "steel-plate": 300, "electronic-circuit": 180, "logistic-robot": 30, "construction-robot": 10}
G2 = {**B2, **EXTRA}
f7 = Draw("f_")
f7.put("c", "inserter", 0, -9, None, only_("carbonic-asteroid-chunk") + " " + when("carbon", "<", 400)); save(f7.layout(), "raft_carbon")
base5 = {"iron-plate": 60, "steel-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 40, "pipe": 40, "stone-brick": 20, "steel-chest": 10, "advanced-circuit": 10, "assembling-machine-1": 4}
def job(h, side, item, n, asks, base, machine="assembling-machine-2"):
    """An arm of a home hub makes ITEM until N lie in stock."""
    dr = Draw(f"j{h}{side}_"); arm(dr, item, *HUBS[h], side, item, n, machine=machine, hand="fast-inserter"); f = f"job_h{h}{side.lower()}_{item}"; save(dr.layout(), f); x, y = HUBS[h]
    return ["  decon %d,%d,%d,%d" % armbox(h, side), "  at +40s", f"  request @{x},{y} requester-chest {asked({**base, **asks})}", f"  paste out/{f}.fkp @0,0 ghosts", f"  when have {item} >= {n}"]
def tour(stops, wait, rocks_=False): return [l for p in stops for l in go(*p, wait, ["  game --file lua/rocks.lua r=20"] if rocks_ else ())]
PARK, PIT = (146, 24), (150, 21)
lifts = [f"  decon {x},{y},{x},{y} on vulcanus" for x, y in sorted(min(tuple(c) for c in CAMP.cells(CAT, CAMP.entities[k])) for k in LIFT)]
TOWN = ("town_poles_a", "town_poles_b", "town", "town_well", "town_pad")
haves = " and ".join(f"have {k} >= {v}" for k, v in G2.items() if k not in ("logistic-robot", "construction-robot"))
plan = (["# Stage 9 (written by make_growth.py): a wide tour for tungsten, the raft's second trip, the town on Vulcanus.", "from metal",
 "paste out/raft_carbon.fkp @0,0 ghosts force on platform-1", "game --file lua/ask.lua hub=raft",
 "[ at +5s"] + job(7, "W", "electric-furnace", 2, {"advanced-circuit": 10, "stone-brick": 20}, A7) + job(7, "W", "steam-turbine", 6, {"iron-gear-wheel": 100, "pipe": 60}, A7) + job(7, "W", "cargo-landing-pad", 1, {"processing-unit": 10, "concrete": 200}, A7) + \
 job(7, "W", "chemical-plant", 2, {"iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 20}, A7) + job(7, "W", "offshore-pump", 1, {"iron-gear-wheel": 10, "electronic-circuit": 10, "pipe": 10}, A7) + job(7, "W", "barrel", 3, {}, A7) + ["]",
 "[ at +5s"] + job(5, "E", "steel-chest", 40, {}, base5) + ["]",
 "[ at +10s"] + job(5, "S", "requester-chest", 12, {}, base5) + job(5, "S", "passive-provider-chest", 16, {}, base5) + ["]",
 "[ at +5s", "  request @%d,%d requester-chest %s" % (*HUBS[6], asked({**A6b, "barrel": 3})), hands6("h6rc2", "refined-concrete", 125, "W"), hands6("h6lb2", "lubricant-barrel", 3, "N"), "  when have lubricant-barrel >= 3", "  recipe @-34,-24 assembling-machine-2 electric-engine-unit", hands6("h6ee", "electric-engine-unit", 260, "N"), "]",
 "carry logistic-robot 20 out @-28,29 --name roboport", "carry logistic-robot 10 out @8,8 --name roboport", "carry construction-robot 10 out @-23,-28 --name roboport",
 "[ when " + haves, "  loaded: game --file lua/ask.lua hub=raft least=1 " + kv({**G2, "carbon": 0} if 0 else G2), "  game --file lua/route.lua name=raft nauvis:loaded,firearm-magazine>1900 vulcanus:quiet>36000", "]",
 "# the spider: rocks for tungsten first, then the town's ghosts, then it waits where the pods come down",
 "[ at +10s"] + tour([(102, 14), (102, -42), (74, -22), (74, -58), (114, -54), (158, -50), (170, -26), (128, 24), (112, 32), (118, 38), (140, 28), (160, 28)], 110, True) + tour([PARK], 10) +
 [f"  paste out/{f}.fkp @0,0 ghosts on vulcanus" for f in TOWN] + ["  save toured", "]",
 "on unloads repeat 1m when done loaded do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=%d y=%d keep=100 carbon=300 %s" % (*PIT, kv(G2)),
 "on empties repeat 1m when done loaded do game --file spider.lua empty x=%d y=%d radius=30" % PIT,
 "[ when stands requester-chest >= 1 on vulcanus", "  at +2m"] + lifts + [f"  upgrade @{x},{y} steel-chest passive-provider-chest on vulcanus" for x, y in ((159, 62), (172, 58))]
R2 = [(128, 26), (116, 27), (112, 34), (124, 38), (106, -30), (124, 38), (138, 29), (160, 30), (166, 38), (168, 54), (167, 66)]
plan += tour(R2, 80) + tour(R2, 40) + tour([(150, 48)], 5) + [
 "  carry logistic-robot 15 in @122,38 --name roboport on vulcanus", "  carry logistic-robot 15 in @171,41 --name roboport on vulcanus", "  carry construction-robot 5 in @171,41 --name roboport on vulcanus"] + \
 [f"  carry tungsten-ore 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(1, 13)] + [f"  carry carbon 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(20, 26)] + \
 [f"  carry steel-plate 100 in @147,45 --name steel-chest --slot {k} on vulcanus" for k in (11, 12, 13)] + ["  carry electronic-circuit 180 in @147,45 --name steel-chest --slot 14 on vulcanus", "  carry refined-concrete 100 in @147,45 --name steel-chest --slot 15 on vulcanus", "  carry refined-concrete 20 in @147,45 --name steel-chest --slot 16 on vulcanus", "  carry lubricant-barrel 3 in @135,45 --name steel-chest on vulcanus"] + \
 ["  save town_laid", "  when made foundry >= 5", "  at +20m", "  game --file lua/camp_state.lua", "  save town_stands", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "town.plan"), "w").write("\n".join(plan))
