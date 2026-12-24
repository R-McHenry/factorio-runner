"""python lab/map.py x0 y0 x1 y1 [game]: what stands, one letter a tile; belts as arrows."""
import sys; sys.path.insert(0, "."); from run import *
x0,y0,x1,y1=map(int,sys.argv[1:5]); r=Run(*(sys.argv[5:6] or [".game/main"]),log=False)
d=r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1+1},{y1+1}}}}}}}) do if e.type~='resource' and e.force.name~='enemy' and e.type~='construction-robot' and e.type~='logistic-robot' then local b=e.bounding_box o[#o+1]={{e.type=='entity-ghost' and e.ghost_name:upper() or e.name,b.left_top.x,b.left_top.y,b.right_bottom.x,b.right_bottom.y,e.direction}} end end return o") or []
g={}
import math
for n,a,b,c,e,h in d:
    ch={0:"^",4:">",8:"v",12:"<"}.get(h,"?") if n=="transport-belt" else {"underground-belt":"u","pipe-to-ground":"p","pipe":"=","medium-electric-pole":"+","big-electric-pole":"B","inserter":"i","fast-inserter":"i","long-handed-inserter":"j"}.get(n,n[0].upper() if n==n.lower() else "g")
    if "rail" in n and "signal" not in n: ch="#"
    if "tree" in n: ch="t"
    if n.startswith("cliff"): ch="C"
    if n.startswith("huge-rock") or n.startswith("big-rock"): ch="r"
    for x in range(math.floor(a),math.ceil(c)):
        for y in range(math.floor(b),math.ceil(e)): g[x,y]=ch
print("     "+"".join(str(abs(x)//10%10) if x%10==0 else " " for x in range(x0,x1+1)))
for y in range(y0,y1+1): print(f"{y:4d} "+"".join(g.get((x,y),".") for x in range(x0,x1+1)))
