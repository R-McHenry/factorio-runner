"""Step 61: the landing's cargo goes up to the ship, less what lies in its hub already. 61_cargo.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; from ship import ask; L = importlib.import_module("58_landing"); s54 = importlib.import_module("54_ship")
def wants(g):
    c = L.cargo(g); c["piercing-rounds-magazine"] = 300; c.pop("carbon"); return c
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); c = wants(g); print(sum(c.values()), c)
    print(spid(g, "drop", "platform=Ship", "x=26", "y=14", "spiders=0", "metallic-asteroid-chunk=6", "carbonic-asteroid-chunk=4")); print(spid(g, "drop", "platform=Ship", "x=30", "y=14", "spiders=0", "carbonic-asteroid-chunk=2", "oxide-asteroid-chunk=6"))
    g.lua(f"for _,e in pairs(game.surfaces['{s54.surf(g)}'].find_entities_filtered{{type='decider-combinator'}}) do local k=e.get_control_behavior() local q=k.parameters local ch for _,c in pairs(q.conditions) do if c.comparator=='<' and c.constant==6 then c.constant=3 ch=true end end if ch then k.parameters=q end end")      # chunks take a slot each: the hub has none to spare
    h = Hand(g).stock(); print("short at home:", {k: (v, h.get(k, 0)) for k, v in c.items() if h.get(k, 0) < v})
    ask(g, s54.surf(g), {k: (v, 1 if k != "piercing-rounds-magazine" else 50) for k, v in c.items()}); print(s54.hub(g))
