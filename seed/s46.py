"""Forward depots: a requester chest, a hand, a provider chest by the southern forts.  The hauling robots (hundreds stood idle) bring guns, magazines and fire turrets
across the city; the building robots then fetch them from next door.  The requester chests come from two workshop groups (no more can be made)."""
from cluster import *; from g import *; import sys, math
WANT=[('gun-turret',30),('piercing-rounds-magazine',200),('flamethrower-turret',10)]
def depot(g,near):
    P,C=stands(g); L=Layout(); X,Y=near
    ok=[(x,y) for x in range(X-14,X+15) for y in range(Y-8,Y+9) if all((x+i,y+j) not in C for i in range(-1,4) for j in range(-1,2))]
    x,y=min(ok,key=lambda o:math.dist(o,near))
    L.at('requester-chest',x,y,request_filters=dict(sections=[dict(index=1,filters=[dict(index=i+1,name=n,quality='normal',comparator='=',count=k) for i,(n,k) in enumerate(WANT)])]))
    L.at('fast-inserter',x+1,y,d=W); L.at('passive-provider-chest',x+2,y); L.at('medium-electric-pole',x+1,y+1)
    print('depot at',x,y,L.paste(g))
if __name__=='__main__':
    g=main()
    for c in ((166,68),(190,68)): print(g.lua("local s=game.surfaces.nauvis local e=s.find_entities_filtered{name='requester-chest',position={%d.5,%d.5}}[1] if e then e.order_deconstruction('player') rcon.print('taking up') end"%c))
    for p in ((500,390),(604,392)): depot(g,p)
