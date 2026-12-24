"""Makes the run's map and kit: python challenge/start.py FOLDER [SEED].  See NOTES.md, "The start"."""
import sys, json, copy
sys.path.insert(0, '.')
from fk.planner import game as pg
GEN = json.load(open('fk/library/kit/map-gen.json'))
GEN.update(starting_area=3, cliff_settings={"name":"cliff","cliff_elevation_0":10,"cliff_elevation_interval":40,"richness":0})
AC = GEN['autoplace_controls']
for o in ('coal','stone','copper-ore','iron-ore','uranium-ore','crude-oil'):     # the game's own rail-world preset
    AC[o] = {"frequency": 1/3, "size": 3, "richness": 2}
AC['water'] = {"frequency": 0.5, "size": 0.5}
AC['trees'] = {"frequency": 1, "size": 0.5}
def go(folder, seed):
    g = pg.start(folder, kickoff=seed, map_gen=GEN)
    # the rail-world preset's own map settings: no expansion, slow evolution by time
    g.lua("game.map_settings.enemy_expansion.enabled=false game.map_settings.enemy_evolution.time_factor=0.000002")
    return g
if __name__ == '__main__':
    g = go(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    g.save('start2'); print(g.kickoff_report)
