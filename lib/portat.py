"""A roboport as near as may be to each X,Y given, off everything drawn and standing; `settle` brings it a pole."""
from cluster import *; from g import *; import sys, math
g=main(); P,C=stands(g); L=Layout()
for a in sys.argv[1:]:
    X,Y=map(int,a.split(','))
    ok=[(x,y) for x in range(X-9,X+10) for y in range(Y-9,Y+10) if all((x+i,y+j) not in C and (x+i,y+j) not in L.occ for i in range(4) for j in range(4))]
    if not ok: print('no room',a); continue
    q=min(ok,key=lambda o:math.dist(o,(X,Y))); L.at('roboport',*q,4,4); print('port',q)
print(L.paste(g))
