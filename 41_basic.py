"""Second game, step 41 (80h): plastic 260 an hour with 6,000 gas in store: each burn-off turn left a rest of heavy or light oil in the plant's shared pipe, and the plastic turn after it stood dry.
14,000 solid fuel, 2,700 heavy and 3,000 light oil are enough for a long time: the refinery goes to basic oil (gas alone), burn-off starts again only under 2,000 solid fuel. `advanced` as argument turns it back when light or heavy run low."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); adv = len(sys.argv) > 2 and sys.argv[2] == "advanced"; learn(g)
    targets(g, 0, solid_fuel=40000 if adv else 2000)
    print(g.lua(f"local e=S.find_entities_filtered{{name='oil-refinery'}}[1] e.set_recipe('{'advanced' if adv else 'basic'}-oil-processing') rcon.print(e.get_recipe().name)")); g.run(45); purge(g); g.run(5); purge(g)
