"""Second game, step 51 (117h): space packs land. Assembler 3's list: what is done with (silo, pad, rails, purple goods) goes, what the ship and the military studies need comes."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
import importlib; s19 = importlib.import_module("19_third"); low = s19.low; from brain import *
s19.AM3[:] = [low(f"{k}-science-pack") for k in ("automation", "logistic", "chemical")]+["space-platform-starter-pack", "assembling-machine-2", "lab", "steel-chest", "barrel", "storage-chest", "speed-module", "crusher", "asteroid-collector", "thruster", "gun-turret", "solar-panel", "space-platform-foundation", "piercing-rounds-magazine", "firearm-magazine", "grenade", "stone-wall", "military-science-pack",
    "advanced-circuit", "electronic-circuit", "copper-cable", "iron-gear-wheel", "engine-unit", "pipe", "iron-stick", "transport-belt", "low-density-structure", "inserter", "decider-combinator", "chemical-science-pack", "logistic-science-pack", "automation-science-pack"]
s19.T3.clear(); s19.T3.update({"advanced-circuit": 120, "electronic-circuit": 300, "copper-cable": 200, "iron-gear-wheel": 60, "engine-unit": 40, "pipe": 20, "iron-stick": 60, "transport-belt": 30, "inserter": 15, "chemical-science-pack": 80, "logistic-science-pack": 60, "automation-science-pack": 60, "low-density-structure": 100})
A2 = s19.s9.AM2      # 132h: what the Vulcanus landing needs of assembler 2 takes the places of the silo and the beacon
for old, new in (("rocket-silo", ("refined-concrete", 1, 1, phase(3, 7))), ("beacon", ("lubricant-barrel", 1, 1, phase(2, 6)))):
    if old in A2: A2[A2.index(old)] = new
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); b = s19.s9.whole(); n = sum(e["name"] == "decider-combinator" for e in b.ents)-int(g.lua("rcon.print(S.count_entities_filtered{name='decider-combinator'})")); print("deciders short", n)
    if n > 0: targets(g, 5, decider_combinator=n+2); bring(g, {"decider-combinator": n}, 7200)
    relay(g, b, r15={**s19.T3, "crusher": 0, "asteroid-collector": 0}); built(g, 900, "list"); targets(g, 5, decider_combinator=2, automation_science_pack=30, logistic_science_pack=40); targets(g, 10, automation_science_pack=10, logistic_science_pack=20, chemical_science_pack=60, processing_unit=100, rocket_fuel=60)
    Hand(g).request(-1, 27, {f"{k}-science-pack": 12 for k in ("automation", "logistic", "chemical", "space", "military")})
    Hand(g).research("gun-turret", "space-platform-thruster", "planet-discovery-vulcanus", "military-science-pack", "physical-projectile-damage-3", "weapon-shooting-speed-3"); print(g.tell()); g.save("s51")
