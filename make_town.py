"""Stage 9: the town on Vulcanus, fed by the raft's second trip: copper, steel, cable and circuits, processing units, concrete, a landing pad, a silo."""
import make_vulcan as V, isle
from make_vulcan import *
V.on_vulcanus(); RQ, PV = "requester-chest", "passive-provider-chest"; CAMP = read_layout(os.path.join(OUT, "world_camp.fkp"))
d = Draw("w_"); H = lambda x, y, f, a="": d.put("c", "inserter", x, y, f, a); FH = lambda x, y, f: d.put("c", "fast-inserter", x, y, f)
ask = lambda x, y, **k: d.put("c", RQ, x, y, attrs=asks_attr({n.replace("_", "-"): c for n, c in k.items()}))
give = lambda x, y: d.put("c", PV, x, y)
# melters: calcite on the west side, stone out above or below
ask(135, 23, calcite=50); H(136, 23, "W"); H(139, 26, "N"); give(139, 27)
ask(136, 30, calcite=50); H(137, 30, "W"); H(141, 27, "S"); give(141, 26)
FH(131, 20, "S"); give(131, 19)                                    # copper plates
FH(131, 27, "S"); give(131, 26)                                    # steel
H(122, 26, "N"); give(122, 27)                                     # spare cable
# circuits straight off the cable foundry
FH(119, 23, "E"); d.put("c", "assembling-machine-2", 117, 23, attrs="recipe=electronic-circuit"); ask(117, 20, iron_plate=100); H(117, 21, "N"); H(117, 25, "N"); give(117, 26)
FH(122, 20, "S"); d.put("c", "assembling-machine-2", 122, 18, attrs="recipe=electronic-circuit"); ask(119, 18, iron_plate=100); H(120, 18, "W"); H(124, 18, "W"); give(125, 18)
ask(117, 27, electronic_circuit=100, advanced_circuit=10); H(117, 28, "N"); H(115, 30, "E"); give(114, 30)      # processing units
ask(126, 30, stone_brick=50); H(125, 30, "E"); H(122, 27 + 6, "N"); give(122, 34)      # concrete
ask(131, 40, calcite=20); H(131, 39, "S")                          # steam for the water
# stone is what the melters choke on: a hand at the shore throws what is spare into the lava
ask(169, 34, stone=400); FH(170, 34, "W")
# bricks beside the turbines, the old camp's chests opened to the robots, calcite off the belt's end
ask(165, 33, stone=100); H(165, 34, "N"); d.put("c", "electric-furnace", 165, 36); H(167, 36, "W"); give(168, 36)
H(168, 53, "S", limit_attr("calcite", 200)); give(168, 52)      # only what passes the steam plant, and not much of that
for x, f in ((170, "W"), (166, "E")): d.put("c", "electric-mining-drill", x, 73, f, "resource=calcite")
for y in range(74, 71, -1): d.put("c", "transport-belt", 168, y, "N")
for x in (155, 158, 161): d.put("c", "steam-turbine", x, 40)      # three is all there are: the recipe is nuclear power's, and there is no uranium to unlock it
hub(d, "c", 113, 38, {"iron-plate": 100, "copper-plate": 100, "steel-plate": 40, "electronic-circuit": 40, "copper-cable": 80, "plastic-bar": 60, "stone-brick": 20, "iron-gear-wheel": 30, "advanced-circuit": 20})
for s, r, n in (("E", "advanced-circuit", 200), ("S", "low-density-structure", 60), ("W", "pipe", 100), ("N", "iron-gear-wheel", 60)): arm(d, "c", 113, 38, s, r, n, machine="assembling-machine-2")
d.put("c", "roboport", 122, 38); d.put("c", "roboport", 171, 41); d.put("c", "storage-chest", 125, 40); d.put("c", "storage-chest", 125, 39)
SIL = (108, 26)
d.put("silo", "rocket-silo", *SIL, attrs="recipe=rocket-part use_transitional_requests=true")
d.put("silo", RQ, 108, 32, attrs=asks_attr({"low-density-structure": 20, "processing-unit": 20, "rocket-fuel": 20})); d.put("silo", "fast-inserter", 108, 31, "S")
EXTRA = {"refined-concrete": 100, "lubricant-barrel": 2, "steel-plate": 200, "electronic-circuit": 150, "logistic-robot": 30, "construction-robot": 10, "carbon": 200}
FIRST = {"cargo-landing-pad": 1, "roboport": 1, "inserter": 1, "medium-electric-pole": 8}      # what the spider sets by hand; the rest the pad asks for itself
G2 = json.load(open(os.path.join(OUT, "town_goods.json"))) if os.path.exists(os.path.join(OUT, "town_goods.json")) else EXTRA
d.put("pad", "cargo-landing-pad", 164, 24, attrs=asks_attr(G2))      # it snaps to even tiles
d.put("pad", "roboport", 157, 23); d.put("pad", "inserter", 159, 23, "E")      # robots come down as cargo: this hand puts them into their port
# the second pumpjack, on a little grid of its own
J = Draw("wj_"); J.put("j", "pumpjack", 107, -37, "S"); J.put("j", "medium-electric-pole", 105, -39); J.put("j", "solar-panel", 103, -39); J.put("j", "solar-panel", 106, -41)
for x, y in ((106, -35), (106, -34), (106, -33), (105, -33), (104, -33)): d.put("c", "pipe", x, y)
d.put("c", "assembling-machine-2", 117, 30, "S", "recipe=processing-unit")
# the acid is tapped where two undergrounds of the trunk meet: the eastern one gives its cell to a pipe and moves one on
for x in (115, 137): d.put("tap", "pipe", x, 33); d.put("tap", "pipe-to-ground", x + 1, 33, "W")
for x in (115, 116, 117): d.put("tap", "pipe", x, 32)
for x in range(130, 138): d.put("tap", "pipe", x, 34)
d.put("tap", "pipe", 130, 35)
at = lambda lay, cs: {k for k, e in lay.entities.items() if {tuple(c) for c in lay.cells(CAT, e)} & cs}
LIFT = at(CAMP, {(115, 33), (137, 33)}); assert all(CAMP.entities[k].name == "pipe-to-ground" for k in LIFT)
FOUND = {(x + a, y + b) for x, y in ((139, 23), (140, 30), (131, 23), (131, 30), (122, 23), (122, 30)) for a in range(-3, 4) for b in range(-3, 4)}
LIFT |= {k for k in at(CAMP, FOUND | cells(d.layout())) if is_pole(CAMP.entities[k])}
print("lifted:", sorted((CAMP.entities[k].name, min(tuple(c) for c in CAMP.cells(CAT, CAMP.entities[k]))) for k in LIFT))
W = only(CAMP, set(CAMP.entities) - LIFT)
# lava comes from the east shore: what looks like a pool at (145,27) on the map is cliffs
d.put("lava", "offshore-pump", 170, 32, "E")
RUN = [(169, 160), (159, 150), (149, 144)]
for a, b in RUN: d.put("lava", "pipe-to-ground", a, 32, "E"); d.put("lava", "pipe-to-ground", b, 32, "W")
hand = d.layout()
if f := list(invariant_clash(hand)): print("CLASH inside", f[:8])
if c := cells(hand) & cells(W): print("CLASH with the camp", sorted(c)[:12])
if c := cells(hand) & hard: print("IN LAVA OR CLIFF", sorted(c)[:12])
isle.ROCKS = frozenset()      # robots carry the rocks off before anything stands
if __name__ == "__main__":
    foreign = cells(only(merge(W, hand), {k for k, e in merge(W, hand).entities.items() if e.name == "pipe"})); near = {(x + a, y + b) for x, y in foreign for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))}
    pipes = routed("town.fk", "wp_", merge(W, hand), window=(110, 14, 147, 42), reserve=False, keep=near)      # a pipe beside a pipe of another fluid joins it: the router does not see what the hand laid
    if c := cells(only(pipes, {k for k, e in pipes.entities.items() if e.name == "pipe"})) & near: print("PIPES TOUCH", sorted(c))
    if c := cells(pipes) & (cells(hand) | cells(W)): print("CLASH pipes", sorted(c)[:9])
    if c := cells(pipes) & hard: print("PIPES IN LAVA", sorted(c)[:9])
    new = merge(hand, pipes); yy = lambda e: min(tuple(c)[1] for c in new.cells(CAT, e))
    wells = only(new, {k for k, e in new.entities.items() if yy(e) < -30}); south = only(new, {k for k, e in new.entities.items() if yy(e) > 50}); gate = only(new, {k for k in new.entities if k.startswith("+w/w_pad_")}); works = only(new, set(new.entities) - set(wells.entities) - set(south.entities) - set(gate.entities))
    def poles_for(lay, off, stage):
        c = place_poles(lay, pole="medium-electric-pole", standing=[k for k, e in lay.entities.items() if is_pole(e)], keep_off=frozenset(hard | off))
        for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
        lay = merge(lay, flat(c.layout, stage)); return lay, only(lay, {k for k, e in lay.entities.items() if is_pole(e)})
    # two grids: the camp keeps its three turbines and makes the steam; the town has the new ones. On one grid the robots' charging pulled the calcite drills down, then the steam, then everything
    JK = {k for k in W.entities if k.startswith("+w/vj_") or W.entities[k].name == "pumpjack"}
    c1, pa_ = poles_for(merge(merge(only(W, set(W.entities) - JK), south), gate), cells(works), "wq_"); c2, pb_ = poles_for(works, cells(c1), "wr_")
    w = merge(merge(merge(c1, only(W, JK)), c2), merge(wells, J.layout())); old = set(W.entities); new = only(w, set(w.entities) - old)
    save(pa_, "town_poles_a"); save(pb_, "town_poles_b"); pw = set(pa_.entities) | set(pb_.entities)
    part = lambda p: {k for k in new.entities if k.startswith(f"+w/w_{p}_")}
    si, pa = part("silo"), part("pad"); save(only(new, si), "town_silo"); save(only(new, pa), "town_pad"); wl = {k for k, e in new.entities.items() if min(tuple(c)[1] for c in new.cells(CAT, e)) < 10}; save(only(new, wl), "town_well"); save(only(new, set(new.entities) - si - pa - pw - wl), "town"); write_layout(w, os.path.join(OUT, "world_town.fkp"))
    print("rocks under it", len(cells(new) & rock))
    # ---- the orders of the two plans
    lifts = [f"decon {x},{y},{x},{y} on vulcanus" for x, y in sorted(min(tuple(c) for c in CAMP.cells(CAT, CAMP.entities[k])) for k in LIFT)]
    chests = [(159, 62), (172, 58)]      # plates and stone of the first camp: opened to the robots
    pv = Draw("x_")
    for x, y in chests: pv.put("c", PV, x, y)
    save(pv.layout(), "town_open")
    BILL = {l.item: int(l.count) for l in bill_of(merge(new, pv.layout())).lines}; json.dump(BILL, open(os.path.join(OUT, "town_bill.json"), "w"))
    goods = {k: v for k, v in BILL.items() if k not in ("foundry", "rocket-silo", *FIRST)}
    for k, v in FIRST.items():
        if BILL[k] > v: goods[k] = BILL[k] - v
    for k, v in EXTRA.items(): goods[k] = goods.get(k, 0) + v
    json.dump(goods, open(os.path.join(OUT, "town_goods.json"), "w"))
    open(os.path.join(HERE, "town_bench.plan"), "w").write("\n".join(["# BENCH, free: the camp and the town on our own Vulcanus, everything given; do the works run?", "from start",
        "[ game --file lua/bench_vulcan.lua make", "  at +10s", "  paste out/camp.fkp @0,0 ghosts on vulcanus", "  paste out/camp_well.fkp @0,0 ghosts on vulcanus", "  game --file lua/bench_vulcan.lua build", "  game --file lua/bench_vulcan.lua fill", "  at +20m"] + ["  " + l for l in lifts] + [f"  decon {x},{y},{x},{y} on vulcanus" for x, y in chests] +
        ["  game --file lua/bench_vulcan.lua build", "  at +10s"] + [f"  paste out/{f}.fkp @0,0 ghosts on vulcanus" for f in ("town_poles_a", "town_poles_b", "town", "town_well", "town_open", "town_pad", "town_silo")] +
        ["  game --file lua/bench_vulcan.lua build", "  game --file lua/bench_vulcan.lua town", "]", "end 40h", ""]))
