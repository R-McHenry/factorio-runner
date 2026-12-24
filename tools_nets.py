import sys,re
from collections import defaultdict
E={};adj=defaultdict(set)
for f in sys.argv[1:]:
    k={}
    for l in open(f):
        t=l.split()
        if t and t[0]=='e' and 'pole' in t[2]: k[t[1]]=t[3]; adj[t[3]]
    for l in open(f):
        t=l.split()
        if t and t[0]=='w' and t[2]=='copper': a,b=k[t[3]],k[t[4]]; adj[a].add(b); adj[b].add(a)
seen=set()
for s in adj:
    if s in seen: continue
    st=[s];c=[]
    while st:
        q=st.pop()
        if q in seen: continue
        seen.add(q);c.append(q);st+=adj[q]
    print(len(c),c[:8])
