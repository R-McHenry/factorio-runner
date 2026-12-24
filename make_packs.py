"""Stage 11: science on Vulcanus. Two hubs make red, green and blue packs from the town's plates and the island's plastic and sulfur; eight labs stand round two chests."""
from make_silo import *
import make_vulcan as V
from make_vulcan import on_vulcanus, hard, rock
W3 = read_layout(os.path.join(OUT, "world_town.fkp")); on_vulcanus(); isle.ROCKS = frozenset()
B, C, L1, L2, R5 = (142, 64), (118, 69), (118, 60), (127, 60), (127, 67)
RB = {"iron-plate": 60, "copper-plate": 40, "iron-gear-wheel": 60, "electronic-circuit": 30, "inserter": 20, "transport-belt": 20}
RC_ = {"steel-plate": 40, "iron-gear-wheel": 40, "pipe": 60, "engine-unit": 40, "advanced-circuit": 40, "sulfur": 20}
RL = {k: 40 for k in ("automation-science-pack", "logistic-science-pack", "chemical-science-pack", "space-science-pack", "metallurgic-science-pack")}
p = Draw("p_")
hub(p, "c", *B, RB); hub(p, "c", *C, RC_)
for s, r, n in (("E", "automation-science-pack", 400), ("S", "transport-belt", 100), ("W", "inserter", 100), ("N", "logistic-science-pack", 400)): arm(p, "c", *B, s, r, n, machine="assembling-machine-2")
for s, r, n in (("E", "chemical-science-pack", 400), ("S", "engine-unit", 100), ("W", "chemical-science-pack", 400), ("N", "engine-unit", 100)): arm(p, "c", *C, s, r, n, machine="assembling-machine-2")
for c in (L1, L2):
    p.put("c", RQ_ if (RQ_ := "requester-chest") else "", *c, attrs=asks_attr(RL))
    for s in "ESWN":
        x, y = TURN[s](1, 0); f = {"E": "W", "S": "N", "W": "E", "N": "S"}[s]; p.put("c", "inserter", c[0] + x, c[1] + y, f); x, y = TURN[s](3, 0); p.put("c", "lab", c[0] + x, c[1] + y)
p.put("c", "roboport", *R5)
if __name__ == "__main__":
    lay = p.layout()
    if c := cells(lay) & cells(W3): print("CLASH", sorted(c)[:9])
    if c := cells(lay) & hard: print("IN CLIFF", sorted(c)[:9])
    if f := list(invariant_clash(lay)): print("CLASH inside", f[:5])
    camp_poles = {k for k in W3.entities if k.startswith("+w/vc_") or k.startswith("+w/wq_")}; base = merge(only(W3, camp_poles), lay)
    c = place_poles(base, pole="medium-electric-pole", standing=sorted(camp_poles), keep_off=frozenset(hard | cells(W3)))
    for f in c.findings: print("   ", "warn" if f.warning else "POLE", f.code, f.where, f.msg[:200])
    w = merge(base, flat(c.layout, "wp_")); save(only(w, {k for k, e in w.entities.items() if is_pole(e)}), "packs_poles"); save(lay, "packs")
    write_layout(merge(only(W3, set(W3.entities) - camp_poles), w), os.path.join(OUT, "world_packs.fkp")); print("rocks", len(cells(lay) & rock))
    print(bill(only(w, set(w.entities) - camp_poles)))
    # the plan: the third trip carries the quarter, the parts of the town's last foundries and of the first big mining drill; the raft's own crushers give the carbon
    S = {"electronic-circuit": 200, "refined-concrete": 60, "lab": 8, "assembling-machine-2": 8, "inserter": 40, "requester-chest": 4, "passive-provider-chest": 4, "roboport": 1, "medium-electric-pole": 10,
         "plastic-bar": 600, "sulfur": 100, "advanced-circuit": 60, "electric-engine-unit": 50, "electric-mining-drill": 5}
    KEEP = {"space-platform-foundation": 12}      # her own: an asteroid took two tiles from over the fuel pipe and she could not leave Vulcanus
    save(st.layout(), "sulfur_tap")
    fill = lambda item, n, at_, slots: [f"  carry {item} {n} in @{at_} --name steel-chest --slot {k} on vulcanus" for k in slots]
    plan = ["# Stage 10 (written by make_packs.py): the third trip, and science on Vulcanus.", "from town_stands", "paste out/sulfur_tap.fkp @0,0 ghosts", "paste out/pad3.fkp @0,0 ghosts force", "decon 49,13,51,15      # the labs at home stand idle: one makes the eighth",
     "[ at +5s"] + job(5, "S", "requester-chest", 6, {}, base5) + ["  game --file lua/now.lua", "]",
     "third: game --file lua/route.lua name=raft nauvis:" + ABOARD({**S, **KEEP}) + ",carbon>240,firearm-magazine>1700 vulcanus:quiet>36000",
     "on topups repeat 1m when done third do game --file lua/topup.lua x=-70 y=-34 platform=raft " + kv({**S, **KEEP}),
     vpad("packs_pad", {**S, "carbon": 260}).strip(),
     "on unloads repeat 1m when done third do game --file lua/unload.lua platform=raft over=vulcanus home=nauvis x=150 y=21 first=pipe:1 goods=" + ",".join([*S, "carbon"]),
     "paste out/packs_poles.fkp @0,0 ghosts force on vulcanus", "quarter: paste out/packs.fkp @0,0 ghosts on vulcanus",
     "[ when built quarter      # the raft has been", "  save quarter_stands"] + fill("carbon", 50, "153,45", range(20, 24)) + fill("steel-plate", 100, "147,45", (11, 12)) + fill("electronic-circuit", 100, "147,45", (14,)) + fill("refined-concrete", 60, "147,45", (15,)) + \
     ["  at +40m", "  # the camp's iron caster makes three big mining drills: the first unlocks tungsten steel", "  recipe @163,62 foundry big-mining-drill on vulcanus", "  carry tungsten-carbide 60 out @147,45 --name steel-chest on vulcanus", "  at +60s",
      *[f"  carry {i} {n} in @163,62 --name foundry on vulcanus" for i, n in (("electric-engine-unit", 30), ("advanced-circuit", 30), ("tungsten-carbide", 60), ("electric-mining-drill", 3))], "  at +5m", "  game --file lua/camp_state.lua", "  save packs_stand", "  stop", "]", "end 3000m", ""]
    open(os.path.join(HERE, "packs.plan"), "w").write("\n".join(plan))

    open(os.path.join(HERE, "science.plan"), "w").write("\n".join(["# Stage 11 (written by make_packs.py): the labs on Vulcanus at work.", "from packs_stand", "research construction-robotics research-speed-3 utility-science-pack", "[ at +10h", "  game --file lua/labs.lua on=vulcanus", "  save science_runs", "  stop", "]", "end 3000m", ""]))
