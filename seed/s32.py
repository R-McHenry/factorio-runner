"""Storage for what the robots take up: 32 storage chests in the free part of block (0,1)."""
from cluster import *; from g import *
g=main(); L=Layout()
for i in range(16):
    for y in (40,42): L.at('storage-chest',137+58+i,1+y)
print(L.paste(g)); run(g,3); print(ghosts(g))
