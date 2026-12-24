"""Finds what has no power and a free tile for a pole that reaches it and the net. Usage: dark.py N writes data/darkN.json and orders the poles."""
import base; from base import *; from bench import *
def places(g):
    out=[]
    dark=[l.split() for l in g.lua("for _,e in pairs(s.find_entities_filtered{force=f}) do if e.status==defines.entity_status.no_power or e.status==defines.entity_status.not_plugged_in_electric_network then local b=e.selection_box rcon.print(e.name..' '..e.position.x..' '..e.position.y..' '..e.prototype.tile_width/2) end end").split('\n') if l.strip()]
    P=[l.split() for l in g.lua("local k={} for _,e in pairs(s.find_entities_filtered{type='electric-pole',force=f}) do k[e.electric_network_id]=(k[e.electric_network_id] or 0)+1 end local m,b=0 for i,n in pairs(k) do if n>m then m=n b=i end end for _,e in pairs(s.find_entities_filtered{type='electric-pole',force=f}) do if e.electric_network_id==b then rcon.print(e.name..' '..e.position.x..' '..e.position.y) end end").split('\n')]
    P=[(float(x),float(y),min(7.5,SUPPLY[n][1])) for n,x,y in P]; D=[(n,float(x),float(y),float(h)) for n,x,y,h in dark]
    while D:
        c={}
        for k,(n,x,y,h) in enumerate(D):
            r=int(2.5+h)+1
            for i in range(int(x)-r,int(x)+r+1):
                for j in range(int(y)-r,int(y)+r+1):
                    if abs(i+.5-x)<2.5+h-.01 and abs(j+.5-y)<2.5+h-.01 and w.free((i,j)) and (i,j) not in w.pointed and (i,j) not in w.fluid: c.setdefault((i,j),set()).add(k)
        near=[(len(s),q) for q,s in c.items() if any((q[0]+.5-x)**2+(q[1]+.5-y)**2<=r*r for x,y,r in P)]
        if not near:
            # a step towards the nearest dark thing
            best=None
            for q in c:
                x,y,r=min(P,key=lambda p:(q[0]+.5-p[0])**2+(q[1]+.5-p[1])**2); d=((q[0]+.5-x)**2+(q[1]+.5-y)**2)**.5
                if best is None or d<best[0]: best=(d,q,(x,y))
            if best is None: print('no place for',D); break
            d,q,(x,y)=best; z=min(((i,j) for i in range(int(x)-7,int(x)+8) for j in range(int(y)-7,int(y)+8) if w.free((i,j)) and (i,j) not in w.pointed and (i,j) not in w.fluid and (i+.5-x)**2+(j+.5-y)**2<=56),key=lambda c:(c[0]-q[0])**2+(c[1]-q[1])**2)
            if (z[0]-q[0])**2+(z[1]-q[1])**2>=d*d-.1: print('stuck at',x,y,'for',q); break
            out.append(z); w.put(SP,*z); P.append((z[0]+.5,z[1]+.5,7.5)); continue
        n,q=max(near); out.append(q); w.put(SP,*q); P.append((q[0]+.5,q[1]+.5,7.5)); D=[e for k,e in enumerate(D) if k not in c[q]]
    return out
if __name__=='__main__':
    g=Game(ROOT+'/.game/main'); n=sys.argv[1]; drawn(); [f() for q in [S2,S3]+PRE for f in q]; w.begin('x')
    old=json.load(open(HERE+f'/data/dark{n}.json')) if os.path.exists(HERE+f'/data/dark{n}.json') else []
    p=places(g); print(p); json.dump(old+[list(c) for c in p],open(HERE+f'/data/dark{n}.json','w')); g.build(w.stages['x']); print(g.stock().get(SP))
