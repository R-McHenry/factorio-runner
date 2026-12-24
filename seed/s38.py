"""The workshops move to the city, beside the rail-fed stores (block (0,1)): eight groups of four round a requester chest.
Requester chests cannot be made yet (logistic-system wants space science), so the seed's own are taken up and set down here."""
from cluster import *; from g import *
C=[(166,54),(178,54),(190,54),(202,54),(166,68),(178,68),(190,68),(202,68)]
if __name__=='__main__':
    g=main()
    for x,y in [(-12,28),(-2,28),(-12,50),(-2,50),(8,28),(18,50)]: print(decon(g,x,y,x,y,['requester-chest']))
    L=Layout()
    for k,(x,y) in enumerate(C): cluster(L,x,y,['iron-gear-wheel']*4,{'iron-plate':100},[2500]*4,am='assembling-machine-2',hand='fast-inserter')
    print(L.clash,L.bill()); lay(g,L); run(g,3,stop=False); print(have(g,'requester-chest'),ghosts(g))
    L=Layout(); L.at('roboport',183,59,4,4); L.at('roboport',195,59,4,4); print(L.clash); lay(g,L); run(g,2,stop=False)      # within reach of the robots
