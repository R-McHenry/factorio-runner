"""Second game, step 43 (82h). **Raised:** boilers 1 -> 2, steam turbines 1 -> 2: the last fuel cell is burnt, 2.9 MW asked for, 2.05 MW left (one boiler, six panels). The second pair mirrors the first (coal since 96h: rockets want the solid fuel); a short belt brings it fuel out of the same chest."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s38 = importlib.import_module("38_boiler"); from brain import *
def second():
    b = BP(); f = dict(use_filters=True, filters=[dict(index=1, name="coal", quality="normal", comparator="=")])
    E(b, "boiler", -24, -12, 8, w=3, h=2); E(b, "pipe-to-ground", -23, -10, 0); E(b, "pipe-to-ground", -23, -6, 8); pipes(b, [(-24, -5), (-20, -5)]); E(b, "steam-turbine", -29, -6, 4, w=5, h=3)
    E(b, "inserter", -16, -11, 0, **f); belt(b, [(-16, -10), (-16, -9), (-19, -9)]); E(b, "underground-belt", -20, -9, 12, type="input"); E(b, "underground-belt", -22, -9, 12, type="output"); E(b, "inserter", -22, -10, 8)
    poles(b, [(-17, -10), (-24, -9)], links=[((-17, -10), (-24, -9))]); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); h = Hand(g)
    targets(g, 5, boiler=1, stone_furnace=1); print("boiler", bring(g, {"boiler": 1}, 20000), g.clock(), flush=True); targets(g, 5, boiler=0, stone_furnace=0)
    h.request(-16, -12, {"uranium-fuel-cell": 1, "coal": 100}); b = second(); print(g.paste(b), len(b.ents)); print(built(g, 1200, "pair")); g.run(200); print(g.lua(s38.look)); g.save("s43")
