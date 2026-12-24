"""Stage 9's orders: town.plan (from metal), the raft's second trip and the town it builds. Reads out/town_bill.json (make_town.py)."""
import json, make_voyage as Y
from make_voyage import *
from make_town import LIFT, CAMP, CAT as _c
GOODS = json.load(open(os.path.join(OUT, "town_goods.json"))); FIRST = {"cargo-landing-pad": 1, "roboport": 1, "inserter": 1, "medium-electric-pole": 8}
G2 = {k: GOODS.get(k, 0) + FIRST.get(k, 0) for k in {**GOODS, **FIRST} if k != "carbon"}
f7 = Draw("f_")
# the hub has 59 slots: rounds and carbon had taken 34 of them and the cargo did not fit
for x, chunk, product, n in ((-3, "metallic-asteroid-chunk", "iron-ore", 60), (0, "carbonic-asteroid-chunk", "carbon", 260), (3, "oxide-asteroid-chunk", "ice", 80)): f7.put("c", "inserter", x, -9, None, only_(chunk) + " " + when(product, "<", n))
f7.put("c", "inserter", 4, 3, "W", only_("iron-plate") + " " + when("firearm-magazine", "<", 1800))
for x in (-4, -1, 2): f7.put("c", "inserter", x, 4, None, only_("iron-ore") + " " + when("iron-plate", "<", 60))
save(f7.layout(), "raft_carbon")
p3 = Draw("d_"); p3.put("pad3", "cargo-landing-pad", 40, -38, attrs=asks_attr({"space-science-pack": 4000, "iron-ore": 200, "ice": 230, "iron-plate": 140, "space-platform-foundation": 8, "refined-concrete": 51})); save(p3.layout(), "pad3")      # the pad takes the ore and ice that hold the hub's slots
R_ = world("raft"); TANK = {k for k, e in R_.entities.items() if e.name == "storage-tank" and (20, -26) in {tuple(c) for c in R_.cells(CAT, e)}}; assert len(TANK) == 1; save(only(R_, TANK), "gas_tank")
base5 = {"iron-plate": 60, "steel-plate": 60, "iron-gear-wheel": 40, "electronic-circuit": 40, "pipe": 40, "stone-brick": 20, "steel-chest": 10, "advanced-circuit": 10, "assembling-machine-1": 4}
def job(h, side, item, n, asks, base, machine="assembling-machine-2"):
    """An arm of a home hub makes ITEM until N lie in stock."""
    dr = Draw(f"j{h}{side}_"); arm(dr, item, *HUBS[h], side, item, n, machine=machine, hand="fast-inserter"); f = f"job_h{h}{side.lower()}_{item}"; save(dr.layout(), f); x, y = HUBS[h]
    return ["  decon %d,%d,%d,%d" % armbox(h, side), "  at +40s", f"  request @{x},{y} requester-chest {asked({**base, **asks})}", f"  paste out/{f}.fkp @0,0 ghosts", f"  when have {item} >= {n}"]
ABOARD = lambda a: ",".join(f"{k}>{v - 1}" for k, v in a.items())      # `loaded` never holds: a hub asks for repair packs of itself
def tour(stops, wait, rocks_=False): return [l for p in stops for l in go(*p, wait, ["  game --file lua/rocks.lua r=20"] if rocks_ else ())]
PARK, PIT = (146, 24), (150, 21)
lifts = [f"  decon {x},{y},{x},{y} on vulcanus" for x, y in sorted(min(tuple(c) for c in CAMP.cells(CAT, CAMP.entities[k])) for k in LIFT)]
TOWN = ("town_poles_a", "town_poles_b", "town", "town_well", "town_pad")
haves = " and ".join(f"have {k} >= {v}" for k, v in G2.items() if k not in ("logistic-robot", "construction-robot"))
WELL = ["  game --file spider.lua requests pumpjack=1 solar-panel=2 pipe=12 medium-electric-pole=2      # the wells stand outside every roboport", "  at +60s"]
# the ore of the first tour makes four foundries: metal first, then copper, then what they feed. Each pair is drawn when the one before it stands
T_ = read_layout(os.path.join(OUT, "town.fkp")); FD = {min(tuple(c) for c in T_.cells(CAT, e)): k for k, e in T_.entities.items() if e.name == "foundry"}; assert len(FD) == 6, FD
def _near(*at_): return {FD[min(FD, key=lambda q: abs(q[0] + 2 - x) + abs(q[1] + 2 - y))] for x, y in at_}
PAIRS = {"town_f1": _near((140, 30), (131, 30)), "town_f2": _near((139, 23), (131, 23)), "town_f3": _near((122, 23), (122, 30))}; assert len(set().union(*PAIRS.values())) == 6
WANT = {k for k, e in T_.entities.items() if e.name == "requester-chest" and set(tuple(c) for c in T_.cells(CAT, e)) & {(117, 27), (113, 38)}}; assert len(WANT) == 2
save(only(T_, WANT), "town_asks"); save(only(T_, set(T_.entities) - set(FD.values()) - WANT), "town_rest")      # those two chests ask for the circuits and steel the foundries are made of: they wait; [save(only(T_, v), k) for k, v in PAIRS.items()]
unghost = [f"  decon {x},{y},{x + 4},{y + 4} on vulcanus" for x, y in sorted(FD)] + ["  decon 117,27,117,27 on vulcanus", "  decon 113,38,113,38 on vulcanus"]
TOUR2 = [(146, 24), (74, -40), (62, -84), (62, -108), (100, -100), (140, -98), (180, -100), (220, -98), (220, -62), (258, -22), (258, 22), (258, 60), (222, 60), (180, 57)]
def land(when_):
    """The pods come down, the pad is set and takes the raft's goods, the town builds itself and the odd things go into its chests."""
    out = ["on unloads repeat 1m %sdo game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=%d y=%d first=%s goods=%s" % (when_, *PIT, ",".join(f"{k}:{v}" for k, v in FIRST.items()), ",".join(k for k in G2)),
     "on empties repeat 1m %sdo game --file spider.lua empty x=%d y=%d radius=10      # its robots reach 21 tiles and the order is refused past that" % (when_, *PIT),
     "[ when built padded", "  at +5m"] + lifts + unghost + ["  at +40s", "  paste out/town_rest.fkp @0,0 ghosts on vulcanus      # the taps on the acid main: the camp's old pieces stood in their places the first time",
     "  f1: paste out/town_f1.fkp @0,0 ghosts on vulcanus", "  when built f1", "  f2: paste out/town_f2.fkp @0,0 ghosts on vulcanus", "  when built f2", "  paste out/town_f3.fkp @0,0 ghosts on vulcanus", "  paste out/town_asks.fkp @0,0 ghosts on vulcanus", "]",
     "[ when built padded", "  at +6m"] + [f"  upgrade @{x},{y} steel-chest passive-provider-chest on vulcanus" for x, y in ((159, 62), (172, 58))]
    fill = lambda n, m: [f"  carry tungsten-ore 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(1, n + 1)] + [f"  carry carbon 50 in @153,45 --name steel-chest --slot {k} on vulcanus" for k in range(20, 20 + m)]
    out += ["  at +10m"] + tour([(150, 48)], 5) + WELL + fill(8, 4) + \
     ["  carry steel-plate 100 in @147,45 --name steel-chest --slot 11 on vulcanus", "  carry steel-plate 50 in @147,45 --name steel-chest --slot 12 on vulcanus", "  carry electronic-circuit 150 in @147,45 --name steel-chest --slot 14 on vulcanus", "  carry refined-concrete 100 in @147,45 --name steel-chest --slot 15 on vulcanus", "  carry lubricant-barrel 2 in @135,45 --name steel-chest on vulcanus",
      "  save town_laid", "  at +60s", "  game --file spider.lua trash stone iron-ore copper-ore sulfur"] + tour([(146, 24), (102, 14), (104, -28)], 5) + ["  at +90s"] + \
     ["  # round again for the tungsten of two foundries more and the first drills"] + tour(TOUR2, 110, True) + tour([(150, 48)], 5) + fill(16, 8) + \
     ["  at +20m", "  game --file lua/camp_state.lua", "  save town_stands", "  stop", "]", "end 3000m", ""]
    return out
plan = (["# Stage 9 (written by make_growth.py): a wide tour for tungsten, the raft's second trip, the town on Vulcanus.", "from metal",
 "paste out/raft_carbon.fkp @0,0 ghosts force on platform-1", "game --file lua/ask.lua hub=raft",
 "research repair-pack military-2", "paste out/pad3.fkp @0,0 ghosts force",
 "decon -8,-27,-6,-25      # the light oil's cracker: gas is what there is too much of",
 "[ decon 19,-27,21,-25      # full of gas, it stopped the refineries, and with them the light oil and the rockets' fuel: taken down and set again it is empty", "  at +40s", "  paste out/gas_tank.fkp @0,0 ghosts", "]",
 "[ decon -52,43,-50,45      # the last iron: a dead drill out of the way of five new ones (make_iron5.py)", "  at +40s", "  paste out/iron5_poles.fkp @0,0 ghosts force", "  paste out/iron5.fkp @0,0 ghosts", "]",
 "[ at +5s"] + job(7, "W", "electric-furnace", 2, {"advanced-circuit": 10, "stone-brick": 20}, A7) + job(7, "W", "cargo-landing-pad", 1, {"processing-unit": 10, "concrete": 200}, A7) + \
 job(7, "W", "chemical-plant", 2, {"iron-gear-wheel": 20, "electronic-circuit": 20, "pipe": 20}, A7) + job(7, "W", "offshore-pump", 1, {"iron-gear-wheel": 10, "electronic-circuit": 10, "pipe": 10}, A7) + job(7, "W", "roboport", 3, {"iron-gear-wheel": 45, "advanced-circuit": 45}, A7) + job(7, "W", "barrel", 3, {}, A7) + ["  game --file lua/now.lua", "]",
 "[ at +5s"] + job(5, "E", "steel-chest", 40, {}, base5) + job(5, "E", "repair-pack", 100, {}, base5) + ["  game --file lua/now.lua", "]",
 "[ at +10s"] + job(5, "S", "requester-chest", 12, {}, base5) + job(5, "S", "passive-provider-chest", 16, {}, base5) + ["  game --file lua/now.lua", "]",
 "[ at +5s", "  request @%d,%d requester-chest %s" % (*HUBS[6], asked({**A6b, "barrel": 3})), hands6("h6rc2", "refined-concrete", 125, "W"), hands6("h6lb2", "lubricant-barrel", 3, "N"), "  when have lubricant-barrel >= 3", "  recipe @-34,-24 assembling-machine-2 electric-engine-unit", hands6("h6ee", "electric-engine-unit", 260, "N"), "]",
 *[f"carry logistic-robot 14 out @{x},{y} --name roboport" for x, y in ((-28, 29), (8, 8), (-58, -22))], *[f"carry construction-robot 6 out @{x},{y} --name roboport" for x, y in ((-28, 29), (8, 8), (-58, -22))],
 "loaded: game --file lua/route.lua name=raft nauvis:" + ABOARD(G2) + ",firearm-magazine>1750 vulcanus:quiet>36000",
 "on topups repeat 1m when done loaded do game --file lua/topup.lua platform=raft x=-70 y=-34 " + kv(G2) + "      # mixed rockets, filled by robots",
 "# the spider: rocks for tungsten first, then the town's ghosts, then it waits where the pods come down",
 "[ at +10s"] + tour([(102, 14), (102, -42), (74, -22), (74, -58), (114, -54), (158, -50), (170, -26), (128, 24), (112, 32), (118, 38), (140, 28), (160, 28)], 110, True) + tour([PARK], 10) + ["  game --file spider.lua trash stone iron-ore copper-ore      # the rocks filled the trunk, and its robots could take nothing more"] +
 [f"  {'padded: ' if f == 'town_pad' else ''}paste out/{f}.fkp @0,0 ghosts on vulcanus" for f in TOWN] + ["  save toured", "]",
 ] + land("when done loaded "))
open(os.path.join(HERE, "town.plan"), "w").write("\n".join(plan))

top = [l for l in plan if l.startswith(("loaded:", "on topups"))]; assert len(top) == 2
open(os.path.join(HERE, "land.plan"), "w").write("\n".join(["# town.plan's second half alone, from a save (aboard) made while the raft was loading: how the real run went on after the landing was rewritten.", "from aboard"] + top + ["padded: paste out/town_pad.fkp @0,0 ghosts on vulcanus"] + land("when done padded ")))
