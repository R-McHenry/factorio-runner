"""Frames for the yellow packs: battery plants on the acid of block (0,-1), a lubricant plant and electric engines on the heavy oil of block (1,0), frame machines; robots carry between. s55.py [go]"""
from cluster import *; from g import *; import sys
def reqs(d): return dict(sections=[dict(index=1,filters=[dict(index=i+1,name=n,quality='normal',comparator='=',count=k) for i,(n,k) in enumerate(d.items())])])
def draw():
    L=Layout()
    # batteries: acid row y=-160 off the main at x=193, plants under it, chests at their feet
    for x in range(195,214): L.at('pipe',x,-160)
    for k in range(5):
        x=196+4*k; L.at('chemical-plant',x,-159,3,3,N,recipe='battery')
        L.at('fast-inserter',x,-156,d=S); L.at('requester-chest',x,-155,request_filters=reqs({'iron-plate':40,'copper-plate':40}))
        L.at('fast-inserter',x+2,-156,d=N); L.at('passive-provider-chest',x+2,-155,bar=4); L.at('medium-electric-pole',x+1,-156)
    # frames
    for k in range(8):
        x=196+4*(k%4)
        y=-172 if k<4 else -166
        L.at('assembling-machine-2',x,y,3,3,recipe='flying-robot-frame')
        L.at('fast-inserter',x,y+3,d=S); L.at('requester-chest',x,y+4,request_filters=reqs({'battery':12,'steel-plate':10,'electronic-circuit':20,'electric-engine-unit':6}))
        L.at('fast-inserter',x+2,y+3,d=N); L.at('passive-provider-chest',x+2,y+4,bar=3); L.at('medium-electric-pole',x+1,y+3)
    # lubricant and electric engines
    L.at('pipe-to-ground',250,-36,d=N); L.at('pipe-to-ground',250,-31,d=S); L.at('chemical-plant',250,-30,3,3,N,recipe='lubricant')
    L.at('pipe',250,-27)
    for x in range(250,270): L.at('pipe',x,-26)
    R=dict(request_filters=reqs({'engine-unit':20,'electronic-circuit':30}))
    for x in (256,262,268): L.at('assembling-machine-2',x,-29,3,3,S,recipe='electric-engine-unit')
    L.at('requester-chest',254,-28,**R); L.at('fast-inserter',255,-28,d=W); L.at('fast-inserter',259,-28,d=W); L.at('passive-provider-chest',260,-28)
    L.at('fast-inserter',261,-28,d=E); L.at('fast-inserter',265,-28,d=E); L.at('requester-chest',266,-28,**R); L.at('fast-inserter',267,-28,d=W); L.at('fast-inserter',271,-28,d=W); L.at('passive-provider-chest',272,-28)
    for x in (253,260,266,272): L.at('medium-electric-pole',x,-30 if x!=253 else -29)
    return L
if __name__=='__main__':
    g=main(); L=draw(); P,C=stands(g); print(L.clash[:3],L.bill(),[q for q in L.occ if q in C][:12])
    if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
