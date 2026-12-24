"""The fire line goes on up the east edge from the corner (626,404)."""
from s42 import *
def erun(s,a,b,want):
    """a run north along x with turrets facing east"""
    x=a[0]; cells=lambda k:[(x+i,a[1]-k-j) for i in range(3) for j in (0,1)]
    r=[]
    for w in want:
        for d in sorted(range(-16,17),key=abs):
            k=w+d
            if all(s.free(c) for c in cells(k)+[(x,a[1]-k+1),(x,a[1]-k-2)]): r.append(k); break
        else: print('no place',a[1]-w)
    # run() sets the turrets by the west rule; here they face east
    old=s.L.at
    def at(name,x_,y_,*q,**k): return old('flamethrower-turret',x_,y_,3,2,d=E) if name=='flamethrower-turret' else old(name,x_,y_,*q,**k)
    s.L.at=at; s.run(a,b,r,E); s.L.at=old
if __name__=='__main__':
    g=main(); P,C=stands(g); L=Layout(); s=Line(L,C); a=(626,404)
    b=(626,-100); L.at('pipe',*b)
    erun(s,a,b,list(range(24,500,40)))
    print('bad',s.bad,'on',[c for c in L.occ if c in C],L.clash[:3],L.bill())
    if 'go' in sys.argv: print(L.paste(g))
