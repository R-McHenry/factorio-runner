"""Yellow packs by robots: twelve cells on frames, light structures and blue circuits from stock, in block (2,1) and, where that is full, the south half of block (0,-1). s65.py [go]"""
import sys
from s54 import *
CELL.update({'utility-science-pack':({'flying-robot-frame':4,'low-density-structure':12,'processing-unit':8},12,4)})
g=main(); P,C=stands(g); J=['utility-science-pack']*12
L,n=cells(C,J,(338,36,424,88)); J=J[n:]; print(n,'here')
if J:
    M,m=cells(C|set(L.occ) if isinstance(C,set) else {**C,**L.occ},J,(218,-142,232,-106)); L.merge(M); print(m,'there')
print(L.clash[:3],L.bill())
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
