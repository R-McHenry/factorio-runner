"""Start map without biters: the standard map (same seed, same ground) with enemy-base size 0."""
import json, sys
sys.path.insert(0, '.')
from fk.planner import game as G
gen = json.load(open(G.KIT_MAP_GEN))
gen["autoplace_controls"]["enemy-base"] = {"frequency": 0, "size": 0, "richness": 0}
g = G.start(sys.argv[1], kickoff=True, map_gen=gen)
print(g.kickoff_report)
