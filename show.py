"""show.py LAYOUT [X0 Y0 X1 Y1]: out/LAYOUT.fkp as text"""
import sys; sys.path.insert(0,'challenge')
from b import CAT, OUT
import os
rows=[r.split() for r in open(os.path.join(OUT,sys.argv[1]+'.fkp')) if r.startswith('e ')]
g={}; A={'transport-belt':{'N':'^','E':'>','S':'v','W':'<'},'pipe':{'N':'+'},'pipe-to-ground':{k:'u' for k in 'NESW'},'inserter':{k:'i' for k in 'NESW'},'fast-inserter':{k:'f' for k in 'NESW'},'long-handed-inserter':{k:'l' for k in 'NESW'},'underground-belt':{k:'U' for k in 'NESW'},'medium-electric-pole':{'N':'P'},'splitter':{k:'S' for k in 'NESW'}}
for f in rows:
    x,y=map(int,f[3].split(',')); d=f[4] if len(f)>4 and f[4] in list('NESW') else 'N'
    w,h=CAT.size(f[2]); w,h=(h,w) if d in 'EW' else (w,h)
    ch=A.get(f[2],{}).get(d) or (f[2][0].upper() if w>1 else 'c')
    for i in range(w):
        for j in range(h): g[(x-w//2+i,y-h//2+j)]=ch
    if w>1:
        r=[a for a in f if a.startswith('recipe=')]
        if r:
            for k,c in enumerate(r[0][7:7+w]): g[(x-w//2+k,y)]=c
b=list(map(int,sys.argv[2:6])) or [min(c[0] for c in g),min(c[1] for c in g),max(c[0] for c in g),max(c[1] for c in g)]
print('x',b[0],'..',b[2])
for y in range(b[1],b[3]+1): print('%4d '%y+''.join(g.get((x,y),'.') for x in range(b[0],b[2]+1)))
