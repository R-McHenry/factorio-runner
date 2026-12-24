"""draw1.py: the opening, the first mines and the two smelting arrays."""
from world import *
kit()
# ---- the plant (compiled by the toolkit, designs/plant.fk) keeps its ground: cells read from its file
def load(name, soft=False):
    """take a layout made by the router into the world, so later layers keep clear and hook on to its poles"""
    from fk.api import read_layout
    lay = read_layout(os.path.join(OUT, name + ".fkp")); l = W.layer(name); inv = "N NNE NE ENE E ESE SE SSE S SSW SW WSW W WNW NW NNW".split()
    for k, e in lay.entities.items():
        x, y = lay.xy(e); d = inv[lay.dir(e) or 0]
        if W.occ.get((x, y), (None,))[0] == e.name and e.name in POLE: continue
        l.put(e.name, x, y, d, key=f"{name}:{k}")
    return l
PLANT = os.path.exists(OUT + "/plant.fkp")
if PLANT:
    plant = load("plant"); pp = W.layer("plantpoles"); pp.e = {}
    # the turbines and the fuel hand onto the kit's grid
    for k, v in plant.e.items():
        if v[0] in ("steam-turbine", "inserter"): pp.e[k] = v
    ghosts = set(pp.e); 
    cover0 = pp.uncovered
    pp.uncovered = lambda: [k for k in pp.e if (pp.e[k][0] == "steam-turbine" or k in ghosts) and pp.e[k][0] not in POLE and not any(Layer._sup(q, v[0], *pp.e[k][:4]) for q, v in W.poles.items())]
    pp.cover()
    for k in ghosts: del pp.e[k]
    pp.uncovered = lambda: []
    pp.write()

# ground held for what comes later: no pole is set there by the machine
for x in range(-34, 27):
    for y in list(range(22, 36)) + list(range(37, 42)) + list(range(43, 63)): W.soft.add((x, y))
for x in range(24, 260):
    for y in range(22, 41): W.soft.add((x, y))
# ---- robot-fed hubs: one asking chest, four sides
def side(o, d, dist): dx, dy = D[d]; return o[0] + dx * dist, o[1] + dy * dist
def bench_frame(l, o, d, item, limit, eats, chest=True):
    l.put("inserter", *side(o, d, 1), OPP[d], **filt(*eats))
    l.put("inserter", *side(o, d, 5), OPP[d], **below(item, limit))
    if chest and side(o, d, 6) not in W.occ: l.put("passive-provider-chest", *side(o, d, 6))
def machine(name, o, d, recipe, n="assembling-machine-1"):
    l = Layer(W, name); x, y = side(o, d, 3); l.put(n, x, y, force=True, **({"recipe": recipe} if recipe else {})); l.write()
H1, H2, H3, H4 = (26, 2), (26, -11), (-5, 14), (44, 7)
frame = W.layer("hubs")
frame.put("requester-chest", *H1, **want(iron_plate=30, copper_plate=20, copper_cable=30, stone=15))
bench_frame(frame, H1, "N", "copper-cable", 60, ["copper-plate"])
bench_frame(frame, H1, "E", "electronic-circuit", 40, ["iron-plate", "copper-cable"])
bench_frame(frame, H1, "S", "iron-gear-wheel", 40, ["iron-plate"])
bench_frame(frame, H1, "W", "stone-furnace", 16, ["stone"])
frame.put("requester-chest", *H2, **want(iron_plate=30, copper_plate=10, iron_gear_wheel=20, electronic_circuit=20, transport_belt=8, automation_science_pack=6))
bench_frame(frame, H2, "N", "lab", 1, ["electronic-circuit", "iron-gear-wheel", "transport-belt", "automation-science-pack"])
bench_frame(frame, H2, "E", "automation-science-pack", 30, ["copper-plate", "iron-gear-wheel"])
bench_frame(frame, H2, "S", "assembling-machine-1", 4, ["electronic-circuit", "iron-gear-wheel", "iron-plate"])
bench_frame(frame, H2, "W", "electric-mining-drill", 12, ["electronic-circuit", "iron-gear-wheel", "iron-plate"])
# hub 3 smelts the kit's ore: four stone furnaces
frame.put("requester-chest", *H3, **want(iron_ore=20, copper_ore=30, coal=10))
for d in "NSW":
    ore, plate = ("copper-ore", "copper-plate") if d in "NW" else ("iron-ore", "iron-plate")
    frame.put("inserter", *side(H3, d, 1), OPP[d], **filt(ore, "coal"))
    fx, fy = {"N": (0, -2), "E": (3, 0), "S": (0, 3), "W": (-2, 0)}[d]
    frame.put("stone-furnace", H3[0] + fx, H3[1] + fy)
    frame.put("inserter", *side(H3, d, 4), OPP[d]); frame.put("storage-chest", *side(H3, d, 5))
hub4 = W.layer("hub4")
hub4.put("requester-chest", *H4, **want(iron_plate=60, iron_gear_wheel=20, electronic_circuit=20))
bench_frame(hub4, H4, "N", "transport-belt", 300, ["iron-plate", "iron-gear-wheel"])
bench_frame(hub4, H4, "E", "inserter", 60, ["electronic-circuit", "iron-gear-wheel", "iron-plate"])
bench_frame(hub4, H4, "W", "iron-gear-wheel", 60, ["iron-plate"], chest=False); hub4.put("active-provider-chest", *side(H4, "W", 6))
for d, r in (("N", "transport-belt"), ("E", "inserter"), ("W", "iron-gear-wheel")): hub4.put("assembling-machine-1", *side(H4, d, 3), recipe=r)
for o in (H1, H2):          # the machines' cells are held for them
    for d in "NESW":
        x, y = side(o, d, 3)
        for a in (-1, 0, 1):
            for b in (-1, 0, 1): W.occ[(x + a, y + b)] = ("bench", x, y, "N", "hubs")
frame.cover(); frame.write()
for nm, o, d, r in (("cable", H1, "N", "copper-cable"), ("circuit", H1, "E", "electronic-circuit"), ("gear", H1, "S", "iron-gear-wheel"), ("kiln", H1, "W", "stone-furnace"),
                    ("labmake", H2, "N", "lab"), ("red", H2, "E", "automation-science-pack"), ("maker", H2, "S", "assembling-machine-1"), ("drills", H2, "W", "electric-mining-drill"),
                    ): machine("m_" + nm, o, d, r)
ml = Layer(W, "m_lab"); ml.put("lab", *side(H2, "N", 3), force=True); ml.put("inserter", *side(H2, "N", 1), "S", force=True, **filt("automation-science-pack")); ml.write()

# ---- roboports: the kit's five
ports = W.layer("ports1")
ports.put("roboport", 0, 58); ports.put("roboport", 54, 18); ports.put("roboport", -40, 14)
for y in (22, 28, 36, 42, 48, 56): ports.put("medium-electric-pole", 3, y)
for x in (-21, -13, -5, 11, 19): ports.put("medium-electric-pole", x, 28)
for c in ((29, 14), (37, 14), (45, 14), (51, 15), (25, 27), (31, 27), (38, 32), (43, 39), (-21, 48), (-13, 48), (-5, 48), (-21, 56), (-21, 64)): ports.put("medium-electric-pole", *c)
ports.cover(); ports.write()

hub4.cover(); hub4.write()
more = Layer(W, "hubs2")         # the same hands with higher limits, once the arrays run
for o, d, item, n in ((H1, "W", "stone-furnace", 40), (H2, "S", "assembling-machine-1", 20), (H4, "E", "inserter", 100), (H1, "S", "iron-gear-wheel", 80), (H1, "E", "electronic-circuit", 80)):
    more.put("inserter", *side(o, d, 5), OPP[d], force=True, **below(item, n))
more.write()
sp = Layer(W, "m_smallpoles")     # hub 2's bench of red packs makes small poles until the mall stands
sp.put("requester-chest", *H2, force=True, **want(iron_plate=30, copper_plate=10, iron_gear_wheel=20, electronic_circuit=20, automation_science_pack=6, wood=20, copper_cable=30))
sp.put("inserter", *side(H2, "E", 1), "W", force=True, **filt("wood", "copper-cable"))
sp.put("inserter", *side(H2, "E", 5), "W", force=True, **below("small-electric-pole", 120))
sp.put("assembling-machine-1", *side(H2, "E", 3), force=True, recipe="small-electric-pole"); sp.write()
# ---- pits: burner drills over furnaces, on ground the mine takes last
pits = W.layer("pits"); FUEL = []
def pitpair(x, y):
    global FUEL
    for fx in (x, x + 5):
        pits.put("burner-mining-drill", fx - 1, y - 1, "S"); pits.put("stone-furnace", fx, y + 2)
        FUEL += [("burner-mining-drill", fx - 1, y - 1), ("stone-furnace", fx, y + 2)]
    pits.put("inserter", x + 1, y + 1, "W"); pits.put("storage-chest", x + 2, y + 1); pits.put("inserter", x + 3, y + 1, "E")
for x, y in ((-10, 67), (-10, 71), (-10, 75)): pitpair(x, y)
pits.put("burner-mining-drill", 46, 40, "S"); pits.put("storage-chest", 47, 42); pits.put("burner-mining-drill", 49, 41, "W")
FUEL += [("burner-mining-drill", 46, 40), ("burner-mining-drill", 49, 41)]
pits.cover(); pits.write()
c0 = W.layer("coal0"); c0.put("electric-mining-drill", 47, 44, "N"); c0.cover(); c0.write()

# ---- mines: a belt with drills either side; a pole in the gap after every second drill reaches all four
def richness(ore, x, y): return sum(ORE[ore].get((x + a, y + b), 0) for a in range(-2, 3) for b in range(-2, 3))
def mine(l, ore, axis, at, lo, hi, flow, least=900, kind="medium-electric-pole", end=None):
    """axis 'v': the belt is column `at`, drills at at-2 and at+2 from lo to hi; the belt flows `flow` to `end`"""
    n = 0; used = []
    c = lo + 1; k = 0; gaps = []
    while c + 1 <= hi:
        for s in (-2, 2):
            x, y = (at + s, c) if axis == "v" else (c, at + s)
            if richness(ore, x, y) < least: continue
            if any(q in W.occ for q in foot("electric-mining-drill", x, y)): continue
            face = {("v", -2): "E", ("v", 2): "W", ("h", -2): "S", ("h", 2): "N"}[axis, s]
            l.put("electric-mining-drill", x, y, face); n += 1; used.append(c)
        k += 1
        if k % 2 == 0: gaps.append(c + 2); c += 4
        else: c += 3
    a, b = min(used) - 1, max(used) + 1
    first, lastc = (b, a) if flow in "NW" else (a, b)
    return n, first, lastc, gaps, used
def mine_poles(l, axis, at, gaps, used, kind="medium-electric-pole"):
    for g in gaps:
        if min(used) - 3 <= g <= max(used) + 3:
            c = (at - 1, g) if axis == "v" else (g, at - 1)
            if c not in W.occ: l.put(kind, *c)
def array(l, x0, y, n, half, furnace="stone-furnace", belt="transport-belt", ins="inserter", poles="medium-electric-pole"):
    """half 'n' or 's': one furnace row between its in-belt and the shared out-belt at y+5"""
    for k in range(n):
        x = x0 + 2 * k
        if half == "n": l.put(ins, x, y + 1, "N"); l.put(furnace, x + 1, y + 3); l.put(ins, x, y + 4, "N")
        else: l.put(ins, x, y + 9, "S"); l.put(furnace, x + 1, y + 8); l.put(ins, x, y + 6, "S")
    for k in range(3, 2 * n, 8):
        if (x0 + k, y + 4 if half == "n" else y + 6) in W.occ: continue
        l.put(poles, x0 + k, y + 4 if half == "n" else y + 6)
    yy = y if half == "n" else y + 10
    l.path([(x0 - 1, yy), (x0 + 2 * n - 1, yy)], belt)
    if (x0, y + 5) not in W.occ: l.path([(x0, y + 5), (x0 + 2 * n, y + 5)], belt)
X0, YI, YC, N = -24, 44, 24, 24
# the pits' ground is taken last: mines may stand on it once they are gone
for c, v in list(W.occ.items()):
    if v[4] == "pits" and v[0] not in POLE and v[2] > 50: del W.occ[c]
for p in [p for p, v in W.poles.items() if v[2] == "pits" and p[1] > 50]: W.occ.pop(p, None); W.poles.pop(p)

fe1 = W.layer("iron1")
array(fe1, X0, YI, N, "n")
n, a, b, g, u = mine(fe1, "iron-ore", "v", -20, 66, 90, "N"); mine_poles(fe1, "v", -20, g, u); print("iron col -20", n)
P1 = [(-20, a), (-20, 60), (-27, 60), (-27, 47), (-25, 47), (-25, 45)]
fe1.path(P1)
# coal comes with it: the trunk west along y 39, two splitters, four ways
co = W.layer("coal1")
n, a, b, g, u = mine(co, "coal", "h", 50, 36, 60, "W"); mine_poles(co, "h", 50, g, u); print("coal row 50", n)
co.put("splitter", -23, 39, "W"); co.put("splitter", -24, 38, "W"); co.put("splitter", -24, 40, "W")
co.path([(a, 50), (31, 50), (31, 39), (-22, 39)])
co.path([(-25, 41), (-25, 43)])
co.path([(-25, 38), (-25, 35)])                                  # to copper's southern in-belt
co.path([(-25, 39), (-27, 39), (-27, 26), (-25, 26), (-25, 25)])   # and its northern one
co.path([(-25, 40), (-29, 40), (-29, 52), (-25, 52), (-25, 53)])   # iron's southern one
co.cover(); co.write()
fe1.path([(25, 49), (28, 49), (28, 29), (36, 29)])
fe1.put("fast-inserter", 32, 28, "S", **below("iron-plate", 400)); fe1.put("storage-chest", 32, 27)
fe1.cover(); fe1.write()
st = W.layer("stone1")
st.put("electric-mining-drill", 64, -9, "S"); st.put("electric-mining-drill", 64, -5, "N"); st.put("storage-chest", 64, -7); st.cover(); st.write()
cu1 = W.layer("copper1")
array(cu1, X0, YC, N, "n")
n, a, b, g, u = mine(cu1, "copper-ore", "h", 25, -56, -36, "E"); mine_poles(cu1, "h", 25, g, u); print("copper row 25", n, a, b)
cu1.path([(a, 25), (-33, 25), (-33, 22), (-25, 22), (-25, 23)])
cu1.path([(25, 29), (26, 29), (26, 25), (36, 25)])
cu1.put("fast-inserter", 32, 24, "S", **below("copper-plate", 400)); cu1.put("storage-chest", 32, 23)
cu1.cover(); cu1.write()
json.dump([[n, x, y] for n, x, y in FUEL], open(H + "/fuel.json", "w"))
