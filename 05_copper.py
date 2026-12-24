"""Step 5 (3h02): the kit's copper ore is gone, a real stall. Limit raised: electric drills 1 -> 2, the second on copper."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
def copper():
    b = BP(); E(b, "electric-mining-drill", -48, 29, 4, w=3, h=3); belt(b, [(-45, 30), (-18, 30)])
    E(b, "inserter", -17, 30, 12, **capped("copper-ore", 1000)); E(b, "passive-provider-chest", -16, 30)
    c = [(-12, 35), (-19, 31), (-28, 31), (-37, 31), (-44, 31)]; poles(b, c, links=list(zip(c, c[1:]))); return b
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
    h.craft("electric-mining-drill", 1); h.craft("transport-belt", 24); h.craft("inserter", 3); g.paste(copper())
    print(g.until("S.count_entities_filtered{name='electric-mining-drill'}>=2 and S.count_entities_filtered{name='entity-ghost'}==0", 600, 10, "copper line"), g.clock())
    print(h.status()); g.save("s05"); print(g.clock(), h.stock())
