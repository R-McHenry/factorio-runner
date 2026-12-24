"""The way to the city: roboport, big poles and the water main to the steam block."""
from cluster import *; from g import *
def pipe(L, pts):
    """a pipe along corner points, underground wherever it runs straight for long"""
    for k, (a, b) in enumerate(zip(pts, pts[1:])):
        dx=(b[0]>a[0])-(b[0]<a[0]); dy=(b[1]>a[1])-(b[1]<a[1]); n=abs(b[0]-a[0])+abs(b[1]-a[1]); d={v:k for k,v in VEC.items()}[dx,dy]
        if k==0: L.at('pipe',*a)
        i=1
        while i<=n-1:
            m=min(11,n-i)
            if m<3: L.at('pipe',a[0]+dx*i,a[1]+dy*i); i+=1; continue
            L.at('pipe-to-ground',a[0]+dx*i,a[1]+dy*i,d=(d+8)%16); L.at('pipe-to-ground',a[0]+dx*(i+m-1),a[1]+dy*(i+m-1),d=d); i+=m
        L.at('pipe',*b)
if __name__ == '__main__':
    g=main(); L=Layout()
    L.at('offshore-pump',89,-17,d=W); pipe(L,[(90,-17),(124,-17),(124,-48)])  # and s31.py goes on to (151,-48)
    P=[(54,-34),(78,-33),(96,-31),(125,-36),(139,-39)]; ids=[L.add('big-electric-pole',x,y,0,2,2)['entity_number'] for x,y in P[:4]]
    for a,b in zip(ids,ids[1:]): L.wires.append([a,5,b,5])
    L.at('roboport',97,-32,4,4); print(L.clash,L.bill()); print(L.paste(g)); run(g,4); print(autowire(g)); print(ghosts(g)); print(stock(g))
