"""Step 75: the spidertron goes up to the ship: trunk emptied, robots left in it are asked for again on landing; the hub holds ten for it. 75_board.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from ship import *; s54 = importlib.import_module("54_ship")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; sf = s54.surf(g)
    targets(g, 5, automation_science_pack=0, logistic_science_pack=0); targets(g, 10, automation_science_pack=0); targets(g, 15, automation_science_pack=0, logistic_science_pack=0, chemical_science_pack=0, low_density_structure=45)
    ask(g, sf, {"piercing-rounds-magazine": (440, 50)})      # nothing else may take the rocket
    q = "local s=S.find_entities_filtered{name='rocket-silo'}[1] rcon.print(s.rocket_parts..' '..s.rocket_silo_status)"
    spid(g, "trash", "unrequested=yes"); spid(g, "go", "19,-5"); spid(g, "requests", "clear"); I = "S.find_entities_filtered{name='spidertron'}[1].get_inventory(defines.inventory."
    print("empty", g.until(f"{I}spider_trunk).is_empty() and {I}spider_trash).is_empty()", 200, 3, "empty"), g.lua(q))
    r = spid(g, "board", "x=25.5", "y=-12.5"); print(r); assert "\"ok\":true" in str(r).replace(" ", ""), "not boarded: no launch (an empty rocket went up at 224h)"; print(spid(g, "launch", "x=25.5", "y=-12.5", "platform=Ship")); g.run(60); print(g.clock(), s54.hub(g))
