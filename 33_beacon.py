"""Second game: assembler 2 helps with circuits, cable and gears; more logistic robots; the one beacon between assembler 2 and the place of assembler 3."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s32 = importlib.import_module("32_furnace"); s14 = s32.s14; s11 = s32.s11; s9 = s32.s9; s17 = s32.s17; from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); b = s9.whole(); n = s9.s7.count(b)["decider-combinator"]-int(g.lua("rcon.print(S.count_entities_filtered{name='decider-combinator'})")); print("deciders", n)
    targets(g, 5, decider_combinator=n+1); bring(g, {"decider-combinator": n}, 7200); relay(g, b, r10={"electronic-circuit": 100, "copper-cable": 200, "iron-gear-wheel": 80, "speed-module": 2}); built(g, 1800, "assembler 2 helps"); targets(g, 5, decider_combinator=2)
    h.research("worker-robots-speed-2", "effect-transmission", "research-speed-3", "electric-engine", "robotics", "logistic-robotics", "production-science-pack")
    g.until("F.technologies['effect-transmission'].researched", 72000, 60, "beacon known"); targets(g, 10, beacon=1, speed_module=2)
    print("beacon", bring(g, {"beacon": 1}, 36000), g.clock(), flush=True); targets(g, 10, beacon=0); g.paste(s17.beacon()); built(g, 600, "beacon"); print(bring(g, {"speed-module": 2}, 36000)); targets(g, 10, speed_module=0)
    s11.modules(g, "beacon", -4.5, 13.5, {"speed-module": [0, 1]}, 1); g.run(60); g.save("s33")
