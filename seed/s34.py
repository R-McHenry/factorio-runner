"""Lubricant again: four tanks for the light oil nobody wants, and all the crude to the refinery that gives heavy oil."""
from cluster import *; from g import *
g=main(); L=Layout(); L.at('pipe',19,-33); L.at('pipe-to-ground',20,-33,d=W); L.at('pipe-to-ground',27,-33,d=E)
for k in range(4): L.at('storage-tank',28+3*k,-33+2*k,3,3)
P,C=stands(g); print('on',[c for c in L.occ if c in C]); print(evict(g,L)); print(L.paste(g)); print(decon(g,8,-19,8,-19,['oil-refinery'])); run(g,2)
