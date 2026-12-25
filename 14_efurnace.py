"""Step 14: plates are short (iron 5, copper 0 at 51h): the electric furnace, in the east, with its own block."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s13 = importlib.import_module("13_production"); s11 = s13.s11; s9 = s13.s9; from brain import *
lack = lambda n, k: (n, 2, None, [cond(n, "<", k, R)])
EL = [lack("copper-plate", 90), lack("iron-plate", 60), ("steel-plate", 12, 14), "iron-plate", "copper-plate", "stone-brick"]; TE = {"iron-plate": 400, "copper-plate": 300, "steel-plate": 150, "stone-brick": 40}
s9.s7.STEEL[0:0] = [lack("copper-plate", 40)]
old = s9.whole
def whole():
    b = old(); B = Brain(b); at = lambda x, y: next(e["entity_number"] for e in b.ents if e["position"] == dict(x=x+.5, y=y+.5))
    if Brain.TRUNK:      # step 34: row 30 of the same column
        m = B.furnace(30, EL, 4, TE, "electric-furnace", dwell_s=40, size=3, fuel=False)
        for k in (1, 5): b.wire(at(-15, 25), k, m["pole"], k)
        return b
    m = B.furnace(-3, EL, 4, TE, "electric-furnace", dwell_s=40, size=3, fuel=False, ox=40); p = E(b, "medium-electric-pole", 19, -2)
    for k in (1, 5): b.wire(at(13, -1), k, p, k); b.wire(p, k, m["pole"], k)
    return b
s9.whole = whole
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = whole(); print(s9.s7.count(b))
    targets(g, 5, decider_combinator=10, arithmetic_combinator=4, constant_combinator=2); print("ready", bring(g, {"electric-furnace": 1, "arithmetic-combinator": 4, "decider-combinator": 10}, 7200), g.clock())
    relay(g, b); g.paste(b.part(lambda x, y, n: x > 12.9 and y < 0 and n in ("medium-electric-pole", "electric-furnace", "requester-chest", "passive-provider-chest", "inserter")))
    built(g, 1800, "electric furnace"); targets(g, 5, decider_combinator=2, arithmetic_combinator=1, constant_combinator=1); g.run(60); print(Hand(g).status()[:600]); g.save("s14")
