"""Step 71 (201h): one cargo bay beside the ship's hub, twenty slots more, so the packs for a whole Vulcanus study fly with the landing's goods: a rocket carries only fifty piercing rounds, so ammunition for a way back is dear and the ship flies one way.
The two western solar panels make room. Assembler 3 makes the bay in the crusher's place on its list. Then 1,000 of each pack are asked for. 71_bay.py GAME list|build|packs"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
s69 = importlib.import_module("69_bullets"); s19 = s69.s19; from ship import *; s54 = importlib.import_module("54_ship")
if "crusher" in s19.AM3: s19.AM3[s19.AM3.index("crusher")] = "cargo-bay"
ROUNDS = {"piercing-rounds-magazine": (440, 50)}
def bay():
    b = BP(); E(b, "cargo-bay", -8, -4, w=4, h=4); E(b, "solar-panel", -8, 0, w=3, h=3); E(b, "solar-panel", -11, -1, w=3, h=3); E(b, "medium-electric-pole", -9, 2); return b
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; learn(g); sf = s54.surf(g); sh = f"game.surfaces['{sf}']"
    if "list" in sys.argv:
        print(relay(g, s19.s9.whole(), r15={"crusher": 0, "cargo-bay": 1, "automation-science-pack": 520, "logistic-science-pack": 520, "chemical-science-pack": 520, "low-density-structure": 100, "advanced-circuit": 100, "electronic-circuit": 200}))
        ask(g, sf, {**ROUNDS, "cargo-bay": (1, 1), "space-platform-foundation": (14, 14), "medium-electric-pole": (36, 1)})
    if "build" in sys.argv:
        g.lua(f"for _,p in pairs{{{{-6.5,-2.5}},{{-6.5,.5}}}} do local e={sh}.find_entity('solar-panel',p) if e then e.order_deconstruction(F) end end")
        print("panels up", g.until(f"{sh}.count_entities_filtered{{name='solar-panel'}}<=4", 200, 5, "panels")); lay(g, sf, (-8, 2, -6, 2), (-11, -1, -9, 2)); print(noghosts(g, sf)); print(paste_on(g, sf, bay())); print("bay", noghosts(g, sf), s54.hub(g))
        g.lua(f"local a,b={sh}.find_entity('medium-electric-pole',{{-8.5,2.5}}),{sh}.find_entity('medium-electric-pole',{{-4.5,2.5}}) if a and b then a.get_wire_connector(5,true).connect_to(b.get_wire_connector(5,true)) end")
    if "packs" in sys.argv: ask(g, sf, {**ROUNDS, **{f"{k}-science-pack": (1000, 500) for k in ("automation", "logistic", "chemical", "space")}})
