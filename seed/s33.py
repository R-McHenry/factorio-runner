"""The water main goes on to the oil block along y=-17."""
from cluster import *; from g import *
g=main(); L=Layout()
for a,b in [(125,134),(135,145)]+[(146+11*k,156+11*k) for k in range(7)]+[(223,230),(231,241),(242,247)]: L.at('pipe-to-ground',a,-17,d=W); L.at('pipe-to-ground',b,-17,d=E)
P,C=stands(g); print('on', [(c) for c in L.occ if c in C]); print(evict(g,L)); print(L.paste(g))
