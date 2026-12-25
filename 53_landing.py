"""Step 53 (132h): the lists of assemblers 2 and 3 learn what the ship and the landing on Vulcanus need; orders for it."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
import importlib; s51 = importlib.import_module("51_arms"); s19 = s51.s19; from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = s19.s9.whole(); n = sum(e["name"] == "decider-combinator" for e in b.ents)-int(g.lua("rcon.print(S.count_entities_filtered{name='decider-combinator'})")); print("deciders short", n)
    if n > 0: targets(g, 5, decider_combinator=n+2); bring(g, {"decider-combinator": n}, 7200)
    relay(g, b, r15=dict([("space-platform-starter-pack", 1), ("assembling-machine-2", 1), ("lab", 1), ("steel-chest", 6), ("barrel", 2), ("storage-chest", 4), ("gun-turret", 4), ("piercing-rounds-magazine", 400), ("space-platform-foundation", 260)]), r10={"refined-concrete": 20, "lubricant-barrel": 1, "concrete": 60, "pump": 8}); print(built(g, 900, "list")); targets(g, 5, assembling_machine_1=1, decider_combinator=40, constant_combinator=12, arithmetic_combinator=6, medium_electric_pole=40, inserter=20, pipe=100, pipe_to_ground=20); print(g.tell()); g.save("s53")
