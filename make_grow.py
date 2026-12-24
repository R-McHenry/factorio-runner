"""Stage 14: grow.plan (from metal_runs): the raft's sixth trip (white packs, electric engines), four circuit and robot makers, batteries, a silo on Vulcanus."""
from make_metal import *
import isle, make_vulcan as V
WW = read_layout(os.path.join(OUT, "world_works.fkp")); n_ = Draw("n_"); NH = (108, 78)
hub(n_, "n", *NH, {"plastic-bar": 100, "copper-cable": 200, "electronic-circuit": 100, "battery": 20, "electric-engine-unit": 20, "steel-plate": 20, "flying-robot-frame": 5, "advanced-circuit": 10})
for s, r, n in (("E", "advanced-circuit", 1000), ("W", "advanced-circuit", 1000), ("S", "flying-robot-frame", 10), ("N", "logistic-robot", 20)): arm(n_, "n", *NH, s, r, n, machine="assembling-machine-2")
RQ = lambda x, y, **k: n_.put("n", "requester-chest", x, y, attrs=asks_attr({a.replace("_", "-"): c for a, c in k.items()}))
RQ(107, 65, logistic_robot=10); n_.put("n", "inserter", 106, 65, "E")      # new robots go straight into the port
RQ(108, 57, iron_plate=50, copper_plate=50); n_.put("n", "inserter", 108, 58, "N"); n_.put("n", "inserter", 110, 60, "W", limit_attr("battery", 200)); n_.put("n", "passive-provider-chest", 111, 60)
c_ = Draw("c_"); c_.put("c", "inserter", 128, 22, "E"); c_.put("c", "passive-provider-chest", 127, 22); save(c_.layout(), "cable_out")
S6 = {"electric-engine-unit": 130, "assembling-machine-2": 8, "space-science-pack": 500}; K6 = {"space-platform-foundation": 12}
if __name__ == "__main__":
    V.on_vulcanus(); isle.ROCKS = frozenset(); isle.HARD = frozenset(); hand = n_.layout()
    if f := list(invariant_clash(hand)): print("CLASH inside", f[:5])
    if c := cells(hand) & cells(WW): print("CLASH with the works", sorted(c)[:9])
    pipes = routed("battery.fk", "nb_", merge(WW, hand), window=(104, 55, 112, 63), reserve=False)
    new = merge(hand, pipes); old = {k for k, e in WW.entities.items() if is_pole(e)}
    c = place_poles(merge(only(WW, old), new), pole="medium-electric-pole", standing=sorted(old), keep_off=frozenset(cells(WW)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(only(WW, old), merge(new, flat(c.layout, "nq_"))); at_ = lambda k: min(tuple(q) for q in w.cells(CAT, w.entities[k])); mine = {k for k, e in w.entities.items() if is_pole(e)} - old
    door = {k for k in old if any((at_(k)[0] - at_(m)[0]) ** 2 + (at_(k)[1] - at_(m)[1]) ** 2 <= 81 for m in mine)}
    save(only(w, mine | door), "grow_poles"); save(only(w, set(w.entities) - old - mine), "grow"); write_layout(merge(WW, only(w, set(w.entities) - old)), os.path.join(OUT, "world_grow.fkp")); print(bill(only(w, set(w.entities) - old)))
    pw = Draw("d_"); pw.put("pad3", "cargo-landing-pad", 40, -38, attrs=asks_attr({"iron-ore": 200, "ice": 230, "iron-plate": 140, "refined-concrete": 51})); save(pw.layout(), "pad_nowhite")
    trip6 = ["paste out/pad_nowhite.fkp @0,0 ghosts force      # the pad asked for white packs and took them off the raft again as fast as they went up",
     "sixth: game --file lua/route.lua name=raft nauvis:" + ABOARD({**S6, **K6}) + ",carbon>240,firearm-magazine>1750 vulcanus:quiet>36000",
     "on topups repeat 1m when done sixth do game --file lua/topup.lua x=-70 y=-34 platform=raft " + kv({**S6, **K6}), vpad("grow_pad", {**S6, "carbon": 260}).strip(),
     "on unloads repeat 1m when done sixth do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=" + ",".join([*S6, "carbon"])]
    big = {"steel-plate": 1000, "concrete": 1000, "pipe": 100, "processing-unit": 200, "electric-engine-unit": 200}
    plan = ["# Stage 14 (written by make_grow.py): more hands for the town, white packs for its labs, a silo of its own.", "from metal_runs", "[ at +5s      # the island's circuit line has no iron left, but 1,200 circuits lie in its chests"] + job(7, "W", "advanced-circuit", 100, {"electronic-circuit": 60, "plastic-bar": 60, "copper-cable": 100}, A7)[:-1] + ["]", *trip6,
     "recipe @163,62 foundry casting-steel on vulcanus", "paste out/cable_out.fkp @0,0 ghosts on vulcanus", "recipe @131,23 foundry casting-copper-cable on vulcanus      # the cable foundry makes science now, and circuits stopped for want of cable", "paste out/grow_poles.fkp @0,0 ghosts force on vulcanus", "grown: paste out/grow.fkp @0,0 ghosts force on vulcanus", "[ when built grown", "  save grown", "]",
     "research electric-energy-accumulators coal-liquefaction planet-discovery-fulgora asteroid-reprocessing planet-discovery-gleba",
     "[ at +10m"] + vjob("W", "rocket-silo", 1, big, base=V5) + POLE + ["  silo: paste out/town_silo.fkp @0,0 ghosts on vulcanus", "  when built silo", "  save second_silo"] + vjob("W", "steel-chest", 40, {}, base=V5) + POLE + ["]",
     "[ at +5s"] + [l for _ in range(8) for l in fetch(45)] + ["  save grow_ends", "  stop", "]", "end 3000m", ""]
    open(os.path.join(HERE, "grow.plan"), "w").write("\n".join(plan))
    open(os.path.join(HERE, "grow2.plan"), "w").write("\n".join(["# grow.plan again, from the save grow_half, with the pad and the cargo put right."] + ["from grow_half"] + plan[2:]))
