"""Fire round the west and south edges: a line of crude oil from the seed's wells, underground wherever it can be, with flamethrower turrets in it."""
from cluster import *; from g import *; import sys
DIR={(1,0):E,(-1,0):W,(0,1):S,(0,-1):N}
class Line:
    def __init__(s,L,C): s.L,s.C,s.bad=L,C,[]
    def free(s,c): return c not in s.C and c not in s.L.occ
    def ptg(s,c,open_): s.L.at('pipe-to-ground',*c,d=open_)
    def run(s,a,b,tur=(),face=None):
        """from cell a to cell b (both hold a pipe), turrets at these distances along the way"""
        dx,dy=(b[0]>a[0])-(b[0]<a[0]),(b[1]>a[1])-(b[1]<a[1]); n=abs(b[0]-a[0])+abs(b[1]-a[1]); at=lambda k:(a[0]+dx*k,a[1]+dy*k); f=DIR[dx,dy]; back=(f+8)%16
        k=1; T=sorted(tur)
        while k<n:
            goal=T[0] if T else n              # the next thing that must be met: a turret's first cell, or the corner
            if k==goal:                        # the turret takes cells k, k+1 of the line
                x,y=at(k); x2,y2=at(k+1); x,y=min(x,x2),min(y,y2)
                if face==W: s.L.at('flamethrower-turret',x-2,y,3,2,d=W)
                else: s.L.at('flamethrower-turret',x,y,2,3,d=S)
                k+=2; T.pop(0); continue
            if goal-k==1: s.L.at('pipe',*at(k)); k+=1; continue
            best=None
            for e in range(min(k+10,goal-1),k,-1):
                if s.free(at(e)) and (e+1>=goal or s.free(at(e+1))) and goal-e!=0: best=e; break
            if best is None or not s.free(at(k)): s.bad.append(at(k)); k+=1; continue
            s.ptg(at(k),back); s.ptg(at(best),f); k=best+1
def spots(s,a,b,want,face):
    """distances near the wanted ones where a turret and its two neighbours on the line are free"""
    dx,dy=(b[0]>a[0])-(b[0]<a[0]),(b[1]>a[1])-(b[1]<a[1]); at=lambda k:(a[0]+dx*k,a[1]+dy*k); r=[]
    for w in want:
        for d in sorted(range(-14,15),key=abs):
            k=w+d; cs=[at(k-1),at(k+2)]+[(x+(-i if face==W else 0),y+(i if face==S else 0)) for x,y in (at(k),at(k+1)) for i in range(3)]
            if all(s.free(c) for c in cs): r.append(k); break
        else: print('no place at',at(w))
    return r
if __name__=='__main__':
    g=main(); P,C=stands(g); L=Layout(); s=Line(L,C)
    Q=[(18,-12),(50,-12),(50,100),(118,100),(118,404),(626,404)]
    for p,q in zip(Q,Q[1:]): L.at('pipe',*p)
    L.at('pipe',*Q[-1])
    for p,q in zip(Q[:3],Q[1:4]): s.run(p,q)
    s.run(Q[3],Q[4],spots(s,Q[3],Q[4],[14,64,114,164,214,264],W),W); s.run(Q[4],Q[5],spots(s,Q[4],Q[5],list(range(30,505,36)),S),S)
    print('bad',s.bad,'on',[c for c in L.occ if c in C],L.clash[:3],L.bill())
    if 'go' in sys.argv: print(L.paste(g))
