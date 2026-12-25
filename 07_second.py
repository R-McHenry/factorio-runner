"""Step 7: assembler 2 and the steel furnace, each with a control block; the first block makes all of it."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
# buildings first: they are asked for by name, and chosen only when every part lies ready, so they hold nothing up; the everyday parts come after
AM1 = ["steel-furnace", "assembling-machine-2", "electric-mining-drill", "constant-combinator", "arithmetic-combinator", "decider-combinator", "medium-electric-pole", "pipe-to-ground", "transport-belt",
       "iron-gear-wheel", "copper-cable", "electronic-circuit", "iron-stick", "pipe", "engine-unit", "inserter", "automation-science-pack", "logistic-science-pack"]
T1 = {"iron-gear-wheel": 40, "copper-cable": 120, "electronic-circuit": 50, "iron-stick": 10, "pipe": 20, "transport-belt": 30, "inserter": 15, "decider-combinator": 2, "constant-combinator": 1, "arithmetic-combinator": 1, "automation-science-pack": 30, "logistic-science-pack": 10}
AM2 = ["advanced-circuit", "engine-unit", "pump", "pumpjack", "oil-refinery", "chemical-plant", "storage-tank", "electric-furnace", "inserter", "fast-inserter", "chemical-science-pack", "logistic-science-pack", "automation-science-pack"]
T2 = {"advanced-circuit": 15, "engine-unit": 6, "inserter": 15, "chemical-science-pack": 30, "logistic-science-pack": 30, "automation-science-pack": 20}
STONE = ["stone-brick", ("steel-plate", 10, 3), "copper-plate", "iron-plate"]       # steel only with fifty plates in stock: a half-fed run waits for plates this furnace alone would make
TS = {"copper-plate": 150, "iron-plate": 200, "stone-brick": 0, "steel-plate": 0}
STEEL = [("steel-plate", 6, 4), "iron-plate", "copper-plate", "stone-brick"]
TF = {"steel-plate": 40, "iron-plate": 200, "copper-plate": 150, "stone-brick": 10}
def rows(b, am2=True):
    B = Brain(b)
    B.crafter(5, AM1, .5, T1, "assembling-machine-1")
    if am2: B.crafter(10, AM2, .75, T2, "assembling-machine-2"); B.furnace(25, STEEL, 2, TF, "steel-furnace")
    B.furnace(20, STONE, 1, TS, "stone-furnace"); return B
def stockwire(b, B):
    """the stock: roboport -> its pole -> the machines' poles -> the blocks' first poles"""
    rp = E(b, "roboport", 6, 6, w=4, h=4, control_behavior=dict(read_items_mode=1)); P = {p: E(b, "medium-electric-pole", *p) for p in [(8, 11), (0, 12), (-9, 12), (-9, 17), (-9, 7)]}
    for a, c in [((8, 11), (0, 12)), ((0, 12), (-9, 12)), ((-9, 12), (-9, 17)), ((-9, 12), (-9, 7))]: b.wire(P[a], 1, P[c], 1); b.wire(P[a], 5, P[c], 5)
    b.wire(rp, 1, P[(8, 11)], 1); b.wire(P[(-9, 17)], 1, B.rows[20]["pole"], 1); b.wire(P[(-9, 7)], 1, B.rows[5]["pole"], 1); b.wire(P[(-9, 7)], 5, B.rows[5]["pole"], 5)
def count(b):
    n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    return n
KEYS = "iron-ore copper-ore iron-plate copper-plate steel-plate iron-gear-wheel electronic-circuit decider-combinator engine-unit automation-science-pack logistic-science-pack chemical-science-pack".split()
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g); learn(g)
    b = BP(); B = rows(b, am2=False); stockwire(b, B); g.paste(b); tidy(g, b); built(g, 1800, "first block, new list")
    g.lua("while #F.research_queue>0 do F.cancel_current_research() end"); h.research("automation-2", "advanced-material-processing", "engine", "fluid-handling", "oil-gathering", "research-speed-1", "research-speed-2")
    targets(g, 20, stone_brick=10, steel_plate=20); b2 = BP(); B = rows(b2); stockwire(b2, B); n = count(b2)
    print(n); bring(g, {"steel-plate": 8, "stone-brick": 10}); targets(g, 20, stone_brick=0)
    g.until("F.technologies['automation-2'].researched", 9000, 30); targets(g, 5, assembling_machine_2=1, decider_combinator=n["decider-combinator"]-int(g.lua("rcon.print(S.count_entities_filtered{name='decider-combinator'})")), constant_combinator=6, arithmetic_combinator=4)
    g.paste(b2); tidy(g, b2); targets(g, 5, assembling_machine_2=1, decider_combinator=20, constant_combinator=4, arithmetic_combinator=4); targets(g, 20, steel_plate=20); h.known("advanced-material-processing", 20000); targets(g, 5, steel_furnace=1); built(g, 14400, "second assembler and steel furnace"); targets(g, 5, steel_furnace=0, assembling_machine_2=0, decider_combinator=2, constant_combinator=1, arithmetic_combinator=1); targets(g, 20, steel_plate=0)
    upgrade(g, INS_X, 20, "inserter", "fast-inserter"); g.save("s07b"); table(g, 3000, KEYS)
