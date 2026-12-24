"""Step 2: furnace, lab, red packs, the first electric drill on iron. Hand-set recipes: no combinators yet."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
    h.craft("stone-furnace", 1); g.until("S.find_entity('stone-furnace',{-10,20})", 300, 5); h.smelt({"iron-plate": 1000})
    h.craft("lab", 1); g.until("S.find_entity('lab',{2.5,27.5})", 300, 5)
    h.request(-1, 27, {"automation-science-pack": 5}); g.run(5)
    h.research("automation", "electric-mining-drill", "logistic-science-pack", "steel-processing")
    packs(h, "electric-mining-drill")
    h.craft("electric-mining-drill", 1)
    print(h.status()); print(g.clock(), h.stock()); g.save("s02")
