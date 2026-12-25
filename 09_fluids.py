"""Step 9: advanced oil. One chemical plant and assembler 2 each have one port that several fluids share, through valve pumps."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s7 = importlib.import_module("07_second"); s8 = importlib.import_module("08_oil")
from brain import *
jam = lambda f, n: [cond(f, ">=", n, R)]                    # the refinery's own box fills only when its pipe is full: that reads as a level
jam_not_gas = [cond("petroleum-gas", "<", 100, R)]      # since step 37 the gas has a store: while that is full there is nothing to relieve
def relief(fluid, full, k):
    """solid fuel out of a full box, but only while plastic or sulfur is short: 3 wells made 38,000 of it by 95h and filled every chest. One turn of the clock (k) is this fluid's own, full or not"""
    o = []
    for want in ("plastic-bar", "sulfur"):
        for when in (jam(fluid, full)+jam_not_gas+phase(1, 6), phase(k, k+1)): o += [cond("solid-fuel", "<", "solid-fuel", R, G, kind="or"), cond(want, "<", want, R, G)]+when
    return o[1:]
# the relief comes first: a full light or heavy box stops the refinery, and with it the gas all else here waits for;
# every fluid has a turn of its own, so a rest in the shared pipe is used up and cannot bar the way for ever
CHEM = [("solid-fuel-from-heavy-oil", 1, 1, relief("heavy-oil", 60, 1)), ("solid-fuel-from-light-oil", 1, 1, relief("light-oil", 90, 3)), ("lubricant", 1, 1, phase(4, 5)+[cond("electric-engine-unit", "<", "electric-engine-unit", R, G), cond("engine-unit", ">=", 1, R)]), ("sulfur", 2, None, phase(0, 6)), ("plastic-bar", 2, None, phase(0, 6)), ("solid-fuel-from-petroleum-gas", 1, 1, jam("petroleum-gas", 100)+[cond("rocket-fuel", "<", "rocket-fuel", R, G)]), "sulfuric-acid"]
TC = {"sulfur": 20, "plastic-bar": 400, "solid-fuel": 40000, "sulfuric-acid": 3000, "lubricant": 1, "electric-engine-unit": 0}      # lubricant is made while electric engines are asked for and engines lie there
AM2 = ["advanced-circuit", "engine-unit", "pump", "storage-tank", "electric-furnace", ("processing-unit", 2, 2, phase(0, 2)), ("electric-engine-unit", 2, 2, phase(2, 3)), ("rocket-fuel", 1, 2, phase(3, 4)), ("concrete", 2, 2, phase(4, 5)), "low-density-structure", "inserter", "fast-inserter", "chemical-science-pack", "logistic-science-pack", "automation-science-pack"]
T2 = {"advanced-circuit": 15, "engine-unit": 6, "inserter": 15, "chemical-science-pack": 30, "logistic-science-pack": 30, "automation-science-pack": 20}
def ptg(b, x, y, d): return E(b, "pipe-to-ground", x, y, d)       # d: the side its open end looks to
def rows(b):
    B = Brain(b); B.crafter(5, s7.AM1, .5, s7.T1, "assembling-machine-1"); a2 = B.crafter(10, AM2, 1.05, T2, "assembling-machine-2", dwell_s=40, reads=True, direction=4, out_y=1)      # turned: its fluid port looks east
    B.furnace(25, s7.STEEL, 3, s7.TF, "steel-furnace"); B.furnace(20, s7.STONE, 1, s7.TS, "stone-furnace"); s7.stockwire(b, B); return B, a2
def fluids(b, B, a2):
    P = {}
    def pole(*p):
        if p not in P: P[p] = E(b, "medium-electric-pole", *p)
        return P[p]
    find = lambda x, y: next(e["entity_number"] for e in b.ents if e["position"] == dict(x=x+.5, y=y+.5))
    # wells, refinery: crude from the east, water from the plant's line in the west
    E(b, "pumpjack", 15, -11, w=3, h=3); pipes(b, [(17, -12), (17, -22), (8, -22), (8, -20)])
    rf = E(b, "oil-refinery", 7, -19, 8, w=5, h=5, recipe="advanced-oil-processing", control_behavior=dict(read_contents=True, include_in_crafting=False))
    pipes(b, [(-12, -8), (-1, -8), (-1, -3)]); pipes(b, [(-7, -9), (-7, -20), (6, -20)]); ptg(b, 7, -20, 12); ptg(b, 9, -20, 4); pipes(b, [(10, -20), (10, -20)])
    # mains: gas x 7, light x 9, heavy x 11
    pipes(b, [(9, -14), (9, -6)])
    pipes(b, [(7, -14), (7, -13)]); ptg(b, 7, -12, 0); ptg(b, 7, -8, 8); pipes(b, [(7, -7), (7, -5), (4, -5)])                    # gas dives under the western pumpjack
    pipes(b, [(11, -14), (11, -13)]); ptg(b, 10, -13, 4); ptg(b, 5, -13, 12); pipes(b, [(4, -13), (4, -9)])                         # heavy goes west above it
    E(b, "pumpjack", 10, -11, w=3, h=3); pipes(b, [(12, -12), (16, -12)])
    E(b, "pumpjack", 5, -11, 8, w=3, h=3); pipes(b, [(5, -8), (5, -8)]); ptg(b, 6, -8, 12); ptg(b, 13, -8, 4); pipes(b, [(14, -8), (14, -11)])
    ptg(b, 4, -7, 12); ptg(b, 8, -7, 4); 
    # the chemical plant
    m = B.row(0, CHEM, 1, TC, ox=-2)
    c = E(b, "chemical-plant", -1, -2, w=3, h=3, control_behavior=dict(set_recipe=True, read_contents=True, include_in_crafting=False, read_ingredients=True, **WORK))
    q = E(b, "requester-chest", -3, -1, **req(circuit=True)); E(b, "inserter", -2, -1, 12); E(b, "inserter", 2, -1, 12); E(b, "active-provider-chest", 3, -1)
    # an open pump at the port is a one-way door: acid takes water alone, which joins both ports, and it ran out backwards into the shared pipe
    b.add("pump", 1.5, -3, 8); pipes(b, [(1, -5), (1, -9)])
    v = [B.valve((3, y+.5), 12, f, (0, dy), h) for y, f, dy, h in ((-5, "petroleum-gas", -5, 60), (-7, "light-oil", -7, 20), (-9, "heavy-oil", -9, 30))]
    t = B.pulse(4, -3, 3, -2); b.wire(t, 3, v[0], 1)
    b.wire(m["recipe"], 3, pole(-13, 1), 1); b.wire(m["parts"], 4, pole(-13, 1), 2)
    for u, w in (((-13, 1), (-9, -1)), ((-9, -1), (-4, 1))):
        for k in (1, 2, 5): b.wire(pole(*u), k, pole(*w), k)
    b.wire(m["pole"], 5, pole(-9, -1), 5); b.wire(pole(-4, 1), 1, c, 1); b.wire(pole(-4, 1), 2, q, 2); b.wire(q, 2, v[0], 2); b.wire(c, 1, v[0], 1)
    for i in (0, 1): b.wire(v[i], 1, v[i+1], 1); b.wire(v[i], 2, v[i+1], 2)
    # its outputs: acid from the left port into the tank, lubricant from the right one
    b.add("pump", -.5, 2, 8, fluid_filter="sulfuric-acid"); pipes(b, [(-1, 3), (-1, 4)]); tk = E(b, "storage-tank", -4, 2, w=3, h=3)
    b.add("pump", 1.5, 2, 8, fluid_filter="lubricant"); pipes(b, [(1, 3), (1, 5), (11, 5)])
    # assembler 2's port looks east at -8,10. The pump there is its one-way door: at a change of recipe a machine pushes what is in its box back into the pipe,
    # and with no way back it is voided. Behind it the row of valves: water, acid, lubricant from the north, light oil from the south
    b.add("pump", -7, 10.5, 12); pipes(b, [(-6, 10), (-6, 8), (1, 8)]); pipes(b, [(-6, -7), (-6, 5)]); pipes(b, [(-2, 5), (-2, 5)])
    w = [B.valve((x+.5, 7), 8, f, dxy, 6 if f == "sulfuric-acid" else 300 if f == "water" else 30, 500 if f == "water" else 110) for x, f, dxy in ((-6, "water", (-5, 6)), (-2, "sulfuric-acid", (-3, 6)), (1, "lubricant", (0, 6)))]
    w.append(B.valve((-3.5, 10), 0, "light-oil", (-2, 9), 20)); t = B.pulse(0, 9, 1, 9); b.wire(t, 3, w[3], 1)
    pipes(b, [(-4, 11), (-4, 11)]); ptg(b, -3, 11, 12); ptg(b, 6, 11, 4); ptg(b, 7, 11, 12); ptg(b, 11, 11, 4); pipes(b, [(12, 11), (12, 11)])
    ptg(b, 12, 10, 8); ptg(b, 12, 5, 0); ptg(b, 12, 4, 8); ptg(b, 12, -5, 0); pipes(b, [(10, -6), (12, -6)])
    j = find(-9, 7); b.wire(a2["chest"], 2, j, 2); b.wire(j, 2, w[0], 2); b.wire(a2["machine"], 1, w[0], 1)
    for i in (0, 1, 2): b.wire(w[i], 1, w[i+1], 1); b.wire(w[i], 2, w[i+1], 2)
    # what stands in tank and refinery joins the stock (red)
    b.wire(tk, 1, j, 1); e = [(8, 11), (12, 7), (13, -1), (13, -10), (5, -14)]; P[(8, 11)] = find(8, 11)
    for u, z in zip(e, e[1:]): b.wire(pole(*u), 5, pole(*z), 5); b.wire(pole(*u), 1, pole(*z), 1)
    b.wire(pole(5, -14), 1, rf, 1)
    for u, z in (((4, 1), (2, -6)), ((-4, 1), (4, 1)), ((-4, 1), (-4, 5)), ((-4, 5), (-1, 9))): b.wire(pole(*u), 5, pole(*z), 5)
WELLS = [1]      # pumpjacks set; step 20 makes it three
def whole():
    b = BP(); B, a2 = rows(b); fluids(b, B, a2); cells = {}; b.ents = [e for e in b.ents if e["name"] != "pumpjack" or WELLS[0] > 1 or e["position"]["x"] > 16]
    for e in b.ents:
        k = (e["position"]["x"], e["position"]["y"])
        if k in cells: print("  !! twice at", k, cells[k], e["name"])
        cells[k] = e["name"]
    return b
def orders(g, b, **k):
    """what the building needs, said after the paste"""
    n = s7.count(b); have = lambda x: int(g.lua(f"rcon.print(S.count_entities_filtered{{name='{x}'}})")); st = Hand(g).stock()
    lack = {x: n[x]-have(x)-0 for x in ("pump", "storage-tank", "pipe-to-ground", "pipe", "decider-combinator", "constant-combinator", "medium-electric-pole", "inserter")}
    print("lack", lack, flush=True)
    targets(g, 5, decider_combinator=max(2, lack["decider-combinator"]), constant_combinator=max(1, lack["constant-combinator"]), pipe_to_ground=lack["pipe-to-ground"], pipe=max(20, lack["pipe"]))
    targets(g, 10, pump=lack["pump"], storage_tank=lack["storage-tank"], **k)
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); b = whole(); print(s7.count(b))
    if len(sys.argv) > 2 and sys.argv[2] == "go":
        h.request(-1, 27, {f"{k}-science-pack": 6 for k in ("automation", "logistic", "chemical", "production")})
        h.research("plastics", "sulfur-processing", "advanced-circuit", "chemical-science-pack", "modules", "speed-module", "advanced-oil-processing", "lubricant", "processing-unit")
        g.until("F.technologies['advanced-oil-processing'].researched and F.technologies['lubricant'].researched and F.technologies['processing-unit'].researched", 36000, 60, "studies for the fluids")
        strip(g, b, "{{-12,-23},{18,12}}"); g.lua("S.find_entity('assembling-machine-2',{-9.5,10.5}).direction=4")
        g.paste(b); tidy(g, b); orders(g, b); built(g, 14400, "fluid works"); g.save("s09")
        # pumps set down before their wires ran open for a moment: the shared pipes come up once more, now that all is wired
        for area in ("{{1.1,-8.9},{1.9,-4.1}}", "{{-5.9,8.1},{1.9,10.9}}"):
            g.lua(f"for _,e in pairs(S.find_entities_filtered{{name='pipe',area={area}}}) do e.order_deconstruction(F) end")
            g.until(f"S.count_entities_filtered{{name='pipe',area={area}}}==0", 300, 2, "shared pipe up")
        g.paste(b); built(g, 600, "shared pipes relaid"); targets(g, 5, decider_combinator=2, constant_combinator=1, pipe_to_ground=0, pipe=20); targets(g, 10, pump=0, storage_tank=0); g.save("s09")
