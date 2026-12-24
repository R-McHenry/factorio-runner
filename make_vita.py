"""Stage 14 as it was really played (vita.plan, from grow_half): the calcite deposit's rich ground, and everything the town still had from the island made on Vulcanus."""
from make_grow import *
WG = read_layout(os.path.join(OUT, "world_grow.fkp"))
z = Draw("z_")
for y in range(72, 91): z.put("z", "transport-belt", 168, y, "N")
for y in range(74, 90, 3): z.put("z", "electric-mining-drill", 166, y, "E", "resource=calcite"); z.put("z", "electric-mining-drill", 170, y, "W", "resource=calcite")
i_ = Draw("i_"); I = lambda x, y, f, a="": i_.put("i", "inserter", x, y, f, a)
i_.put("i", "requester-chest", 72, 90, attrs=asks_attr({"engine-unit": 20, "electronic-circuit": 40})); I(72, 89, "S"); I(70, 87, "E", limit_attr("electric-engine-unit", 300)); i_.put("i", "passive-provider-chest", 69, 87)
I(78, 93, "E"); I(74, 93, "E", limit_attr("rocket-fuel", 100)); i_.put("i", "passive-provider-chest", 73, 93)
def stage(hand, name, world_, pipes=None):
    if f := list(invariant_clash(hand)): print("CLASH inside", f[:5])
    if c := cells(hand) & cells(world_): print("CLASH", name, sorted(c)[:9])
    new = merge(hand, pipes) if pipes else hand; old = {k for k, e in world_.entities.items() if is_pole(e)}
    c = place_poles(merge(only(world_, old), new), pole="medium-electric-pole", standing=sorted(old), keep_off=frozenset(cells(world_)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(only(world_, old), merge(new, flat(c.layout, name + "q_"))); at_ = lambda k: min(tuple(q) for q in w.cells(CAT, w.entities[k])); mine = {k for k, e in w.entities.items() if is_pole(e)} - old
    door = {k for k in old if any((at_(k)[0] - at_(m)[0]) ** 2 + (at_(k)[1] - at_(m)[1]) ** 2 <= 81 for m in mine)}
    save(only(w, mine | door), name + "_poles"); save(only(w, set(w.entities) - old - mine), name); print(name, bill(only(w, set(w.entities) - old))); return merge(world_, only(w, set(w.entities) - old))
if __name__ == "__main__":
    V.on_vulcanus(); isle.ROCKS = frozenset(); isle.HARD = frozenset()
    w1 = stage(z.layout(), "calcite2", WG)
    w2 = stage(i_.layout(), "works2", w1, routed("works2.fk", "wz_", merge(w1, i_.layout()), window=(66, 72, 90, 98), reserve=False)); write_layout(w2, os.path.join(OUT, "world_vita.fkp"))
    M = lambda side, item, n, at_, extra={}: [f"[ at +{at_}"] + vjob(side, item, n, extra, base=V5, machine="assembling-machine-1") + POLE + ["]"]
    S7 = {"space-science-pack": 1000}
    seventh = ["paste out/pad_nowhite.fkp @0,0 ghosts force", "seventh: game --file lua/route.lua name=raft nauvis:space-science-pack>999,carbon>240,firearm-magazine>1750 vulcanus:quiet>36000",
     "on topups repeat 1m when done seventh do game --file lua/topup.lua x=-70 y=-34 platform=raft space-science-pack=1000", vpad("vita_pad", {"space-science-pack": 1000, "carbon": 260, "electric-mining-drill": 2, "plastic-bar": 400, "sulfur": 300, "electric-engine-unit": 20}).strip(),
     "on unloads repeat 1m when done seventh do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=space-science-pack"]
    big = {"steel-plate": 1000, "concrete": 1000, "pipe": 100, "processing-unit": 200, "electric-engine-unit": 200}
    plan = ["# Stage 14 (written by make_vita.py): calcite, engines, rocket fuel, robots and a silo, all made on Vulcanus.", "from grow_half", *seventh,
     "decon 104,74,112,82 on vulcanus      # its four empty places took the assembler every time an arm of the workshop changed its work",
     "paste out/calcite2_poles.fkp @0,0 ghosts force on vulcanus", "paste out/calcite2.fkp @0,0 ghosts force on vulcanus", "paste out/works2_poles.fkp @0,0 ghosts force on vulcanus", "paste out/works2.fkp @0,0 ghosts force on vulcanus",
     *M("S", "electric-mining-drill", 14, "2m"), *M("S", "assembling-machine-1", 20, "12m"), *M("S", "assembling-machine-2", 10, "20m"),
     "[ at +40m", "  paste out/grow_poles.fkp @0,0 ghosts force on vulcanus", "  grown: paste out/grow.fkp @0,0 ghosts force on vulcanus", "  when built grown", "  save grown", "]",
     "[ at +3h"] + vjob("S", "rocket-silo", 1, big, base=V5) + ["  silo: paste out/town_silo.fkp @0,0 ghosts on vulcanus", "  when built silo", "  save second_silo", "]",
     "[ at +5s"] + [l for _ in range(8) for l in fetch(45)] + ["  save vita_ends", "  stop", "]", "end 3000m", ""]
    open(os.path.join(HERE, "vita.plan"), "w").write("\n".join(plan))
    k = next(n for n, l in enumerate(plan) if l.startswith("[ at +3h"))
    seq = [("pipe", 300, "3m"), ("assembling-machine-1", 20, "10m"), ("assembling-machine-2", 14, "16m"), ("requester-chest", 6, "24m"), ("chemical-plant", 2, "28m"), ("pipe", 400, "30m")]
    plan2 = ["# vita.plan's second try, from the save vita_early (46:10): one arm of the workshop makes the parts in the right order, and the new sites open only when the assemblers lie in stock.", "from vita_early",
     "# she makes carbon herself, so carbon among the goods never stood still and she was never sent home (rounds ran out at 47:46, once)",
     "game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=space-science-pack",
     "decon 104,74,112,82 on vulcanus", "decon 109,37,112,39 on vulcanus", "decon 116,22,118,24 on vulcanus      # one of the two circuit makers: 17,000 circuits lie in the chests",
     *[l for item, n, at_ in seq for l in M("S", item, n, at_, {"assembling-machine-1": 20} if item.endswith("machine-2") else {"steel-chest": 10} if "chest" in item else {})],
     "[ at +36m", "  paste out/works2_poles.fkp @0,0 ghosts force on vulcanus", "  works2: paste out/works2.fkp @0,0 ghosts force on vulcanus", "  paste out/grow_poles.fkp @0,0 ghosts force on vulcanus", "  grown: paste out/grow.fkp @0,0 ghosts force on vulcanus", "  when built grown", "  when built works2", "  save grown", "]"] + \
     ["[ at +3h"] + vjob("W", "rocket-silo", 1, big, base=V5) + plan[plan.index("  silo: paste out/town_silo.fkp @0,0 ghosts on vulcanus"):]
    open(os.path.join(HERE, "vita2.plan"), "w").write("\n".join(plan2))
    plan3 = ["# vita2.plan goes on from the save vita_late (about 50:00; the arms were ordered live by vj.py: requester chests, rocket-silo, iron sticks, poles).", "from vita_late",
     "[ at +5s", "  silo: paste out/town_silo.fkp @0,0 ghosts on vulcanus", "  when built silo", "  save second_silo", "]",
     "[ at +5s"] + [l for _ in range(8) for l in fetch(45)] + ["  save vita_ends", "  stop", "]", "end 9000m", ""]
    open(os.path.join(HERE, "vita3.plan"), "w").write("\n".join(plan3))
