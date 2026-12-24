import sys; sys.path.insert(0,'/home/runner/factorio-toolkit/challenge')
from lib import *
import os
ns=sys.argv[2:]; x0,y0,x1,y1=map(int,sys.argv[1].split(','))
G={}
def D(e):
    return str(e.piece.dir)[-1]

S={"transport-belt":{"N":"^","E":">","S":"v","W":"<"}}
for i,n in enumerate(ns):
    l=read_layout(os.path.join(OUT,n+".fkp"))
    for e in l.entities.values():
        for c in l.cells(CAT,e): 
            g='#'
            if 'belt' in e.name and 'under' not in e.name: g={"N":"^","E":">","S":"v","W":"<"}.get(D(e),"?")
            elif 'under' in e.name: g='u'
            elif 'pole' in e.name: g='p'
            elif 'splitter' in e.name: g='Y'
            elif 'inserter' in e.name: g='i'
            elif 'chest' in e.name: g='C'
            else: g=e.name[0].upper()
            G[tuple(c)]= '!' if tuple(c) in G else g
for y in range(y0,y1+1): print("%4d "%y+"".join(G.get((x,y),'.') for x in range(x0,x1+1)))
