"""Step 76: the packs from the ship's hub go down to Vulcanus and into the network, and the lab there studies: asteroid reprocessing first, then coal liquefaction. 76_study.py GAME"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
from vulcan import *; L = importlib.import_module("58_landing"); S9 = importlib.import_module("59_start"); V, SP = L.V, L.SP
def packs(g, plat="Ship"):
    L.walk(g, *L.SPOT); spid(g, "requests", "clear", "construction-robot=10:10", "trash=no"); h = {k: int(g.lua(f"for _,p in pairs(F.platforms) do if p.name=='{plat}' then rcon.print(p.hub.get_item_count('{k}-science-pack')) end end")) for k in ("automation", "logistic", "chemical", "space")}
    kinds = [f"{k}-science-pack={min(v, 500)}" for k, v in h.items() if v]
    for i in range(0, len(kinds), 3): print(spid(g, "drop", f"platform={plat}", f"x={L.SPOT[0]+4*i/3-2}", f"y={L.SPOT[1]+5}", "spiders=0", *kinds[i:i+3])); g.run(8)
    g.run(20); print(spid(g, "empty", "radius=14")); print("emptied", g.until(f"{V}.count_entities_filtered{{name='cargo-pod-container'}}==0", 300, 5, "pods")); S9.unload(g)
def study(g, *t): g.lua("while #F.research_queue>0 do F.cancel_current_research() end for _,n in pairs{"+",".join(f"'{x}'" for x in t)+"} do F.add_research(n) end")
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False; packs(g); study(g, "asteroid-reprocessing", "coal-liquefaction"); print(g.clock(), S9.net(g, *(f"{k}-science-pack" for k in ("automation", "logistic", "chemical", "space", "metallurgic"))))
