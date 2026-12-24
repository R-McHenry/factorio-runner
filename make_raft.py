"""The raft: a station over Nauvis that makes white science out of what drifts by, drawn so that it can grow into a ship. No belts in the hull: three collectors at the bow each feed
a crusher, two assemblers and a furnace hand in and out of the hub, and every hand that must stop reads the hub's stock on one red wire. The sails (engines, guns, their magazines) are put on later.
Writes out/hull.fkp, out/sails.fkp, out/hull_floor.lua, out/sails_floor.lua and raft.plan."""
import isle
from isle import *
from fk.api import edge_rule
js_ = lambda i: {"type": "item", "name": i}
def when(item, op, n): return "circuit_enabled=true circuit_condition=" + js({"first_signal": js_(item), "comparator": op, "constant": n})
def only_(item): return "use_filters=true filters=" + js([{"index": 1, "name": item, "quality": "normal", "comparator": "="}])
D2 = lambda a, b: (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2
class Ship:
    """Things put down by hand, the gated hands among them, and the poles that carry power and the hub's stock."""
    def __init__(self, pre): self.dr = Draw(pre); self.pre = pre; self.gates = []; self.posts = {}
    def put(self, name, x, y, d=None, attrs="", gate=False):
        self.dr.put("a", name, x, y, d, attrs); key = f"+w/{self.pre}a_{len(self.dr.parts['a']) - 1}"
        if gate: self.gates.append((key, (x, y)))
        if name == "medium-electric-pole": self.posts[(x, y)] = key
    def wires(self, before=()):
        """Every pole to its nearest standing one, copper and red; every gated hand to a pole."""
        have = dict(before); rest = dict(self.posts); out = []
        if not have: k = next(iter(rest)); have[k] = rest.pop(k)
        while rest:
            a, b = min(((a, b) for a in have for b in rest), key=lambda q: D2(*q)); assert D2(a, b) <= 81, (a, b)
            out += [f"w stock red {have[a]} {rest[b]}", f"w 0 copper {have[a]} {rest[b]}"]; have[b] = rest.pop(b)
        for key, at in self.gates: b = min(have, key=lambda p: D2(p, at)); assert D2(b, at) <= 81; out.append(f"w stock red {key} {have[b]}")
        self.all = have; return "\n".join(out) + "\n"
h = Ship("f_")      # the hull. The hub covers x -4..3, y -4..3
for x, chunk, recipe, product, n in ((-3, "metallic-asteroid-chunk", "metallic-asteroid-crushing", "iron-ore", 300), (0, "carbonic-asteroid-chunk", "carbonic-asteroid-crushing", "carbon", 200), (3, "oxide-asteroid-chunk", "oxide-asteroid-crushing", "ice", 200)):
    h.put("asteroid-collector", x, -11, None, "chunk-filter=" + js([chunk])); h.put("inserter", x, -9, None, only_(chunk) + " " + when(product, "<", n), True)
    h.put("crusher", x, -7, attrs=f"recipe={recipe}"); h.put("inserter", x, -5); h.put("inserter", x - 1, -5, "S", only_(chunk))      # a crusher gives one chunk in five back: the second hand feeds it in again, or they fill the hub a slot each
for x in (-3, 0):
    h.put("inserter", x - 1, 4, None, when("space-science-pack", "<", 1500), True); h.put("inserter", x, 4, "S"); h.put("assembling-machine-2", x, 6, attrs="recipe=space-science-pack")
h.put("inserter", 2, 4, None, only_("iron-ore") + " " + when("iron-plate", "<", 400), True); h.put("inserter", 3, 4, "S"); h.put("electric-furnace", 3, 6)
for y in (9, 12, 15):
    for x in (-7, -3, 0, 4): h.put("solar-panel", x, y)
for p in ((-2, -5), (1, -9), (-5, -8), (1, 4), (-2, 4), (-5, 4), (4, 4), (-5, 10), (2, 10), (-5, 15), (2, 15)): h.put("medium-electric-pole", *p)
s = Ship("s_")      # the sails
# the throttle: above CRUISE km/s no carbon goes to the fuel plant. At full speed (86) nine guns could not clear the way
CRUISE = int(os.environ.get("CRUISE", 40)); slow = "circuit_enabled=true circuit_condition=" + js({"first_signal": {"type": "virtual", "name": "signal-S"}, "comparator": "<", "constant": CRUISE})
s.put("inserter", -5, -4, "E", slow, True); s.put("inserter", -5, -1, "E"); s.put("inserter", -5, 3, "E")
s.put("fast-inserter", 4, -1, "W", only_("firearm-magazine"));
def belt(cells_, d):
    for x, y in cells_: s.put("transport-belt", x, y, d)
belt([(5, y) for y in range(-1, -9, -1)], "N"); belt([(5, -9)], "W")
for x, end in ((4, "in"), (-1, "out"), (-2, "in"), (-4, "out")): s.put("underground-belt", x, -9, "W", "ug=" + end)
belt([(x, -9) for x in range(-5, -12, -1)], "W"); belt([(-12, y) for y in range(-9, 2)], "S")
for hx, hy, d, gx, gy in ((5, -10, "S", 6, -11), (-5, -10, "S", -5, -11), (-9, -10, "S", -9, -11), (6, -8, "W", 8, -8), (6, -5, "W", 8, -5), (6, -2, "W", 8, -2), (-13, -7, "E", -14, -7), (-13, -3, "E", -14, -3), (-13, 1, "E", -14, 1)):
    s.put("inserter", hx, hy, d); s.put("gun-turret", gx, gy)
for x, y in ((7, 9), (7, 12), (7, 15), (-11, 9)): s.put("solar-panel", x, y)
s.put("inserter", 4, 3, "W", only_("iron-plate") + " " + when("firearm-magazine", "<", 2000), True); s.put("inserter", 4, 2, "E"); s.put("assembling-machine-2", 6, 3, attrs="recipe=firearm-magazine")
for p in ((6, -10), (6, -6), (-11, -7), (-11, -1), (5, 5), (9, 12), (-9, 10), (-7, -11)): s.put("medium-electric-pole", *p)
hull = h.dr.text() + h.wires(); sails = s.dr.text() + s.wires(h.posts)
open(os.path.join(OUT, "hull.fkp"), "w").write(hull); H = flat(layout_loads(hull))
def floor_of(lay, had=frozenset(), more=()):
    floor, empty = set(more), set()
    for e in lay.entities.values():
        x, y = lay.xy(e); r = edge_rule(e.name, lay.dir(e) or 0)
        if r: floor |= {(x + a, y + b) for a, b in r[0]}; empty |= {(x + a, y + b) for a, b in r[1]}
        else: floor |= {tuple(c) for c in lay.cells(CAT, e)}
    if floor & empty: print("  IN A MOUTH", sorted(floor & empty)[:8])
    hub_ = rect(-4, -4, 3, 3); floor |= hub_; x0, x1 = min(x for x, _ in floor), max(x for x, _ in floor); y0, y1 = min(y for _, y in floor), max(y for _, y in floor); out, todo = set(), [(x0 - 1, y0 - 1)]
    while todo:      # what empty space reaches from outside stays empty; the rest is a hole
        c = todo.pop()
        if c in out or c in floor or c in hub_ or not (x0 - 1 <= c[0] <= x1 + 1 and y0 - 1 <= c[1] <= y1 + 1): continue
        out.add(c); todo += [(c[0] + a, c[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    all_ = (rect(x0, y0, x1, y1) - out) - (empty - floor); seen, todo = set(), [(0, 0)]
    while todo:
        c = todo.pop()
        if c in seen or c not in all_ | set(had) | hub_: continue
        seen.add(c); todo += [(c[0] + a, c[1] + b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1))]
    if loose := all_ - seen: print("  LOOSE FLOOR", sorted(loose)[:10])
    return all_ - hub_ - set(had)
def spans(lay):
    """The cells between the two ends of every underground pipe: it does not join across open space."""
    ends = {tuple(lay.xy(e)): (lay.dir(e) or 0) for e in lay.entities.values() if e.name == "pipe-to-ground"}; out = set()
    for (x, y), d in ends.items():      # its open end looks along d, so it digs the other way
        dx, dy = {0: (0, 1), 4: (-1, 0), 8: (0, -1), 12: (1, 0)}[d if d in (0, 4, 8, 12) else d * 4]; run = []
        for k in range(1, 11):
            c = (x + k * dx, y + k * dy)
            if c in ends: out |= set(run); break
            run.append(c)
    return out
def write_floor(floor, name):
    tiles = ",".join(f"{{{x},{y}}}" for x, y in sorted(floor, key=lambda c: max(abs(c[0]), abs(c[1])))); print(name, len(floor), "floor")
    open(os.path.join(OUT, name + "_floor.lua"), "w").write(f"""-- floor as foundation ghosts, from the hub outwards: ARGS surface=platform-N
local s, n = game.surfaces[ARGS.kv.surface], 0
for _, c in ipairs{{{tiles}}} do if s.get_tile(c[1], c[2]).name == "empty-space" then s.create_entity{{name = "tile-ghost", inner_name = "space-platform-foundation", position = {{c[1] + 0.5, c[2] + 0.5}}, force = "player"}} n = n + 1 end end
rcon.print(n .. " floor ghosts")
""")
FH = floor_of(H); write_floor(FH, "hull")
land = isle.HARD, isle.ROCKS, isle.RESERVED; isle.HARD, isle.ROCKS, isle.RESERVED = set(), set(), set()
both = flat(layout_loads("fkp 3 draw\ncover w\n" + "\n".join(h.dr.parts["a"] + s.dr.parts["a"]) + "\n"))
if c_ := invariant_clash(both): print("  CLASH", c_[:10])
pipes = isle.routed("sails.fk", "p_", both, window=(-11, -8, 7, 28), hands=("inserter",), keep=rect(-4, -4, 3, 3), reserve=False)
S_ = merge(flat(layout_loads("fkp 3 draw\ncover w\n" + "\n".join(s.dr.parts["a"]) + "\n")), pipes); FS = floor_of(merge(H, S_), FH, spans(pipes) | rect(-8, 17, -2, 20))
write_floor(FS, "sails")
body = [l for l in open(os.path.join(OUT, "sails.fkp")).read().splitlines()] if 0 else None
save(pipes, "sails_pipes"); open(os.path.join(OUT, "sails.fkp"), "w").write("fkp 3 draw\ncover w\n" + "\n".join([l for l in h.dr.parts["a"] if "medium-electric-pole" in l] + s.dr.parts["a"]) + "\n" + s.wires(h.posts))
print("hull:", bill(H)); print("sails:", bill(S_))
isle.HARD, isle.ROCKS, isle.RESERVED = land
# ---- raft.plan
from make_rocket import works, P, A7
dn = Draw("d_"); dn.put("pad", "cargo-landing-pad", 40, -38, attrs="request_filters=" + js({"sections": [{"index": 1, "filters": [{"index": 1, "name": "space-science-pack", "quality": "normal", "comparator": "=", "count": 1000}]}]}))
# the hand stands north of the belt: it drops on the far lane, the south one, and blue keeps the other
dn.put("whitein", "requester-chest", 36, -33, attrs=asks_attr({"space-science-pack": 100})); dn.put("whitein", "inserter", 36, -32, "N")
turn = Draw("t_")      # the west half of the first mine turned round: its ore goes to the second line, whose own mines are dug out
for x in range(-52, -42): turn.put("mine_turn", "transport-belt", x, 42, "W")
save(turn.layout(), "mine_turn"); turn2 = Draw("t2_")
for x in range(-42, -39): turn2.put("mine_turn2", "transport-belt", x, 42, "W")
save(turn2.layout(), "mine_turn2")
# a second maker of low density structure beside the copper furnaces' chest: twenty plates a piece need no robot; hub 2's requester brings steel and plastic
dn.put("lds2", "assembling-machine-2", 23, -31, attrs="recipe=low-density-structure"); dn.put("lds2", "fast-inserter", 25, -31, "E")
dn.put("lds2", "requester-chest", 20, -31, attrs=asks_attr({"steel-plate": 40, "plastic-bar": 100})); dn.put("lds2", "fast-inserter", 21, -31, "W")
dn.put("lds2", "inserter", 23, -29, "N", limit_attr("low-density-structure", 200)); dn.put("lds2", "storage-chest", 23, -28)
W2 = finish("raft", drop(world("rocket"), {(-7, 27), (-7, 17)}), dn.layout(), {"pad": lambda k: k.startswith("d_pad"), "whitein": lambda k: k.startswith("d_white"), "lds2": lambda k: k.startswith("d_lds2")}, keep=hubs_ground())
CU = sorted({int(e.xy[0]) if 0 else W2.xy(e)[0] for e in W2.entities.values() if e.name == 'stone-furnace' and W2.xy(e)[1] == -36})
plan = ["# Stage 5 (written by make_raft.py): the raft over Nauvis, white packs down to the labs.", "from pack_made",
 "on study repeat 1m when alert no-research do research mining-productivity-1 research-speed-2 worker-robots-speed-2 worker-robots-storage-1 mining-productivity-2 physical-projectile-damage-2 weapon-shooting-speed-2",
 "on white repeat 1m when alert no-research and research space-science-pack do research space-platform-thruster",
 "[ paste out/raft_poles.fkp @0,0 ghosts", "  paste out/pad.fkp @0,0 ghosts", "  paste out/mine_turn.fkp @0,0 ghosts force",
 "  decon -7,17,-7,17      # hub 2 too: its requester goes to the new maker of low density structure", "  decon -7,27,-7,27      # hub 3 has done its work: its requester hands the labs their white packs", "  at +1m", "  paste out/whitein.fkp @0,0 ghosts", "  paste out/lds2.fkp @0,0 ghosts",
 "  game --file platform.lua create name=raft", "  when used space-platform-starter-pack >= 1", "  at +2m", "  save raft_begun",
 "  game --file out/hull_floor.lua surface=platform-1", "  when made space-platform-foundation >= 250", "  at +25m      # floor first: a collector that stands while floor is laid round it can jam", "  paste out/hull.fkp @0,0 ghosts on platform-1", "  game --file ../spine/lua/meter.lua surface=platform-1", "]",
 "[ at +2m      # copper is what the works lack: twice the smelting on the same ground"] + works.job("steel-furnace", 8, {"stone-brick": 60}) + [f"  upgrade @{x},-36 stone-furnace steel-furnace" for x in CU[:8]] + ["  done1: game --file lua/state.lua", "]",
 "[ when done done1 and used space-platform-starter-pack >= 1"] + works.job("asteroid-collector", 3, {"processing-unit": 20, "electric-engine-unit": 32, "low-density-structure": 60}) + \
 works.job("crusher", 3, {"electric-engine-unit": 30, "low-density-structure": 60}) + works.job("solar-panel", 12, {"electronic-circuit": 90}) + works.job("electric-furnace", 1, {"advanced-circuit": 5, "stone-brick": 10}) + ["  save raft_parts", "]", "[ when research space-platform-thruster", "  save thrust_known", "  stop", "]", "end 3000m", ""]
open(os.path.join(HERE, "raft.plan"), "w").write("\n".join(plan))
spent = Draw("sp_"); spent.put("spent", "inserter", 39, -17, "W"); spent.put("spent", "steel-chest", 40, -17); spent.put("spent", "medium-electric-pole", 40, -18); clash_ = cells(spent.layout()) & cells(W2); spent.put("spent", "medium-electric-pole", 32, -20)
open(os.path.join(OUT, "spent.fkp"), "w").write(spent.text() + "w 0 copper +w/sp_spent_2 +w/sp_spent_3\n")
if clash_: print("  CLASH spent", clash_)
# ---- sails.plan
plan = ["# Stage 6 (written by make_raft.py): the raft gets engines and guns, and goes to look at Vulcanus.", "from thrust_known",
 "on study repeat 1m when alert no-research do research gun-turret physical-projectile-damage-2 weapon-shooting-speed-2 planet-discovery-vulcanus logistic-system",
 "[ paste out/spent.fkp @0,0 ghosts      # the reactor stops for good when fifty spent cells lie in it: that came at 13:30 and took the robots, the hands and everything with it", "  paste out/mine_turn2.fkp @0,0 ghosts force      # steel for the deck is what is short", "  game --file out/sails_floor.lua surface=platform-1", "  when done parts and made space-platform-foundation >= %d" % (250 + len(FS)), "  at +25m", "  paste out/sails_pipes.fkp @0,0 ghosts on platform-1", "  paste out/sails.fkp @0,0 ghosts on platform-1", "  at +30m", "  save sails_up", "  when research planet-discovery-vulcanus",
 "  sent: game --file lua/route.lua name=raft nauvis:firearm-magazine>1700 vulcanus:firearm-magazine>1200", "  at +60m", "  game --file lua/voyage.lua", "  save voyage", "  stop", "]",
 "[ when research gun-turret"] + works.job("thruster", 1, {"processing-unit": 20, "electric-engine-unit": 10}) + works.job("gun-turret", 9, {"iron-plate": 60, "iron-gear-wheel": 40}) + works.job("solar-panel", 16, {"electronic-circuit": 90}) + ["  parts: game --file lua/state.lua", "]", "end 3000m", ""]
open(os.path.join(HERE, "sails.plan"), "w").write("\n".join(plan))
