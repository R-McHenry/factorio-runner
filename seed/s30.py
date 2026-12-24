"""Line -12's plates: two hands take from the circuit row's feed for the store, while it holds under 2,500."""
from cluster import *; from g import *
g=main(); L=Layout()
for y in (-14,-16): L.at('fast-inserter',-3,y,d=E,control_behavior=limit('iron-plate',2500)); L.at('passive-provider-chest',-4,y)
print(evict(g,L)); lay(g,L); run(g,2); print(bridge(g),light(g),ghosts(g))
