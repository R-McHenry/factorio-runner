"""The raft: a station over Nauvis that makes white science out of what drifts by. No belts: three crushers, a furnace and two assemblers hand in and out of the hub,
and every hand reads the hub's stock on one red wire. Writes out/raft.fkp, out/raft_floor.lua."""
from isle import *
dr = Draw("f_"); gates = []      # hands on the wire
def less(item, n): return "circuit_enabled=true circuit_condition=" + js({"first_signal": {"type": "item", "name": item}, "comparator": "<", "constant": n})
def only_(item): return "use_filters=true filters=" + js([{"index": 1, "name": item, "quality": "normal", "comparator": "="}])
def put(name, x, y, d=None, attrs="", gate=False):
    dr.put("raft", name, x, y, d, attrs)
    if gate: gates.append(f"+w/f_raft_{len(dr.parts['raft']) - 1}.in")
# the hub covers x -4..3, y -4..3
for x, chunk, recipe, product in ((-3, "metallic-asteroid-chunk", "metallic-asteroid-crushing", "iron-ore"), (0, "carbonic-asteroid-chunk", "carbonic-asteroid-crushing", "carbon"), (3, "oxide-asteroid-chunk", "oxide-asteroid-crushing", "ice")):
    put("inserter", x - 1, -5, "S", only_(chunk) + " " + less(product, 120), True); put("inserter", x, -5); put("crusher", x, -7, attrs=f"recipe={recipe}")
for x in (-3, 0):
    put("inserter", x - 1, 4, None, less("space-science-pack", 1500), True); put("inserter", x, 4, "S"); put("assembling-machine-2", x, 6, attrs="recipe=space-science-pack")
put("inserter", 2, 4, None, only_("iron-ore") + " " + less("iron-plate", 100), True); put("inserter", 3, 4, "S"); put("electric-furnace", 3, 6)
for side, y, chunk, n in ((1, -3, "metallic-asteroid-chunk", 4), (1, 2, "carbonic-asteroid-chunk", 6), (-1, -3, "oxide-asteroid-chunk", 6), (-1, 2, "metallic-asteroid-chunk", 4)):
    f = "E" if side > 0 else "W"; put("inserter", 4 if side > 0 else -5, y, f, only_(chunk) + " " + less(chunk, n), True); put("asteroid-collector", 6 if side > 0 else -7, y, f, "chunk-filter=" + js([chunk]))
for x, y in ((-6, -7), (6, -7), (-9, -7), (9, -7), (-6, 6), (6, 6), (-9, 6), (9, 6), (-3, 9), (0, 9), (3, 9), (-6, 9), (6, 9)): put("solar-panel", x, y)
POST = [(-2, -5), (1, -5), (-5, -5), (4, -5), (4, 0), (-5, -1), (-2, 4), (1, 4), (4, 4), (-5, 4)]
for x, y in POST: put("medium-electric-pole", x, y)
n0 = len(dr.parts["raft"]) - len(POST); pole = {p: f"+w/f_raft_{n0 + i}" for i, p in enumerate(POST)}
where = {f"+w/f_raft_{i}.in": tuple(map(int, l.split(" ")[3].split(","))) for i, l in enumerate(dr.parts["raft"])}
lines = []; linked = [POST[0]]; rest = POST[1:]
D2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
while rest:
    a, b = min(((a, b) for a in linked for b in rest), key=lambda q: D2(*q)); assert D2(a, b) <= 81
    lines += [f"w stock red {pole[a]} {pole[b]}", f"w 0 copper {pole[a]} {pole[b]}"]; linked.append(b); rest.remove(b)
for g in gates:
    b = min(POST, key=lambda p: D2(p, where[g])); lines.append(f"w stock red {g.split('.')[0]} {pole[b]}")
open(os.path.join(OUT, "raft.fkp"), "w").write(dr.text() + "\n".join(lines) + "\n")
lay = read_layout(os.path.join(OUT, "raft.fkp")); print(bill(lay))
# floor: every cell that something stands on, holes filled; the collectors' open mouths stay space
from fk.api import edge_rule
floor, empty = set(), set()
for e in lay.entities.values():
    x, y = lay.xy(e); r = edge_rule(e.name, lay.dir(e) or 0)
    if r: floor |= {(x + a, y + b) for a, b in r[0]}; empty |= {(x + a, y + b) for a, b in r[1]}
    else: floor |= {tuple(c) for c in lay.cells(CAT, e)}
print("in a mouth:", sorted(floor & empty)[:8]); hub_ = rect(-4, -4, 3, 3)
x0, x1 = min(x for x, _ in floor), max(x for x, _ in floor); y0, y1 = min(y for _, y in floor), max(y for _, y in floor)
out, todo = set(), [(x0 - 1, y0 - 1)]
while todo:      # what empty space reaches from outside stays empty; the rest is a hole
    c = todo.pop()
    if c in out or c in floor or c in hub_ or not (x0 - 1 <= c[0] <= x1 + 1 and y0 - 1 <= c[1] <= y1 + 1): continue
    out.add(c); todo += [(c[0] + a, c[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
floor = (rect(x0, y0, x1, y1) - out) - (empty - floor)
tiles = ",".join(f"{{{x},{y}}}" for x, y in sorted(floor, key=lambda c: max(abs(c[0]), abs(c[1])))); print(len(floor), "floor", x0, y0, x1, y1)
open(os.path.join(OUT, "raft_floor.lua"), "w").write(f"""-- the raft's floor as foundation ghosts, from the hub outwards: ARGS surface=platform-N
local s, n = game.surfaces[ARGS.kv.surface], 0
for _, c in ipairs{{{tiles}}} do if s.get_tile(c[1], c[2]).name == "empty-space" then s.create_entity{{name = "tile-ghost", inner_name = "space-platform-foundation", position = {{c[1] + 0.5, c[2] + 0.5}}, force = "player"}} n = n + 1 end end
rcon.print(n .. " floor ghosts")
""")
# ---- raft.plan
from make_rocket import works, P, A7
dn = Draw("d_"); dn.put("pad", "cargo-landing-pad", 40, -38, attrs="request_filters=" + js({"sections": [{"index": 1, "filters": [{"index": 1, "name": "space-science-pack", "quality": "normal", "comparator": "=", "count": 1000}]}]}))
dn.put("whitein", "requester-chest", 33, -30, attrs=asks_attr({"space-science-pack": 100})); dn.put("whitein", "inserter", 32, -30, "E")
W2 = finish("raft", drop(world("rocket"), rect(-8, 26, -6, 28) & {(-7, 27)}), dn.layout(), {"pad": lambda k: k.startswith("d_pad"), "whitein": lambda k: k.startswith("d_white")}, keep=hubs_ground())
plan = ["# Stage 5 (written by make_raft.py): the raft over Nauvis, white packs down to the labs.", "from pack_made",
 "on study repeat 1m when alert no-research do research mining-productivity-1 research-speed-2 worker-robots-speed-2 worker-robots-storage-1 mining-productivity-2",
 "on white repeat 1m when alert no-research and research space-science-pack do research logistic-system space-platform-thruster planet-discovery-vulcanus",
 "[ paste out/raft_poles.fkp @0,0 ghosts", "  paste out/pad.fkp @0,0 ghosts",
 "  decon -7,27,-7,27      # hub 3 has done its work: its requester hands the labs their white packs", "  at +1m", "  paste out/whitein.fkp @0,0 ghosts",
 "  game --file platform.lua create name=raft", "  when used space-platform-starter-pack >= 1", "  at +2m", "  save raft_begun",
 "  game --file out/raft_floor.lua surface=platform-1", "]",
 "[ when used space-platform-starter-pack >= 1"] + works.job("asteroid-collector", 4, {"processing-unit": 20, "electric-engine-unit": 32, "low-density-structure": 60}) + \
 works.job("crusher", 3, {"electric-engine-unit": 30, "low-density-structure": 60}) + works.job("solar-panel", 13, {"electronic-circuit": 90}) + works.job("electric-furnace", 1, {"advanced-circuit": 5, "stone-brick": 10}) + ["  save raft_parts", "]", "end 3000m", ""]
open(os.path.join(HERE, "raft.plan"), "w").write("\n".join(plan))
