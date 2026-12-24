"""The rocket silo, by the seed's rocket-fuel corner. Robots bring it what it needs, asked for in its own slots (`lib/rocket.py`)."""
from cluster import *; from g import *; import sys
g=main(); P,C=stands(g); L=Layout(); X,Y=37,-49
L.at('rocket-silo',X,Y,9,9,recipe='rocket-part')
for p in ((X-1,Y+4),(X+4,Y+9),(X+4,Y-1)): 
    if p not in C: L.at('medium-electric-pole',*p)
print('on',[c for c in L.occ if c in C],L.clash,L.bill())
if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
