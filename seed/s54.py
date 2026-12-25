"""The second purple works: cells of requester chest, hand, machine, hand, provider chest, fed by robots alone, in the empty south half of block (2,1). s54.py [go]"""
from cluster import *; from g import *; import sys
CELL={'iron-stick':({'iron-plate':60},4,3),'rail':({'stone':60,'steel-plate':60,'iron-stick':60},8,6),'electric-furnace':({'steel-plate':40,'advanced-circuit':20,'stone-brick':40},6,2),
 'productivity-module':({'advanced-circuit':20,'electronic-circuit':20},12,2),'production-science-pack':({'rail':120,'electric-furnace':4,'productivity-module':4},12,10)}
def reqs(d): return dict(sections=[dict(index=1,filters=[dict(index=i+1,name=n,quality='normal',comparator='=',count=k) for i,(n,k) in enumerate(d.items())])])
def cells(C, jobs, box):
    """jobs: recipes in order; box x0,y0,x1,y1: columns of cells eight wide"""
    L=Layout(); jobs=list(jobs); n=0
    for x in range(box[0],box[2]-6,8):
        r=0
        for y in range(box[1],box[3]-2,3):
            if not jobs: return L,n
            c=[(x+i,y+j) for i in range(7) for j in range(3)]
            if any(q in C or q in L.occ for q in c): r=0; continue
            k=jobs.pop(0); d,_,bar=CELL[k]; n+=1
            L.at('requester-chest',x,y+1,request_filters=reqs(d)); L.at('fast-inserter',x+1,y+1,d=W); L.at('assembling-machine-2',x+2,y,3,3,recipe=k); L.at('fast-inserter',x+5,y+1,d=W); L.at('passive-provider-chest',x+6,y+1,bar=bar+1)
            if r%2==0:
                for px in (x+1,x+5): L.at('medium-electric-pole',px,y)
            r+=1
    return L,n
if __name__=='__main__':
    g=main(); P,C=stands(g); J=[k for k,(d,n,b) in CELL.items() for _ in range(n)]
    L,n=cells(C,J,(338,36,424,88)); xs=[e['position']['x'] for e in L.ents]; print(n,'of',len(J),L.clash[:3],L.bill(),min(xs),max(xs))
    if 'go' in sys.argv: print(L.paste(g)); print(autowire(g))
