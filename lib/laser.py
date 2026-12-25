"""Lost gun turrets come back as laser turrets (same 2x2 footprint) as far as the stock goes, each with a medium pole beside it where none reaches.  laser.py [N]"""
import sys, json, math
from cluster import *; from g import *
g=main()
n=int(g.lua("local n=0 for _,w in pairs(game.forces.player.logistic_networks.nauvis) do n=n+w.get_item_count('laser-turret') end rcon.print(n)")) - int(g.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{name='entity-ghost',ghost_name='laser-turret'})"))
if len(sys.argv)>1: n=min(n,int(sys.argv[1]))
t=json.loads(g.lua("""local s=game.surfaces.nauvis local o={} for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret'}) do o[#o+1]={e.position.x,e.position.y} end
 local E={} for _,u in pairs(s.find_entities_filtered{type={'medium-electric-pole','electric-pole'},force='player'}) do if u.name=='medium-electric-pole' then E[#E+1]={u.position.x,u.position.y} end end
 rcon.print(helpers.table_to_json{t=o,p=E})"""))
P,C=stands(g); L=Layout(); poles=[tuple(p) for p in t['p']]; T=[tuple(q) for q in t['t']]
for x,y in T: 
    for i in (-1,0):
        for j in (-1,0): C.add((int(x+i),int(y+j))) if hasattr(C,'add') else C.__setitem__((int(x+i),int(y+j)),'g')
# the worst holes first: ghosts with most ghosts near them
T.sort(key=lambda q:-sum(math.dist(q,r)<14 for r in T)); T=T[:max(0,n)]; cells=[]
near=lambda x,y: any(abs(px-x)<=4 and abs(py-y)<=4 for px,py in poles)
for x,y in T:
    cells.append([x,y]); L.add('laser-turret',x,y,0,2,2)
    if not near(x,y):
        for r in sorted(((i,j) for i in range(-4,4) for j in range(-4,4)), key=lambda q:q[0]**2+q[1]**2):
            c=(math.floor(x)+r[0],math.floor(y)+r[1])
            if c not in C and c not in L.occ: L.at('medium-electric-pole',*c); poles.append((c[0]+.5,c[1]+.5)); break
if n-len(T)>10:      # more than the holes: beside the guns that stand empty, and where most was lost
    A=json.loads(g.lua("local s=game.surfaces.nauvis local o={} for _,e in pairs(s.find_entities_filtered{name='gun-turret'}) do if e.get_inventory(1).get_item_count()<4 then o[#o+1]={e.position.x,e.position.y} end end rcon.print(helpers.table_to_json(o))")) or []
    k=n-len(T)-5; done=[]
    for x,y in A:
        if k<=0 or sum(math.dist((x,y),q)<12 for q in done)>=3: continue
        for c in sorted(((int(x)+i,int(y)+j) for i in range(-7,8) for j in range(-7,8)), key=lambda c: math.dist(c,(x,y))):
            q=[(c[0]+i,c[1]+j) for i in (0,1) for j in (0,1)]
            if any(z in C or z in L.occ for z in q): continue
            L.at('laser-turret',*c,2,2); cells.append([c[0]+1,c[1]+1]); done.append((x,y)); k-=1
            if not near(c[0]+1,c[1]+1):
                for r in sorted(((i,j) for i in range(-4,5) for j in range(-4,5)), key=lambda q:q[0]**2+q[1]**2):
                    z=(c[0]+r[0],c[1]+r[1])
                    if z not in C and z not in L.occ: L.at('medium-electric-pole',*z); poles.append((z[0]+.5,z[1]+.5)); break
            break
if cells:
    g.lua("local s=game.surfaces.nauvis for _,c in pairs(helpers.json_to_table('%s')) do for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_name='gun-turret',position=c}) do e.destroy() end end"%json.dumps(cells))
    print(len(cells),'laser',L.bill(),L.paste(g)); print(autowire(g))
else: print('no laser turrets or no holes',n,len(t['t']))
