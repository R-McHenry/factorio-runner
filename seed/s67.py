"""A row of laser turrets north of the yellow block, where a raid came in at 82 h."""
from cluster import *; from g import *
g=main(); P,C=stands(g); L=Layout(); n=0
free=lambda q: all(c not in C and c not in L.occ for c in q)
for x in range(146,228,7):
    for y0 in (-292,-296,-300,-288):
        q=[(x+i,y0+j) for i in range(5) for j in range(2)]
        if free(q):
            L.at('laser-turret',x,y0,2,2); L.at('medium-electric-pole',x+2,y0); L.at('laser-turret',x+3,y0,2,2); n+=2; break
print(n,L.clash[:2],L.paste(g)); print(autowire(g))
