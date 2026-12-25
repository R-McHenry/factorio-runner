"""Step 69 (194h): bullet level 4 before the flight. The military packs' grenades and walls had no maker that a circuit could choose (the first 44 packs were made by hand orders): they take the places of the steel chest and the barrel in assembler 3's list."""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *; s51 = importlib.import_module("51_arms"); s19 = s51.s19
for old, new in (("steel-chest", "grenade"), ("barrel", "stone-wall")):
    if old in s19.AM3: s19.AM3[s19.AM3.index(old)] = new
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; learn(g); b = s19.s9.whole()
    print(relay(g, b, r15={"grenade": 30, "stone-wall": 60, "steel-chest": 0, "barrel": 0, "military-science-pack": 60, "piercing-rounds-magazine": 100, "automation-science-pack": 60, "logistic-science-pack": 60, "low-density-structure": 50}))
    g.run(60); print(g.lua("for _,e in pairs(S.find_entities_filtered{type='entity-ghost'}) do rcon.print(e.ghost_name..e.position.x..','..e.position.y) end"))
