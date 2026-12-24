"""Makes this run's map and kit in a game folder: python challenge/start.py .game/main"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
from fk.api import start_planner
gen = json.load(open(os.path.join(HERE, "mapgen.json")))
g = start_planner(sys.argv[1], kickoff=gen["seed"], map_gen=gen, kit=os.path.join(HERE, "kit.lua"))
print(json.dumps(g.kickoff_report))
for cy in range(-18, 18, 4):                       # the ground the run plays on
    for cx in range(-18, 18, 8):
        g.lua(f"local s=game.surfaces.nauvis for x={cx},{cx+7} do for y={cy},{cy+3} do s.request_to_generate_chunks({{x*32+16,y*32+16}},0) end end s.force_generate_chunk_requests()")
g.lua("game.forces.player.chart(game.surfaces.nauvis,{{-576,-576},{575,575}})")
g.save("start")
print(g.lua("local s=game.surfaces.nauvis local r={} for _,e in pairs(s.find_entities_filtered{type='resource'}) do r[e.name]=(r[e.name] or 0)+1 end rcon.print(serpent.line(r)..' seed '..s.map_gen_settings.seed..' area '..s.map_gen_settings.starting_area)"))
