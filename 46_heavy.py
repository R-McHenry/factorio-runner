"""Second game, step 46 (100h): heavy oil for more lubricant. A spell of advanced oil; its light oil goes into thirty more pipes and rocket fuel, its gas into plastic. Then the lubricant batch (step 45) and basic oil again. 46_heavy.py GAME [heavy wanted]"""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s45 = importlib.import_module("45_lube"); from brain import *
def held(g, f): return int(g.lua(f"local t=0 for _,e in pairs(S.find_entities_filtered{{name='pipe',area={{{{-10,-24}},{{30,12}}}}}}) do t=t+(e.get_fluid_contents()['{f}'] or 0) end rcon.print(math.floor(t))"))
def refine(g, r): g.lua(f"S.find_entities_filtered{{name='oil-refinery'}}[1].set_recipe('{r}-oil-processing')")
if __name__ == "__main__":
    g = Game(sys.argv[1]); learn(g); want = int(sys.argv[2]) if len(sys.argv) > 2 else 1200; b = BP()
    for x in range(14, 20):
        for y in range(-3, 2): E(b, "pipe", x, y)
    targets(g, 5, pipe=40); print(g.paste(b)); g.until("S.count_entities_filtered{name='entity-ghost',ghost_name='pipe'}==0", 1800, 10, "field"); targets(g, 5, pipe=20)
    targets(g, 0, plastic_bar=1000); targets(g, 10, rocket_fuel=450); targets(g, 0, solid_fuel=4000); refine(g, "advanced"); t = 0
    while held(g, "heavy-oil") < want and t < 7200: g.run(60); t += 60
    print("heavy", held(g, "heavy-oil"), "light", held(g, "light-oil"), g.clock(), flush=True); refine(g, "basic"); targets(g, 0, plastic_bar=0, sulfur=0, electric_engine_unit=1000); purge(g); t = 0
    while held(g, "heavy-oil") > 60 and t < 3600: g.run(60); t += 60
    print("lubricant", s45.lube(g), g.clock(), flush=True); targets(g, 0, plastic_bar=600, sulfur=50, electric_engine_unit=0); g.run(45); purge(g); g.run(10); purge(g)
