"""A second robot-frame workshop at the seed: two machines for electric engines, two for frames round one requester chest (the concrete corner's; its 2,100 concrete is made)."""
from cluster import *; from g import *; import sys
g=main(); P,C=stands(g); L=Layout(); X,Y=31,-48
def pipe(a,b):
    x,y=a; dx=(b[0]>x)-(b[0]<x); dy=(b[1]>y)-(b[1]<y)
    while True:
        if (x,y) not in L.occ: L.at('pipe',x,y)
        if (x,y)==b: break
        x+=dx; y+=dy
L.at('pipe-to-ground',15,-35,d=W); L.at('pipe-to-ground',24,-35,d=E)
pipe((25,-35),(25,-42)); pipe((25,-42),(24,-42)); pipe((24,-42),(24,-50)); pipe((24,-50),(28,-50)); L.at('pipe-to-ground',29,-50,d=W); L.at('pipe-to-ground',33,-50,d=E); L.at('pipe',34,-50)
req=[('steel-plate',20),('battery',20),('electronic-circuit',40),('engine-unit',20),('electric-engine-unit',10)]
L.at('requester-chest',X,Y,request_filters=dict(sections=[dict(index=1,filters=[dict(index=i+1,name=n,quality='normal',comparator='=',count=k) for i,(n,k) in enumerate(req)])]))
for (cx,cy),r,h,d,o,c,od in (((28,-48),'electric-engine-unit',(30,-48),E,(28,-46),(28,-45),N),((34,-48),'electric-engine-unit',(32,-48),W,(34,-46),(34,-45),N),
                             ((31,-51),'flying-robot-frame',(31,-49),S,(31,-53),(31,-54),S),((31,-45),'flying-robot-frame',(31,-47),N,(31,-43),(31,-42),N)):
    L.at('assembling-machine-2',cx-1,cy-1,3,3,recipe=r); L.at('fast-inserter',*h,d=d); L.at('inserter',*o,d=od); L.at('passive-provider-chest',*c,bar=3)
for p in ((30,-47),(32,-53),(29,-44)): L.at('medium-electric-pole',*p)
print('on',[c for c in L.occ if c in C],L.clash,L.bill())
if 'go' in sys.argv:
    print(g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='requester-chest',position={32.5,-20.5}}[1] if e then e.order_deconstruction('player') rcon.print('concrete chest up') end")); print(L.paste(g))
