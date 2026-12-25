"""Step 19: assembler 3 in row 15, four speed modules and the beacon's reach: speed 3. It takes the same dry goods as the other two; bulk hands feed it."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s18 = importlib.import_module("18_storage"); s9 = s18.s9; s13 = importlib.import_module("13_production"); low = s13.low; from brain import *
Brain.TRUNK = True      # step 34 came first in the second game
AM3 = [low(f"{k}-science-pack") for k in ("automation", "logistic", "chemical", "production")]+["speed-module", "productivity-module", "rocket-silo", "cargo-landing-pad", "space-platform-starter-pack", "crusher", "asteroid-collector", "thruster", "space-platform-foundation", "advanced-circuit", "electronic-circuit", "copper-cable", "iron-gear-wheel", "engine-unit", "pipe", "iron-stick", "transport-belt",
       "electric-furnace", "low-density-structure", ("rail", 12, None), "inserter", "bulk-inserter", "decider-combinator", "production-science-pack", "chemical-science-pack", "logistic-science-pack", "automation-science-pack"]
T3 = {"advanced-circuit": 40, "electronic-circuit": 100, "copper-cable": 200, "iron-gear-wheel": 60, "engine-unit": 20, "pipe": 20, "iron-stick": 60, "transport-belt": 30, "electric-furnace": 0, "productivity-module": 0, "rail": 0, "inserter": 15,
      "production-science-pack": 0, "chemical-science-pack": 80, "logistic-science-pack": 60, "automation-science-pack": 60}
for k in s13.BASIC: s9.AM2.remove(k)
s9.AM2[4:4] = ["electric-mining-drill", "medium-electric-pole", "pipe-to-ground"]      # what else assembler 1 made, before it goes up to the platform
s9.s7.AM1[-2:-2] = ["stone-furnace", "boiler", "assembling-machine-1"]; s9.s7.T1.update({"assembling-machine-1": 0, "stone-furnace": 0, "boiler": 0})      # for step 37
old = s9.whole
def whole():
    b = old(); B = Brain(b); m = B.crafter(15, AM3, 3, T3, "assembling-machine-3", dwell_s=30, hand="fast-inserter")
    at = lambda x, y: next(e["entity_number"] for e in b.ents if e["position"] == dict(x=x+.5, y=y+.5))
    for k in (1, 5): b.wire(at(-15, 10), k, m["pole"], k); b.wire(at(-15, 20), k, m["pole"], k)
    b.ents.append(dict(s18.importlib.import_module("17_beacon").beacon().ents[0], entity_number=b.ents[-1]["entity_number"]+1)); return b
s9.whole = whole
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = whole(); c = s9.s7.count(b); print(c)
    if len(sys.argv) > 2:
        # the blocks first: assembler 1 must learn assembler 1, or nothing makes the two that assembler 3 is built of
        targets(g, 10, production_science_pack=0, rail=0, electric_furnace=0, productivity_module=0); Hand(g).research("flammables", "rocket-fuel", "low-density-structure", "rocket-silo")
        g.until("F.technologies['automation-3'].researched", 200000, 60, "assembler 3 known"); print("known", g.clock(), flush=True)
        have = int(g.lua("rcon.print(S.count_entities_filtered{name='decider-combinator'})")); need = c["decider-combinator"]-have+2
        targets(g, 5, decider_combinator=need, constant_combinator=3); targets(g, 10, speed_module=4, assembling_machine_2=0)
        print("parts", need, bring(g, {"decider-combinator": need-2}, 14400), g.clock(), flush=True)
        relay(g, b, r5=dict([("decider-combinator", 4), ("boiler", 1), ("assembling-machine-1", 2), ("assembling-machine-2", 2)]), r10={"speed-module": 4}); g.until("S.count_entities_filtered{name='entity-ghost'}==0", 1800, 10, "blocks"); print("blocks", g.clock(), flush=True)
        print(bring(g, {"assembling-machine-2": 2, "speed-module": 4}, 14400), g.clock(), flush=True)
        targets(g, 5, assembling_machine_1=0, assembling_machine_2=0, decider_combinator=2, constant_combinator=1); targets(g, 10, assembling_machine_3=1); print(bring(g, {"assembling-machine-3": 1}, 7200), g.clock(), flush=True)
        targets(g, 10, assembling_machine_3=0, speed_module=4); g.paste(b.part(lambda x, y, n: 12 < y < 18 and x < 0)); built(g, 3600, "assembler 3")      # the whole row at once: the block pasted alone leaves the machine without its wires
        print(bring(g, {"speed-module": 4}, 7200)); s18.s15.s14.s11.modules(g, "assembling-machine-3", -9.5, 15.5, {"speed-module": [0, 1, 2, 3]}, 4); targets(g, 10, speed_module=0); g.run(120)
        print(g.lua("local e=S.find_entity('assembling-machine-3',{-9.5,15.5}) rcon.print(e.speed_bonus..' '..e.status)")); print(Hand(g).status()[:300]); g.save("s19")
