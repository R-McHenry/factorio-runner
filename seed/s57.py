"""A roboport for the last column of the second purple works (its chests stood outside the robots' area)."""
from cluster import *; from g import *
g=main(); P,C=stands(g); L=Layout()
for x,y in ((x,y) for x in range(371,384) for y in range(66,82)):
    if not any((x+i,y+j) in C for i in range(4) for j in range(5)):
        L.at('roboport',x,y,4,4); L.at('medium-electric-pole',x,y+4); print(x,y); break
print(L.paste(g)); print(autowire(g))
