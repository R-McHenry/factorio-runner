"""The plates that wait before the steel line go to the store: hands off its feed belt into provider chests."""
from cluster import *; from g import *
g=main(); L=Layout()
for x in (23,25,27,29,31): L.at('fast-inserter',x,-8,d=S); L.at('passive-provider-chest',x,-9)
print(evict(g,L)); lay(g,L); run(g,2); print(bridge(g),light(g),ghosts(g)); run(g,4)
