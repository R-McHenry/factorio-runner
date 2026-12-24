"""Line 0's field fully dug; line -12's plates go to steel now that circuits are in store."""
from hall import *; from g import *
g=main()
print(decon(g,-62,-4,-49,0,['burner-mining-drill'])); print(decon(g,-2,-13,-2,-12)); run(g,.5)
L=Layout(); drills(L,-2,-39,-77); L.belt(-77,-2,E,17); print(evict(g,L)); lay(g,L)
M=Layout(); M.at('underground-belt',-2,-12,d=E,type='input'); M.at('underground-belt',0,-12,d=E,type='output'); M.path([(1,-12),(1,-8)],last=S); print(evict(g,M)); lay(g,M,pole=False)
for i in range(3): run(g,3); print(bridge(g),light(g),ghosts(g))
print(stock(g)); print(flows(g,'steel-plate','coal','iron-ore','iron-plate'))
