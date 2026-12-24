"""Make the run's map: python challenge/start.py FOLDER [SEED]. Death-world map-gen + map settings, toolkit's kit."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from fk.api import start_planner
gen = json.load(open(os.path.join(HERE, "map-gen.json")))
if len(sys.argv) > 2: gen["seed"] = int(sys.argv[2])
g = start_planner(sys.argv[1], kickoff=True, map_gen=gen, kit=os.path.join(HERE, "kickoff-deathworld.lua"))
print(g.kickoff_report)
