"""Second game: ten of the kit's storage chests beside the machines (in the east first: every part thrown back flew 35 tiles and all fifty logistic robots were busy); the electric furnace with its block; the beacon; the goods for purple packs."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s14 = importlib.import_module("14_efurnace"); s11 = s14.s11; s9 = s14.s9; s17 = importlib.import_module("17_beacon"); from brain import *
def field(n):
    b = BP()
    for k in range(n): E(b, "storage-chest", -5+k % 5, 17+k//5)
    return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); g.paste(field(10)); targets(g, 5, decider_combinator=2, arithmetic_combinator=1, constant_combinator=1, transport_belt=30, electric_mining_drill=0, pipe_to_ground=0, engine_unit=12)
    h.research("advanced-material-processing-2", "effect-transmission", "railway", "productivity-module", "research-speed-3")
    targets(g, 10, stone_brick=0, electric_furnace=1); g.until("F.technologies['advanced-material-processing-2'].researched", 72000, 60, "electric furnace known"); print(g.clock(), "furnace known", flush=True)
    print("ready", bring(g, {"electric-furnace": 1}, 36000), g.clock(), flush=True); targets(g, 5, decider_combinator=14, arithmetic_combinator=4, constant_combinator=2); bring(g, {"decider-combinator": 10, "arithmetic-combinator": 4}, 7200)
    b = s9.whole(); relay(g, b); g.paste(b.part(lambda x, y, n: x > 12.9 and y < 0 and n in ("medium-electric-pole", "electric-furnace", "requester-chest", "passive-provider-chest", "inserter")))
    built(g, 1800, "electric furnace"); targets(g, 5, decider_combinator=2, arithmetic_combinator=1, constant_combinator=1)
    targets(g, 10, electric_furnace=6, rail=240, productivity_module=6, production_science_pack=8)
    g.save("s32")
