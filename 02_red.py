"""Step 2: furnace, lab, red packs, the first electric drill on iron. Hand-set recipes: no combinators yet."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
def furnace(h, ore, n=50): h.request(REQ_X, ROW["stone"], {ore: n, "coal": 5})
def packs(h, tech, items=("automation-science-pack",), lot=10):
    """lots of packs until the study is done"""
    done = f"F.technologies['{tech}'].researched"
    while h.g.lua(f"rcon.print(tostring({done}))") != "true":
        for i in items:
            if h.stock(i)[0] < lot: h.craft(i, lot, stop=done)
        h.g.run(10)
    print(h.g.clock(), "KNOWN", tech, flush=True)
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
    h.craft("stone-furnace", 1); g.until("S.find_entity('stone-furnace',{-10,20})", 300, 5); furnace(h, "iron-ore")
    h.craft("lab", 1); g.until("S.find_entity('lab',{2.5,27.5})", 300, 5)
    h.request(-1, 27, {"automation-science-pack": 5}); g.run(5)
    h.research("automation", "electric-mining-drill", "logistic-science-pack", "steel-processing")
    packs(h, "electric-mining-drill")
    h.craft("electric-mining-drill", 1)
    print(h.status()); print(g.clock(), h.stock()); g.save("s02")
