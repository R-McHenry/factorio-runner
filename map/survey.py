"""Survey island maps: for each seed and water scale, count land and ore near the start.
Usage: python map/survey.py SEED[,SEED..] SCALE[,SCALE..]   (a free bench, nothing of the run)"""
import json, os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
from fk.planner import game as G
def gen(seed, scale):
    m = json.load(open(G.KIT_MAP_GEN))
    m["seed"] = seed
    m["autoplace_controls"]["water"] = {"frequency": scale, "size": 1}
    m["property_expression_names"].update({"elevation": "elevation_island", "moisture": "moisture_basic",
        "aux": "aux_basic", "cliffiness": "cliffiness_basic", "cliff_elevation": "cliff_elevation_from_elevation"})
    return m
LUA = """
local s = game.surfaces['nauvis']
local R = 192
for cx = -6, 5 do for cy = -6, 5 do s.request_to_generate_chunks({cx*32+16, cy*32+16}, 0) end end
s.force_generate_chunk_requests()
local a = {{-R,-R},{R,R}}
local out = {land = 4*R*R - s.count_tiles_filtered{area=a, name={'water','deepwater'}}, ore = {}}
for _, e in pairs(s.find_entities_filtered{area=a, type='resource'}) do
  local o = out.ore[e.name] or {n=0, amount=0, x0=1e9, y0=1e9, x1=-1e9, y1=-1e9}
  o.n = o.n+1; o.amount = o.amount+e.amount
  o.x0=math.min(o.x0,e.position.x); o.y0=math.min(o.y0,e.position.y); o.x1=math.max(o.x1,e.position.x); o.y1=math.max(o.y1,e.position.y)
  out.ore[e.name] = o
end
out.nests = s.count_entities_filtered{area=a, type='unit-spawner'}
rcon.print(helpers.table_to_json(out))
"""
if __name__ == "__main__":
    seeds = [int(v) for v in sys.argv[1].split(",")]; scales = [float(v) for v in sys.argv[2].split(",")]
    folder = os.path.join(ROOT, ".game", os.environ.get("SURVEY", "survey"))
    g = G.start(folder, kickoff=True)
    try:
        for sc in scales:
            for sd in seeds:
                G.remake(g, gen(sd, sc))
                r = json.loads(g.lua(LUA).strip())
                ores = "  ".join(f"{k}:{v['n']}t/{v['amount']/1000:.0f}k@{v['x0']:.0f},{v['y0']:.0f},{v['x1']:.0f},{v['y1']:.0f}" for k, v in sorted(r["ore"].items())) if r["ore"] else "none"
                print(f"scale {sc} seed {sd} land {r['land']} nests {r['nests']}  {ores}", flush=True)
    finally:
        g.stop()
