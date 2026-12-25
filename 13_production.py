"""Step 13: a pack nearly gone goes before all else on assembler 2 (red stood at 0 while blue lay ready); production packs, then the beacon."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s12 = importlib.import_module("12_relief"); s11 = s12.s11; s9 = s11.s9; s7 = s11.s7; from brain import *
low = lambda n, k=6: (n, 1, None, [cond(n, "<", k, R)])
s9.AM2 = AM2 = [low(f"{k}-science-pack") for k in ("automation", "logistic", "chemical", "production")]+s11.AM2
BASIC = ["electronic-circuit", "copper-cable", "iron-gear-wheel"]      # till assembler 3 stands: assembler 1 alone makes them at half speed and all else waits
AM2[AM2.index("engine-unit"):AM2.index("engine-unit")] = BASIC
s9.T2.update({"electronic-circuit": 100, "copper-cable": 200, "iron-gear-wheel": 80})
def beacon():
    b = BP(); i = E(b, "beacon", -6, 12, w=3, h=3); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = s9.whole(); o = Hand(g); print(o.stock("decider-combinator"))
    relay(g, b, r5={"decider-combinator": 12, "iron-stick": 60, "engine-unit": 12}, r10={"rail": 240, "electric-furnace": 6, "productivity-module": 6, "production-science-pack": 8}, r20={"stone-brick": 60}, r25={"stone-brick": 60, "steel-plate": 80})
    built(g, 7200, "assembler 2, packs first"); targets(g, 5, decider_combinator=2); print(foul(g) or "clean"); g.save("s13")
