from s19_power import *
r=Run(log=False); r.load("s19c"); S=coal_drop(); print("clash",clashes(S)[:6]); print(S.bill()); print({k:r.stock(k) for k in S.bill()})
have={tuple(q[1:3]):q for q in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{30,26},{140,62}}}) do o[#o+1]={e.name,e.position.x,e.position.y,e.direction} end return o")}
own={}
for q in have.values():
    try:
        for c in tiles(*q): own[c]=q
    except Exception as e: pass
bad={}
for k in S.e:
    for c in tiles(*k):
        q=own.get(c)
        if q and q[:4]!=list(k)[:4]: bad[tuple(q)]=k
from itertools import groupby
print(len(bad)); print([ (a,b) for a,b in bad.items() if a[0]!="transport-belt" or b[0]!="transport-belt"])
