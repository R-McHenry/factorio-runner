"""Make the tiny island and set the kit up on it: python map/start.py FOLDER
The kit is the library's own, unchanged. Leaves the save states `bare` and `start` in FOLDER."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path[:0] = [ROOT, HERE]
from survey import gen
from fk.planner import game as G
m = gen(8, 10)
json.dump(m, open(os.path.join(HERE, "map-gen.json"), "w"), indent=1)
g = G.start(sys.argv[1], kickoff=True, map_gen=m)
print(json.dumps(g.kickoff_report)); g.stop()
