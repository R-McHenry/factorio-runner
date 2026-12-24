"""rails and stops of the yard that do not stand (rows drawn by now: y < LIMIT), and what stands on them"""
from city import *; from g import *; import sys
g=main(); lim=float(sys.argv[1]) if len(sys.argv)>1 else 280
Y, B = make([(i,j) for i in range(BOX[0]+1) for j in range(BOX[1]+1)], box_segs(0, 0, *BOX)); L = Y.out()
S = set(g.lua("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type={'straight-rail','curved-rail-a','curved-rail-b','half-diagonal-rail','train-stop','entity-ghost'}}) do o[#o+1]=(e.name=='entity-ghost' and e.ghost_name..'!' or e.name)..' '..e.position.x..' '..e.position.y end rcon.print(table.concat(o,'\\n'))").split('\n'))
have={}
for l in S:
    if l: n,x,y=l.split(); have.setdefault(n,set()).add((float(x),float(y)))
for e in L.ents:
    n=e['name']; x,y=e['position']['x'],e['position']['y']
    if 'signal' in n or 'pole' in n or y>lim: continue
    if any((x+a,y+b) in have.get(n,()) for a in (-1,-.5,0,.5,1) for b in (-1,-.5,0,.5,1)): continue
    gh=any((x+a,y+b) in have.get(n+'!',()) for a in (-1,-.5,0,.5,1) for b in (-1,-.5,0,.5,1))
    print(n,x,y,'ghost' if gh else 'NO GHOST',g.lua(f"for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{area={{{{{x-2},{y-2}}},{{{x+2},{y+2}}}}}}}) do if not e.type:find('tree') and not e.type:find('rail') and e.type~='simple-entity' and not e.type:find('robot') then rcon.print(e.name..' '..e.position.x..','..e.position.y) end end").replace('\n','; '))
