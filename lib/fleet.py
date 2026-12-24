"""Trains lost in raids are replaced: every line has its number; what is missing is set down at a free loading platform of its first item (robots bring it)."""
import sys; sys.path[:0]=['challenge/lib','challenge','.']
from step import *; from lock import lock; import json
FLEET={'coal':6,'coal2':4,'iron-ore':7,'copper-ore':7,'iron-plate':5,'copper-plate':4,'electronic-circuit':3,'advanced-circuit':1,'copper-plate+plastic-bar':4,'electronic-circuit+advanced-circuit':2,'copper-plate+electronic-circuit':1,
 'iron-plate+steel-plate':2,'steel-plate+iron-plate':2,'iron-plate+copper-plate':3,'iron-plate+sulfur':1,'advanced-circuit+sulfur':1,'steel-plate+plastic-bar':1,'processing-unit':1,'plastic-bar':1,'steel-plate':1,
 'automation-science-pack+logistic-science-pack':1,'chemical-science-pack':1,'production-science-pack':1,'utility-science-pack':1}
def fleet(g, most=6):
    T=json.loads(g.lua("""local s=game.surfaces.nauvis local C,S,D={},{},{} for _,t in pairs(game.train_manager.get_trains{surface='nauvis'}) do if #t.carriages==3 then C[t.group or '']=(C[t.group or '']or 0)+1 end end
for _,e in pairs(s.find_entities_filtered{name='train-stop'}) do if e.backer_name:sub(1,2)=='L ' and e.trains_count==0 and s.count_entities_filtered{type={'locomotive','cargo-wagon'},position=e.position,radius=24}==0 and s.count_entities_filtered{name='entity-ghost',ghost_type={'locomotive','cargo-wagon'},position=e.position,radius=24}==0 then S[#S+1]={e.backer_name:sub(3),e.position.x,e.position.y} elseif e.backer_name=='Depot' and e.trains_count==0 and s.count_entities_filtered{type={'locomotive','cargo-wagon'},position=e.position,radius=26}==0 then D[#D+1]={e.position.x,e.position.y} end end
local n=0 for _,e in pairs(s.find_entities_filtered{name='entity-ghost',ghost_type='locomotive'}) do n=n+1 end rcon.print(helpers.table_to_json{C=C,S=S,n=n,D=D})"""))
    where={}
    for c in PHASE:
        if c not in PLAN: continue
        b=PLAN[c][1](*c)
        for (side,name),(s_,k,items) in zip(stations(b),b.st):
            if k!='L': continue
            q=Seg(*b.sides[side][:3]); x,y=q.at(STOP,OFF*b.sides[side][3]+2); where[round(x),round(y)]=(c,side)
    free=[(n,where[min(where,key=lambda w:abs(w[0]-x)+abs(w[1]-y))]) for n,x,y in T['S']]; made=[]; C=T['C'] if isinstance(T['C'],dict) else {}
    depot=[]; DS=[tuple(map(round,d)) for d in T['D']] if T['D'] else []
    for i,j,side in OUTER:
        k,a,b,sd=block(i,j)[side]; x,y=Seg(k,a,b).at(STOP,OFF*sd+2)
        if any(abs(x-u)+abs(y-v)<4 for u,v in DS): depot.append((i,j,side))
    if T['n']>4: return f"{T['n']} locomotives on order already"
    for grp,n in FLEET.items():
        for _ in range(n-C.get(grp,0)):
            first=[grp] if ('L '+grp) in ONE else grp.split('+'); f=[q for q in free if q[0] in first]
            if not f and depot and len(made)<most:      # its own platform is never free: a free depot has no hands that would load it with something else
                i,j,side=depot.pop(); trains(g,((i,j),side,line(grp),grp,grp.split('+') if '+' in grp else None)); made.append(grp); continue
            if not f or len(made)>=most: break
            q=f[0]; free.remove(q); trains(g,(q[1][0],q[1][1],line(grp),grp,grp.split('+') if '+' in grp else None)); made.append(grp)
    print(lock(g)); return 'fleet: set down '+(', '.join(made) or 'none')+f" (of {sum(C.values())} running)"
if __name__=='__main__': print(fleet(main()))
