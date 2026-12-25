"""Step 84 (262h): a hundred iron ore for concrete out of the last rocks at the edge of the demolishers' ground; the spider stands inside the free ground, its robots reach over. 84_ore.py GAME [south]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); P7 = importlib.import_module("70_packs"); V, SP = L.V, L.SP
STOPS = [(-60, -30), (-86, -40), (-108, -23), (-116, 13), (-116, 27), (-116, 40), (-90, 40), (-40, 30)]
SOUTH = [(-30, 60), (-49, 100), (-49, 150), (-86, 131), (-114, 117), (-60, 100)]
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; s = S9.has(g, 'stone')['stone']; P7.ask(g, stone=s)
    for x, y in SOUTH if 'south' in sys.argv else STOPS: L.walk(g, x, y); n = L.rocks(g, x, y, 21); print(g.clock(), (x, y), n, S9.has(g, "iron-ore", "tungsten-ore", "copper-ore"), g.lua(f"rcon.print({SP} and {SP}.get_health_ratio() or 'DEAD')"), flush=True)
    L.walk(g, *S9.HOME); P7.ask(g, trash="yes")
